// Copyright © 2026 Manolo Remiddi · SPDX-License-Identifier: LicenseRef-Augmentor-MIT-Resale-1.0
import test from 'node:test';import assert from 'node:assert/strict';
import {mkdtemp,mkdir,readdir,readFile,writeFile,rm,rename} from 'node:fs/promises';import {join} from 'node:path';import {tmpdir} from 'node:os';
import {randomBytes} from 'node:crypto';import {unzipSync,strFromU8} from 'fflate';
import {spawn} from 'node:child_process';import {once} from 'node:events';
import {ArchiveSnapshot} from '../dist/runtime/src/archive-snapshot.js';
import {SessionExports,SESSION_EXPORT_LIMITS} from '../dist/runtime/src/session-exports.js';
import {planFixture,until} from './fixtures/plans.mjs';
async function fixture(t,{capture,now=Date.now}={}){const state=await mkdtemp(join(tmpdir(),'augmentor-export-authority-'));const manager=new SessionExports(state,capture??((sid,signal,parent)=>ArchiveSnapshot.capture([{path:'session/title.txt',content:sid}],{},signal,parent)),now);await manager.init();assert.equal(manager.problem,undefined);t.after(async()=>{await manager.close();await rm(state,{recursive:true,force:true});});return {state,manager,prepare:(id='one',signal=new AbortController().signal)=>manager.prepare(id,signal),consume:async grant=>manager.download(grant.url.split('/').at(-1),new AbortController().signal,async(stream,filename)=>({bytes:new Uint8Array(await new Response(stream).arrayBuffer()),filename}))};}
test('one-use authority snapshots the prepared session, contains no operator token and cleans consumed scratch',async t=>{const f=await fixture(t),grant=await f.prepare('café/one');assert.match(grant.url,/^\/api\/session\.export\/[a-f0-9]{64}$/);assert.equal(f.manager.active,1);const {bytes,filename}=await f.consume(grant);assert.equal(filename,'augmentor-session-caf__one.zip');assert.equal(strFromU8(unzipSync(bytes)['session/title.txt']),'café/one');assert.equal(f.manager.active,0);await assert.rejects(f.consume(grant),/one-use/);});
test('prepared and consumed downloads retain bounded busy admission until producer cleanup',async t=>{const f=await fixture(t),one=await f.prepare('one'),two=await f.prepare('two');assert.equal(f.manager.active,SESSION_EXPORT_LIMITS.concurrent);await assert.rejects(f.prepare('three'),/another conversation export/);let release,started;const begun=new Promise(r=>started=r),hold=new Promise(r=>release=r),running=f.manager.download(one.url.split('/').at(-1),new AbortController().signal,async stream=>{started();await hold;return new Response(stream).arrayBuffer();});await begun;assert.equal(f.manager.active,2);await assert.rejects(f.consume(one),/one-use/);release();await running;assert.equal(f.manager.active,1);await f.consume(two);assert.equal(f.manager.active,0);});
test('expired links cannot start compression and remove their prepared snapshot',async t=>{let now=100;const f=await fixture(t,{now:()=>now}),grant=await f.prepare();now=grant.expiresAt;await assert.rejects(f.consume(grant),/expired/);assert.equal(f.manager.active,0);const root=join(f.state,'session-exports','v1'),owner=(await readdir(root))[0];assert.deepEqual(await readdir(join(root,owner)),['owner.json']);});
test('the one-minute timer retires abandoned browser links without a GET',async t=>{const f=await fixture(t),grant=await f.prepare();t.mock.timers.enable({apis:['setTimeout']});try{const timed=await f.prepare('timer');t.mock.timers.tick(SESSION_EXPORT_LIMITS.grantMs);await until(()=>f.manager.active===1,'automatic export expiry');await assert.rejects(f.consume(timed),/one-use/);}finally{t.mock.timers.reset();}await f.consume(grant);});
test('disconnect and closing during preparation join the actual snapshot cleanup',async t=>{let entered,release;const begun=new Promise(r=>entered=r),held=new Promise(r=>release=r);const f=await fixture(t,{capture:async(sid,signal,parent)=>{entered();await held;return ArchiveSnapshot.capture([{path:'meta',content:sid}],{},signal,parent);}}),abort=new AbortController(),preparing=f.prepare('held',abort.signal);await begun;abort.abort(Error('Authored browser disconnected'));release();await assert.rejects(preparing,/disconnected/);assert.equal(f.manager.active,0);
 let ready;const gate=new Promise(r=>ready=r);f.manager.capture=async(sid,signal,parent)=>{ready();await new Promise(resolve=>signal.addEventListener('abort',resolve,{once:true}));signal.throwIfAborted();};const late=f.prepare('closing');await gate;const rejected=assert.rejects(late,/closing/);await f.manager.close();await rejected;assert.equal(f.manager.active,0);});
test('stream consumer failure retires a grant and joins source/compressor cleanup',async t=>{const f=await fixture(t,{capture:(sid,signal,parent)=>ArchiveSnapshot.capture([{path:'random',content:randomBytes(512*1024).toString('base64')}],{},signal,parent)}),grant=await f.prepare();await assert.rejects(f.manager.download(grant.url.split('/').at(-1),new AbortController().signal,async stream=>{const reader=stream.getReader();await reader.read();throw Error('Authored sink failed');}),/sink failed/);assert.equal(f.manager.active,0);});
test('a stalled download has an absolute lifetime and joins producer cleanup on timeout',async t=>{const f=await fixture(t),grant=await f.prepare();t.mock.timers.enable({apis:['setTimeout']});try{const pending=f.manager.download(grant.url.split('/').at(-1),new AbortController().signal,async(_stream,_filename,signal)=>new Promise((_resolve,reject)=>signal.addEventListener('abort',()=>reject(signal.reason),{once:true}))),rejected=assert.rejects(pending,/time limit/);t.mock.timers.tick(SESSION_EXPORT_LIMITS.streamMs);await rejected;assert.equal(f.manager.active,0);}finally{t.mock.timers.reset();}});
test('unknown or live scratch owners are preserved and disable only export admission',async t=>{const f=await fixture(t),second=new SessionExports(f.state,()=>{throw Error('Must not capture');});await second.init();assert(second.problem);await assert.rejects(second.prepare('one',new AbortController().signal),/scratch/);assert.equal(f.manager.active,0);await second.close();const unknown=join(f.state,'session-exports','v1','unexpected');await mkdir(unknown);await writeFile(join(unknown,'evidence'),'Preserved');await f.manager.close();const third=new SessionExports(f.state,()=>{throw Error('Must not capture');});await third.init();assert(third.problem);assert.equal(await readFile(join(unknown,'evidence'),'utf8'),'Preserved');await third.close();});
test('a replaced snapshot is preserved through manager shutdown and later verified-dead-owner recovery',async t=>{
 const state=await mkdtemp(join(tmpdir(),'augmentor-export-preserved-'));t.after(()=>rm(state,{recursive:true,force:true}));const manager=new SessionExports(state,(sid,signal,parent)=>ArchiveSnapshot.capture([{path:'meta',content:sid}],{},signal,parent));await manager.init();const grant=await manager.prepare('one',new AbortController().signal),root=join(state,'session-exports','v1'),owner=join(root,(await readdir(root))[0]),scratch=join(owner,(await readdir(owner)).find(name=>name.startsWith('augmentor-session-export-')));await rename(scratch,scratch+'.held');await mkdir(scratch,{mode:0o700});await writeFile(join(scratch,'replacement'),'Preserve this replacement');await assert.rejects(manager.revoke(grant.url),/Preserved/);await assert.rejects(manager.close(),/Preserved/);assert.equal(await readFile(join(scratch,'replacement'),'utf8'),'Preserve this replacement');assert((await readdir(owner)).includes('preserved.json'));
 const child=spawn(process.execPath,['-e','process.exit(0)'],{stdio:'ignore'});await once(child,'exit');const marker=JSON.parse(await readFile(join(owner,'owner.json'),'utf8'));marker.pid=child.pid;await writeFile(join(owner,'owner.json'),JSON.stringify(marker));const cold=new SessionExports(state,()=>{throw Error('Must not capture');});await cold.init();assert(cold.problem);assert.equal(await readFile(join(scratch,'replacement'),'utf8'),'Preserve this replacement');await cold.close();
});
test('capture failure before returning a snapshot still preserves an unverifiable scratch replacement',async t=>{
 const state=await mkdtemp(join(tmpdir(),'augmentor-export-capture-preserved-'));t.after(()=>rm(state,{recursive:true,force:true}));let replacement;const manager=new SessionExports(state,(_sid,signal,parent)=>ArchiveSnapshot.capture((async function*(){yield {path:'meta',content:'Authored prefix'};const scratch=join(parent,(await readdir(parent)).find(name=>name.startsWith('augmentor-session-export-')));await rename(scratch,scratch+'.held');await mkdir(scratch,{mode:0o700});replacement=join(scratch,'replacement');await writeFile(replacement,'Preserve failed preparation evidence');throw Error('Authored late capture failure');})(),{},signal,parent));await manager.init();await assert.rejects(manager.prepare('one',new AbortController().signal),/replacement|identity/);assert(manager.problem);assert.equal(manager.active,0);await assert.rejects(manager.close(),/Preserved/);assert.equal(await readFile(replacement,'utf8'),'Preserve failed preparation evidence');
});

test('actual Pi/HTTP export is authenticated, exact, read-only on restart and one-use across concurrent downloads',{timeout:60000},async t=>{
 const f=await planFixture(t,{policy:'danger-full-access',jobMode:{}}),sid='export-parent';await f.call('session.create',{sessionId:sid,cwd:f.workspace,selection:f.selection});await f.prompt(sid,{kind:'worker-reply'});const {origin,url}=await f.link(),token=new URLSearchParams(new URL(url).hash.slice(1)).get('token'),headers={Authorization:'Bearer '+token},route=origin+'/api/session.export?sessionId='+sid+'&includeDescendants=true';
 const upload=await (await fetch(origin+'/api/attachments/upload?sessionId='+sid+'&name=authored.txt',{method:'POST',body:'Exact authored upload',headers})).json();await f.call('session.prompt',{sessionId:sid,requestId:crypto.randomUUID(),content:[{type:'text',text:'Authored request with file.'},{type:'file',attachment:upload.file,receiptId:upload.receiptId}]});await f.settled(sid);
 const started=await f.call('session.startJob',{sessionId:sid,spec:{requestId:'export-child',kind:'delegate',task:JSON.stringify({kind:'worker-reply'}),allowedTools:[],limits:{}}});await until(async()=>['completed','failed','cancelled','unknown'].includes((await f.call('session.job',{sessionId:sid,jobId:started.job.id})).job.state),'export child settled');const child=(await f.call('session.job',{sessionId:sid,jobId:started.job.id})).job,childNative=await f.native(child.childId);await f.call('session.create',{sessionId:'unrelated-export',cwd:f.workspace,selection:f.selection});const native=await f.native(sid),display=await readFile(join(f.state,'sessions',sid+'.events.jsonl')),requests=f.requests.length;await f.stop();await f.start();const fresh=await f.link(),base=fresh.origin,auth={Authorization:'Bearer '+new URLSearchParams(new URL(fresh.url).hash.slice(1)).get('token')},endpoint=base+'/api/session.export?sessionId='+sid+'&includeDescendants=true';
 assert.equal((await fetch(endpoint,{method:'HEAD'})).status,401);assert.equal((await fetch(endpoint,{method:'HEAD',headers:{...auth,Origin:'https://foreign.invalid'}})).status,403);assert.equal((await fetch(endpoint,{method:'GET',headers:auth})).status,400);
 const inspector=await f.call('inspection.open',{sessionId:sid}),inspectionToken=new URLSearchParams(new URL(inspector.url).hash.slice(1)).get('token');assert.equal((await fetch(endpoint,{method:'HEAD',headers:{Authorization:'Bearer '+inspectionToken}})).status,400);
 const response=await fetch(endpoint,{method:'HEAD',headers:auth});assert.equal(response.status,200);assert.equal((await f.call('host.describe')).activeSessionExports,1);await assert.rejects(f.call('host.prepareShutdown'),/downloads/);const download=response.headers.get('x-augmentor-download');assert(download);assert(!download.includes(token));assert.equal((await fetch(base+download+'?sessionId=foreign')).status,400);assert.equal((await fetch(base+download,{headers:{Origin:'https://foreign.invalid'}})).status,403);
 const simultaneous=await Promise.all([fetch(base+download),fetch(base+download)]);assert.deepEqual(simultaneous.map(x=>x.status).sort(),[200,400]);const archive=simultaneous.find(x=>x.status===200);assert.equal(archive.headers.get('content-type'),'application/zip');assert.equal(archive.headers.get('referrer-policy'),'no-referrer');const zip=unzipSync(new Uint8Array(await archive.arrayBuffer()));assert.deepEqual(Buffer.from(zip['session/pi.jsonl']),native.bytes);assert.deepEqual(Buffer.from(zip['session/display.jsonl']),display);assert.deepEqual(Buffer.from(zip['subagents/'+child.childId+'/pi.jsonl']),childNative.bytes);assert(!Object.keys(zip).some(path=>path.includes('unrelated-export')));assert.equal(strFromU8(zip['files/'+upload.file.attachmentId.slice(7)+'/authored.txt']),'Exact authored upload');await until(async()=>(await f.call('host.describe')).activeSessionExports===0,'HTTP producer settled');assert.equal(f.requests.length,requests);assert.deepEqual((await f.native(sid)).bytes,native.bytes);assert.equal((await f.call('session.plan',{sessionId:sid})).persistence,'saved-native-entry');assert.equal(f.errors(),'');
});
test('crashed actual owner scratch is reclaimed on cold start while previous grants cannot be reused',{timeout:60000},async t=>{const f=await planFixture(t,{policy:'read-only'}),sid='export-crash';await f.call('session.create',{sessionId:sid,cwd:f.workspace,selection:f.selection});await f.prompt(sid,{kind:'read'});const requests=f.requests.length,link=await f.link(),headers={Authorization:'Bearer '+new URLSearchParams(new URL(link.url).hash.slice(1)).get('token')},prepared=await fetch(link.origin+'/api/session.export?sessionId='+sid+'&includeDescendants=true',{method:'HEAD',headers});assert.equal(prepared.status,200);const old=prepared.headers.get('x-augmentor-download'),root=join(f.state,'session-exports','v1'),owners=await readdir(root);assert.equal(owners.length,1);assert((await readdir(join(root,owners[0]))).some(name=>name.startsWith('augmentor-session-export-')));await f.crash();await f.start();const current=await f.link(),after=await readdir(root);assert.equal(after.length,1);assert.notEqual(after[0],owners[0]);assert.deepEqual(await readdir(join(root,after[0])),['owner.json']);assert.equal((await fetch(current.origin+old)).status,400);assert.equal((await f.call('host.describe')).activeSessionExports,0);assert.equal(f.requests.length,requests);assert.equal(f.errors(),'');});

test('export cleanup preserves a replacement with an adjacent 64-bit file ID',async t=>{
 const {default:fs}=await import('node:fs/promises');
 const {syncBuiltinESMExports}=await import('node:module');
 const dir=await mkdtemp(join(tmpdir(),'augmentor-wide-id-'));
 const original=fs.lstat,first=2n**54n;
 let id=first;
 assert.equal(Number(first),Number(first+1n));
 // Model the two views of the same high file index on filesystems where
 // JavaScript numbers cannot distinguish adjacent directory identities.
 const hook=t.mock.method(fs,'lstat',async(path,options)=>{
  const stat=await original(path,options);
  if(String(path).startsWith(dir)&&String(path).includes('augmentor-session-export-')){
   stat.ino=options?.bigint?id:Number(id);
  }
  return stat;
 });
 syncBuiltinESMExports();
 try{
  const stable=await ArchiveSnapshot.capture([{path:'meta',content:'stable'}],{},undefined,dir);
  await stable.close();
  assert.deepEqual(await readdir(dir),[]);
  const snapshot=await ArchiveSnapshot.capture([{path:'meta',content:'old'}],{},undefined,dir);
  const target=snapshot.directory;
  await rename(target,target+'.held');
  await mkdir(target,{mode:0o700});
  await writeFile(join(target,'replacement'),'preserve');
  id++;
  await assert.rejects(snapshot.close(),/identity/);
  assert.equal(await readFile(join(target,'replacement'),'utf8'),'preserve');
 }finally{
  hook.mock.restore();syncBuiltinESMExports();
  await rm(dir,{recursive:true,force:true});
 }
});

test('cold export recovery checks exact owner IDs and refuses rounded legacy numbers',async t=>{
 const state=await mkdtemp(join(tmpdir(),'augmentor-owner-id-'));
 t.after(()=>rm(state,{recursive:true,force:true}));
 const manager=()=>new SessionExports(state,()=>{throw Error('No capture expected');});
 const first=manager();await first.init();assert(!first.problem);
 const root=join(state,'session-exports','v1'),owner=join(root,(await readdir(root))[0]);
 const path=join(owner,'owner.json'),marker=JSON.parse(await readFile(path,'utf8'));
 const actual=await (await import('node:fs/promises')).lstat(owner,{bigint:true});
 assert.equal(marker.dev,String(actual.dev));assert.equal(marker.ino,String(actual.ino));
 const child=spawn(process.execPath,['-e','process.exit(0)'],{stdio:'ignore'});await once(child,'exit');
 marker.pid=child.pid;
 await writeFile(path,JSON.stringify({...marker,ino:2**54}));
 const refused=manager();await refused.init();assert(refused.problem);await refused.close();
 assert.equal(JSON.parse(await readFile(path,'utf8')).ino,2**54);
 // Old numeric fields are accepted only when they were representable.
 for(const field of ['dev','ino'])if(Number.isSafeInteger(Number(marker[field])))marker[field]=Number(marker[field]);
 await writeFile(path,JSON.stringify(marker));
 const restored=manager();await restored.init();assert(!restored.problem);
 assert(!(await readdir(root)).includes(marker.name));await restored.close();
});
