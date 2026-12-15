// Copyright © 2026 Manolo Remiddi · SPDX-License-Identifier: LicenseRef-Augmentor-MIT-Resale-1.0
import test from 'node:test';
import assert from 'node:assert/strict';
import {execFile} from 'node:child_process';
import {promisify} from 'node:util';
import {mkdtempSync,rmSync} from 'node:fs';
import {tmpdir} from 'node:os';
import {join} from 'node:path';
import {createInterface} from 'node:readline';
import {fileURLToPath} from 'node:url';
import {localServer} from '../dist/platform/src/server.js';
import {privateDir} from '../dist/runtime/src/storage.js';
import {PROTOCOL} from '../dist/protocol/src/index.js';

test('launcher opens a session via the platform owner transport',async t=>{
  const base=mkdtempSync(join(tmpdir(),'aug-open-'));
  t.after(()=>rmSync(base,{recursive:true,force:true,maxRetries:5}));
  const state=privateDir(join(base,'state'));
  const env={...process.env,AUGMENTOR_PI_STATE:state,AUGMENTOR_PI_CONFIG:join(base,'config'),
    AUGMENTOR_PI_SOCKET:join(state,'runtime.sock')};
  const url='http://127.0.0.1:12345/#token='+'a'.repeat(64);
  const calls=[];
  const server=localServer(socket=>{
    createInterface({input:socket}).on('line',line=>{
      const {id,method,params}=JSON.parse(line);
      calls.push({method,params});
      const result=method==='host.hello'?{protocol:PROTOCOL}:{url};
      socket.write(JSON.stringify({id,result})+'\n');
    });
  });
  t.after(()=>server.close());
  await new Promise((resolve,reject)=>{
    server.once('error',reject);
    server.listen(env.AUGMENTOR_PI_SOCKET,resolve);
  });
  const script=fileURLToPath(new URL('../scripts/open-harness.mjs',import.meta.url));
  const {stdout}=await promisify(execFile)(process.execPath,[script,'--print-url','--session','test-session'],{env,timeout:20000});
  assert.equal(stdout.trim(),url);
  assert.deepEqual(calls,[
    {method:'host.hello',params:{protocol:PROTOCOL}},
    {method:'harness.open',params:{sessionId:'test-session'}}
  ]);
});
