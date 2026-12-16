// Copyright © 2026 Manolo Remiddi · SPDX-License-Identifier: LicenseRef-Augmentor-MIT-Resale-1.0
// Measure only the disposable plan fixture. Never resolve an owner's default connection.
import assert from 'node:assert/strict';
import {join,basename,resolve} from 'node:path';
import {pathToFileURL} from 'node:url';
import {once} from 'node:events';

const root=resolve(process.env.HOME);
assert(basename(root).startsWith('augmentor-plan-'));
assert.equal(process.env.AUGMENTOR_SHARED_STATE,join(root,'shared-state'));
assert.equal(process.env.XDG_RUNTIME_DIR,join(root,'runtime'));
const {localConnect}=await import(pathToFileURL(resolve('dist/platform/src/transport.js')));
const {DualMemoryClient}=await import(pathToFileURL(resolve('dist/memory/src/dual.js')));
const {promptCall,startOwnerMemory}=await import(pathToFileURL(resolve('dist/prompt-library/src/client.js')));
startOwnerMemory();
const samples={connect:[],bind:[],activity:[],firstActivity:[]},failures={};
const elapsed=start=>Math.round(performance.now()-start);
async function call(method,params,id,signal){
  const start=performance.now();
  try{
    return await promptCall(method,params,id,signal);
  }catch(error){
    const reason=signal.aborted?'deadline':['ENOENT','EACCES','EIO'].includes(error.code)?error.code:'unavailable';
    failures[reason]=(failures[reason]??0)+1;
    throw error;
  }finally{samples[method.split('.').at(-1)].push(elapsed(start));}
}
let warnings=0;
for(let n=0;n<20;n++){
  // Separate read-only probe, including interpreter launch on Windows.
  const opened=performance.now();
  const socket=localConnect(join(root,'shared-state','dual-memory.sock'));
  try{
    await once(socket,'connect',{signal:AbortSignal.timeout(5000)});
    samples.connect.push(elapsed(opened));
  }finally{socket.destroy();}
  const client=new DualMemoryClient('pi:timing-'+n,join(root,'work'),call,()=>warnings++);
  const start=performance.now();
  await client.activity('foreground');
  samples.firstActivity.push(elapsed(start));
  await client.activity('stop');
  await client.flush();
}
// Discard an in-flight reply. The next request must have its own authenticated
// connection and response, even if the first bind reached the service.
const cancelled=new AbortController();
const early=promptCall('memory.dual.bind',{session:'pi:cancelled-bind',cwd:join(root,'work')},undefined,cancelled.signal);
cancelled.abort();
await assert.rejects(early,/cancelled/i);
const next=await promptCall('memory.dual.bind',{session:'pi:next-bind',cwd:join(root,'work')});
assert.equal(next.id,'pi:next-bind');
const summary={warnings,failures};
for(const [name,values] of Object.entries(samples)){
  values.sort((a,b)=>a-b);
  summary[name]=Object.fromEntries([50,95,99].map(q=>['p'+q,values[Math.ceil(q*values.length/100)-1]]));
}
console.log(JSON.stringify(summary));
