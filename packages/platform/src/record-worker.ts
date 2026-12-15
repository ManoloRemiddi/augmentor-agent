// Copyright © 2026 Manolo Remiddi · SPDX-License-Identifier: LicenseRef-Augmentor-MIT-Resale-1.0
import {spawn} from 'node:child_process';
import {dirname} from 'node:path';
import {workerData,type MessagePort} from 'node:worker_threads';

const {python,helper,port}:{python:string;helper:string;port:MessagePort}=workerData;
const child=spawn(python,['-I','-Xutf8','-B',helper,'--serve'],{
  windowsHide:true,cwd:dirname(helper),stdio:['pipe','pipe','ignore']
});
let pending:{id:number; signal:Int32Array; operation:string}|undefined;
let failed=false, bytes=0;
let chunks:Buffer[]=[];
function finish(reply:unknown) {
  if (!pending) return;
  port.postMessage(reply);
  Atomics.store(pending.signal,0,1);
  Atomics.notify(pending.signal,0);
  pending=undefined;
}
function fail() {
  failed=true;
  finish(null);
  if (child.exitCode===null && !child.killed) child.kill();
}
port.on('close',fail);
child.on('error',fail).on('exit',fail);
child.stdin.on('error',fail);
child.stdout.on('error',fail).on('end',fail);
port.on('message',({id,operation,signal,frame})=>{
  pending={id,signal,operation};
  if (failed) return fail();
  child.stdin.write(frame);
});
child.stdout.on('data',(chunk:Buffer)=>{
  bytes+=chunk.length;
  if (!pending || bytes>20*1024*1024+64) return fail();
  const end=chunk.indexOf(10);
  chunks.push(chunk);
  if (end===-1) return;
  if (end!==chunk.length-1) return fail();
  const line=Buffer.concat(chunks).toString('utf8').slice(0,-1);
  chunks=[]; bytes=0;
  if (line===pending.id+' error') return finish({id:pending.id,ok:false,value:''});
  const prefix=pending.id+' ok ';
  if (!line.startsWith(prefix)) return fail();
  const value=line.slice(prefix.length);
  if (pending.operation==='read') {
    try { JSON.parse(value); } catch { return fail(); }
  } else if (value!=='') return fail();
  finish({id:pending.id,ok:true,value});
});
