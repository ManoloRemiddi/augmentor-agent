// Copyright © 2026 Manolo Remiddi · SPDX-License-Identifier: LicenseRef-Augmentor-MIT-Resale-1.0
import {spawn} from 'node:child_process';
import type {Socket} from 'node:net';
import {fileURLToPath} from 'node:url';
import {componentEnvironment,pythonExecutable} from './index.js';

// Pi owns these helpers for its lifetime. Each accepts just one request at
// a time. Abort discards the interpreter, including any late response.
const idle=new Set<Relay>();
const script=fileURLToPath(new URL('../../../services/platform_adapters/memory_relay.py',import.meta.url));
const limit=1024*1024;
const disconnected=()=>new Error('Memory relay disconnected. Delivery is unknown.');

class Relay {
  private child;
  private pending?:{resolve:(value:unknown)=>void;reject:(error:Error)=>void;cleanup:()=>void;id:string};
  private buffer=Buffer.alloc(0);
  private closed=false;
  constructor(readonly endpoint:string){
    const child=this.child=spawn(pythonExecutable(),['-I','-Xutf8','-B',script,endpoint],
      {stdio:['pipe','pipe','ignore'],windowsHide:true,env:componentEnvironment()});
    const fail=()=>this.discard(disconnected());
    child.once('error',fail).once('close',fail);
    child.stdin.on('error',fail);
    child.stdout.on('error',fail).on('end',fail).on('data',(chunk:Buffer)=>this.receive(chunk));
    // Active requests hold a referenced deadline timer. Idle processes must
    // see EOF immediately when the owner exits, including a forced exit.
    child.unref();
    (child.stdin as Socket).unref();
    (child.stdout as Socket).unref();
  }
  private discard(error:Error){
    if(this.closed)return;
    this.closed=true;
    idle.delete(this);
    const pending=this.pending;
    this.pending=undefined;
    pending?.cleanup();
    pending?.reject(error);
    this.child.stdin.destroy();
    this.child.stdout.destroy();
    if(this.child.exitCode===null)this.child.kill();
  }
  private receive(chunk:Buffer){
    const pending=this.pending;
    if(!pending||this.buffer.length+chunk.length>limit)return this.discard(disconnected());
    this.buffer=Buffer.concat([this.buffer,chunk]);
    const end=this.buffer.indexOf(10);
    if(end<0)return;
    if(end!==this.buffer.length-1)return this.discard(disconnected());
    const line=this.buffer.subarray(0,end).toString('utf8');
    this.buffer=Buffer.alloc(0);
    if(line==='!ENOENT')return this.discard(Object.assign(new Error('Memory companion unavailable.'),{code:'ENOENT'}));
    let response;
    try{response=JSON.parse(line);}catch{return this.discard(disconnected());}
    if(response?.id!==pending.id)return this.discard(disconnected());
    pending.cleanup();
    this.pending=undefined;
    if(response.error)pending.reject(new Error(response.error.message));
    else pending.resolve(response.result);
    if(idle.size<2)idle.add(this);
    else this.discard(disconnected());
  }
  request(frame:string,id:string,signal?:AbortSignal):Promise<unknown>{
    idle.delete(this);
    return new Promise((resolve,reject)=>{
      const abort=()=>this.discard(new Error('Memory request cancelled.'));
      const timer=setTimeout(()=>this.discard(new Error('Memory request timed out.')),20000);
      const cleanup=()=>{clearTimeout(timer);signal?.removeEventListener('abort',abort);};
      this.pending={resolve,reject,id,cleanup};
      if(signal?.aborted)return abort();
      signal?.addEventListener('abort',abort,{once:true});
      this.child.stdin.write(frame);
    });
  }
}

export function warmMemoryRelay(endpoint:string){
  if(process.platform==='win32'&&!idle.size)idle.add(new Relay(endpoint));
}

export function memoryExchange(endpoint:string,frame:string,id:string,signal?:AbortSignal){
  if(Buffer.byteLength(frame)>limit)throw new Error('Memory request too large.');
  const relay=[...idle].find(item=>item.endpoint===endpoint)??new Relay(endpoint);
  return relay.request(frame,id,signal);
}
