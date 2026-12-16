// Copyright © 2026 Manolo Remiddi · SPDX-License-Identifier: LicenseRef-Augmentor-MIT-Resale-1.0
// Test-only preload. No request values, command lines or paths are reported.
import {monitorEventLoopDelay} from 'node:perf_hooks';
import {ChildProcess} from 'node:child_process';
import {basename,join} from 'node:path';
import {isMainThread} from 'node:worker_threads';

const root=process.env.HOME;
if(isMainThread && root && basename(root).startsWith('augmentor-plan-') &&
   process.env.AUGMENTOR_SHARED_STATE===join(root,'shared-state') &&
   process.env.AUGMENTOR_PI_STATE===join(root,'state') &&
   basename(process.argv[1]??'')==='main.js'){
  const loop=monitorEventLoopDelay({resolution:20});
  loop.enable();
  let waitMs=0,spawnMs=0,handshakeMs=0,replyMs=0,relays=0,handshakes=0,replies=0;
  const wait=Atomics.wait;
  Atomics.wait=function(...args){
    const start=performance.now();
    try{return Reflect.apply(wait,this,args);}
    finally{waitMs=Math.max(waitMs,performance.now()-start);}
  };
  const spawn=ChildProcess.prototype.spawn;
  ChildProcess.prototype.spawn=function(options){
    const start=performance.now();
    const result=Reflect.apply(spawn,this,arguments);
    if(options.args?.some(value=>basename(value)==='pipe_relay.py') &&
       basename(options.args.at(-1))==='dual-memory.sock'){
      relays++;
      spawnMs=Math.max(spawnMs,performance.now()-start);
      this.stderr?.once('data',()=>{handshakes++;handshakeMs=Math.max(handshakeMs,performance.now()-start);});
      this.stdout?.once('data',()=>{replies++;replyMs=Math.max(replyMs,performance.now()-start);});
    }
    return result;
  };
  // Flush slow intervals while the owner is alive (a forced exit cannot flush).
  setInterval(()=>{
    const loopMs=loop.max/1e6;
    if(Math.max(loopMs,waitMs,spawnMs,handshakeMs,replyMs)>=500){
      const samples=[performance.now(),loopMs,loop.percentile(99)/1e6,waitMs,spawnMs,handshakeMs,replyMs,relays,handshakes,replies];
      process.stdout.write(JSON.stringify({profileMs:samples.map(Math.round)})+'\n');
    }
    loop.reset();
    waitMs=spawnMs=handshakeMs=replyMs=relays=handshakes=replies=0;
  },500).unref();
}
