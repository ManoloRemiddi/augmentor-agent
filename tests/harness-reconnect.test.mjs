// Copyright © 2026 Manolo Remiddi · SPDX-License-Identifier: LicenseRef-Augmentor-MIT-Resale-1.0
import test from 'node:test';
import assert from 'node:assert/strict';
import {DshPiController} from '../apps/harness/dsh-pi-controller.mjs';
import {HarnessServer} from '../dist/runtime/src/harness-server.js';

const lost=()=>Response.json({error:{code:'events/watch-lost',message:'missing'}},{status:400});
function client(fetcher=async()=>lost()){
 const c=new DshPiController('fixture',fetcher);
 c.update({phase:'ready',sessionId:'a'});
 return c;
}

test('reconnect uses current session once, preserving an unresolved send without replay',async t=>{
 const original=Object.getOwnPropertyDescriptor(globalThis,'sessionStorage');
 Object.defineProperty(globalThis,'sessionStorage',{configurable:true,value:{setItem(){}}});
 t.after(()=>{if(original)Object.defineProperty(globalThis,'sessionStorage',original);else delete globalThis.sessionStorage;});
 const c=client(),calls=[];
 c.pending.set('a',{id:'held'});
 c.hydrate=async()=>{};
 c.rpc=async(method,{sessionId})=>{
   assert.equal(sessionId,'a');calls.push(method);
   if(method==='events.subscribe')return {cursor:8,pending:[]};
   if(method==='session.history')return {events:[{event:{type:'assistant/message'}}]};
   if(method==='observation.list')return {records:[]};
   assert.ok(['session.models','session.queue','session.goal','session.compaction','session.reasoning'].includes(method));
   return {};
 };
 await Promise.all([c.poll(),c.poll()]);
 assert.equal(c.cursor,8);
 assert.equal(c.state.unconfirmed.id,'held');
 assert.equal(c.state.events.length,1);
 assert.equal(c.state.phase,'ready');
 await assert.rejects(c.poll(),/Reopen/);
 assert.equal(calls.filter(x=>x==='events.subscribe').length,1);
});

test('stale responses and authorization errors cannot switch or resubscribe a tab',async()=>{
 const c=client(async()=>{c.epoch++;c.update({sessionId:'b'});return lost();});
 c.open=()=>assert.fail('wrong tab');
 await c.poll();
 c.fetcher=async()=>Response.json({error:{code:'events/watch-lost',message:'denied'}},{status:403});
 await assert.rejects(c.poll(),/denied/);
});

test('only an authorized missing watch returns a recoverable signal',async t=>{
 const server=new HarnessServer({getMeta:id=>{if(id!=='a')throw Error('unknown');return {id};}});
 const link=await server.start(0);
 t.after(()=>server.close());
 const read=async(id,token=server.token)=>{
  const response=await fetch(link.origin+'/api/events?sessionId='+id+'&clientId=viewer&after=0',{headers:{Authorization:'Bearer '+token}});
  return [response.status,(await response.json()).error?.code];
 };
 assert.deepEqual(await read('a'),[400,'events/watch-lost']);
 assert.notEqual((await read('b'))[1],'events/watch-lost');
 assert.notEqual((await read('a','invalid'))[1],'events/watch-lost');
 assert.equal(server.watches.size,0);
});
