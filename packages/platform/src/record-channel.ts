// Copyright © 2026 Manolo Remiddi · SPDX-License-Identifier: LicenseRef-Augmentor-MIT-Resale-1.0
import {MessageChannel, receiveMessageOnPort, Worker} from 'node:worker_threads';

const refused = 'Private Windows record operation was refused.';

/** One synchronous caller per owner. A lost acknowledgement must never replay a write. */
export function recordChannel(python:string, helper:string, env:NodeJS.ProcessEnv, timeout=10000) {
  const {port1,port2} = new MessageChannel();
  const worker = new Worker(new URL('./record-worker.js',import.meta.url), {
    workerData:{python,helper,port:port2}, transferList:[port2], execArgv:[], env
  });
  worker.unref();
  port1.unref();
  const exited=new Promise<void>(resolve=>worker.once('exit',()=>resolve()));
  let sequence=0, failed=false;
  function close() {
    if (failed) return exited;
    failed=true;
    port1.close();
    // The worker closes the helper first so its working directory is released.
    const timer=setTimeout(()=>void worker.terminate(),1000);
    timer.unref();
    void exited.then(()=>clearTimeout(timer));
    return exited;
  }
  worker.on('error',close);
  worker.on('exit',close);
  function call(operation:string,path:string,body='') {
    if (failed || Buffer.byteLength(body)>16*1024*1024) throw Error(refused);
    if (body.includes('\n')) throw Error(refused);
    const id=sequence+1;
    const signal=new Int32Array(new SharedArrayBuffer(4));
    const header=JSON.stringify([id,operation,path]);
    if (Buffer.byteLength(header)>256*1024) throw Error(refused);
    sequence=id;
    port1.postMessage({id,operation,signal,frame:header+'\n'+body+'\n'});
    const timedOut=Atomics.wait(signal,0,0,timeout)==='timed-out';
    const reply=receiveMessageOnPort(port1)?.message;
    if (timedOut || reply?.id!==id || typeof reply.value!=='string') {
      close();
      throw Error(refused);
    }
    if (!reply.ok) throw Error(refused);
    return reply.value as string;
  }
  return {call,close};
}
