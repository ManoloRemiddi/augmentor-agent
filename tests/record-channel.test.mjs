// Copyright © 2026 Manolo Remiddi · SPDX-License-Identifier: LicenseRef-Augmentor-MIT-Resale-1.0
import test from 'node:test';
import assert from 'node:assert/strict';
import {mkdtempSync, writeFileSync, readFileSync, rmSync, linkSync, unlinkSync, symlinkSync, renameSync} from 'node:fs';
import {tmpdir} from 'node:os';
import {join} from 'node:path';
import {recordChannel} from '../dist/platform/src/record-channel.js';
import {pythonExecutable} from '../dist/platform/src/index.js';
import {windowsRecord,startOwnerRecords} from '../dist/platform/src/private-records.js';

function sandbox(t,close){
  const dir=mkdtempSync(join(tmpdir(),'augmentor-records-'));
  t.after(async()=>{ await close?.(); rmSync(dir,{recursive:true,force:true,maxRetries:5}); });
  return dir;
}

function fixture(t,timeout=5000){
  let channel;
  const dir=sandbox(t,()=>channel?.close()),helper=join(dir,'fixture.py');
  writeFileSync(helper,String.raw`
import sys,os,json,time
sys.stdout.reconfigure(newline='\n')
while header:=sys.stdin.buffer.readline():
    seq,op,path=json.loads(header)
    body=sys.stdin.buffer.readline()
    with open('log','a') as log:
        print(os.getpid(),seq,file=log)
    if path=='exit':sys.exit(1)
    if path=='timeout':time.sleep(2)
    if path=='partial':
        print(seq,'ok',end='',flush=True)
        sys.exit(0)
    if path=='oversize':print('x'*(21*1024*1024),flush=True)
    elif path=='noise':print('stray',flush=True)
    elif path=='stale':print(seq-1,'ok ',flush=True)
    elif path=='refuse':print(seq,'error',flush=True)
    elif op=='read':print(seq,'ok',json.dumps(path),flush=True)
    else:print(seq,'ok ',flush=True)
`);
  channel=recordChannel(pythonExecutable(),helper,process.env,timeout);

  return {...channel,log:()=>readFileSync(join(dir,'log'),'utf8').trim().split(/\r?\n/)};
}

test('reuses one process with exact ordering across refusals and large reads',t=>{
  const c=fixture(t);
  for(let i=0;i<46;i++) c.call('write','state',JSON.stringify({i}));
  assert.throws(()=>c.call('read','refuse'),/refused/);
  const name='café\n'.repeat(12000);
  assert.equal(JSON.parse(c.call('read',name)),name);
  assert.throws(()=>c.call('write','bad','a\nb'),/refused/);
  assert.throws(()=>c.call('read','x'.repeat(270000)),/refused/);
  assert.equal(JSON.parse(c.call('read','last')),'last');
  const log=c.log();
  assert.equal(new Set(log.map(line=>line.split(' ')[0])).size,1);
  assert.deepEqual(log.map(line=>Number(line.split(' ')[1])),Array.from({length:49},(_,i)=>i+1));
});

for(const mode of ['exit','timeout','partial','oversize','noise','stale']){
  test('uncertain write is never repeated after '+mode,t=>{
    const c=fixture(t,mode==='timeout'?900:5000);
    c.call('directory','init');
    assert.throws(()=>c.call('write',mode,'{}'),/refused/);
    assert.throws(()=>c.call('write','next','{}'),/refused/);
    assert.equal(c.log().length,2);
  });
}

test('real private Windows records retain file and ancestor checks',{skip:process.platform!=='win32'},t=>{
  const dir=sandbox(t),root=join(dir,'records'),file=join(root,'café.json');
  windowsRecord('directory',root);
  windowsRecord('write',file,{text:'one'});
  startOwnerRecords();
  assert.equal(JSON.parse(windowsRecord('read',file)).text,'one');
  const other=join(root,'other');
  linkSync(file,other);
  for(const op of ['read','verify'])assert.throws(()=>windowsRecord(op,file),/refused/);
  unlinkSync(other);
  const link=join(dir,'link');
  symlinkSync(root,link,'junction');
  assert.throws(()=>windowsRecord('read',join(link,'café.json')),/refused/);
  windowsRecord('write',file,{text:'two\n😀'});
  assert.equal(JSON.parse(windowsRecord('read',file)).text,'two\n😀');
  unlinkSync(link);
  renameSync(root,join(dir,'released'));
});
