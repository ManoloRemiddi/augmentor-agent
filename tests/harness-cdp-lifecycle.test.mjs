// Copyright © 2026 Manolo Remiddi · SPDX-License-Identifier: LicenseRef-Augmentor-MIT-Resale-1.0
// Authored CDP peer: no browser/owner profile or private supplier material.
import test from 'node:test';import assert from 'node:assert/strict';import {once} from 'node:events';import {setTimeout as delay} from 'node:timers/promises';import {WebSocketServer} from 'ws';import {harnessCdp} from './fixtures/harness-cdp.mjs';
async function fixture(t){
 const server=new WebSocketServer({host:'127.0.0.1',port:0});await once(server,'listening');const connection=once(server,'connection'),panel=await harnessCdp('ws://127.0.0.1:'+server.address().port),[peer]=await connection,packets=[];peer.on('message',raw=>packets.push(JSON.parse(raw)));t.after(async()=>{panel.close();for(const socket of server.clients)socket.terminate();await new Promise(resolve=>server.close(resolve));});
 const packet=async method=>{const end=Date.now()+1000;while(Date.now()<end){const found=packets.find(p=>p.method===method);if(found)return found;await delay(5);}throw Error('Authored CDP request not observed: '+method);},respond=(request,result={})=>peer.send(JSON.stringify({id:request.id,result,...(request.sessionId?{sessionId:request.sessionId}:{})})),event=(method,params={},sessionId)=>peer.send(JSON.stringify({method,params,...(sessionId?{sessionId}:{})}));
 const barrier=async()=>{const p=panel.call('Authored.barrier'),request=await packet('Authored.barrier');packets.splice(packets.indexOf(request),1);respond(request);await p;};return {panel,peer,packets,packet,respond,event,barrier};
}
const track=promise=>{const state={status:'pending'};state.done=promise.then(value=>{state.status='resolved';state.value=value;},error=>{state.status='rejected';state.error=error;});return state;};
test('context retirement abandons only the exact opt-in observation; actions/other sessions stay unknown and late replies cannot resolve a fresh read',{timeout:5000},async t=>{
 const f=await fixture(t),params={contextId:7,expression:'PRIVATE_AUTHORED_EXPRESSION'},read=track(f.panel.read('Runtime.evaluate',params,'child')),other=track(f.panel.read('Runtime.evaluate',{contextId:7,expression:'OTHER'},'other')),action=track(f.panel.call('Runtime.evaluate',{contextId:7,expression:'ACT_ONCE'},'child'));await f.packet('Runtime.evaluate');params.contextId=99;
 f.event('Runtime.executionContextDestroyed',{executionContextId:7},'child');await f.barrier();assert.equal(read.status,'rejected');assert.equal(read.error.code,'CDP_OBSERVATION_RETIRED');assert.equal(other.status,'pending');assert.equal(action.status,'pending');assert(!String(read.error).includes('PRIVATE_'));
 const original=f.packets.find(p=>p.method==='Runtime.evaluate'&&p.params.expression==='PRIVATE_AUTHORED_EXPRESSION'),fresh=track(f.panel.read('Runtime.evaluate',{contextId:8,expression:'FRESH'},'child'));await f.barrier();f.respond(original,{result:{value:'LATE_OLD_VALUE'}});await f.barrier();assert.equal(fresh.status,'pending');
 for(const p of f.packets.filter(p=>p.method==='Runtime.evaluate'&&p!==original))f.respond(p,{result:{value:p.params.expression}});await Promise.all([other.done,action.done,fresh.done]);assert.equal(action.value.result.value,'ACT_ONCE');assert.equal(fresh.value.result.value,'FRESH');assert.equal(f.packets.filter(p=>p.params.expression==='ACT_ONCE').length,1);assert(!JSON.stringify(f.panel.lifecycle).includes('PRIVATE_'));assert.deepEqual(f.panel.errors,[]);
});
test('detached sessions are retired before another observation can be sent; action methods cannot use the observation API',{timeout:5000},async t=>{
 const f=await fixture(t),read=track(f.panel.read('Page.getFrameTree',{},'child'));await f.packet('Page.getFrameTree');f.event('Target.detachedFromTarget',{sessionId:'child',targetId:'authored-target'});await f.barrier();await read.done;assert.equal(read.error.code,'CDP_OBSERVATION_RETIRED');const count=f.packets.length;await assert.rejects(()=>f.panel.read('Runtime.evaluate',{contextId:2},'child'),{code:'CDP_OBSERVATION_RETIRED'});await assert.rejects(()=>f.panel.read('Input.dispatchMouseEvent',{type:'mousePressed'}),/Not a supported/);assert.equal(f.packets.length,count);assert.deepEqual(f.panel.errors,[]);
});
test('cleared contexts and detached frames retire their own observations without invalidating a different frame or root',{timeout:5000},async t=>{
 const f=await fixture(t),child=track(f.panel.read('Runtime.evaluate',{contextId:2},'child')),root=track(f.panel.read('Runtime.evaluate',{contextId:2}));await f.packet('Runtime.evaluate');for(const [method,params] of [['Runtime.executionContextDestroyed',{}],['Target.detachedFromTarget',{sessionId:''}],['Page.frameDetached',{}]])f.event(method,params);await f.barrier();assert.equal(child.status,'pending');assert.equal(root.status,'pending');f.event('Runtime.executionContextsCleared',{},'child');await f.barrier();assert.equal(child.status,'rejected');assert.equal(root.status,'pending');f.respond(f.packets.find(p=>p.method==='Runtime.evaluate'&&!p.sessionId),{result:{value:'ROOT'}});await root.done;
 const targets=track(f.panel.read('Target.getTargets')),tree=track(f.panel.read('Page.getFrameTree'));await f.packet('Target.getTargets');f.event('Runtime.executionContextsCleared',{});await f.barrier();assert.equal(targets.status,'pending','target inventory is independent of a JavaScript world');assert.equal(tree.status,'pending','frame inventory survives a JavaScript world transition');f.respond(f.packets.find(p=>p.method==='Target.getTargets'),{targetInfos:[]});f.respond(f.packets.find(p=>p.method==='Page.getFrameTree'),{frameTree:{frame:{id:'root'}}});await Promise.all([targets.done,tree.done]);
 const one=track(f.panel.read('Page.createIsolatedWorld',{frameId:'one'})),two=track(f.panel.read('Page.createIsolatedWorld',{frameId:'two'}));await f.packet('Page.createIsolatedWorld');f.event('Page.frameDetached',{frameId:'one',reason:'remove'});await f.barrier();assert.equal(one.status,'rejected');assert.equal(two.status,'pending');f.respond(f.packets.find(p=>p.params.frameId==='two'),{executionContextId:5});await two.done;
});
test('closing an observation transport settles pending reads, preserves page errors and bounds payload-free lifecycle diagnostics',{timeout:5000},async t=>{
 const f=await fixture(t);for(let n=0;n<300;n++)f.event('Runtime.executionContextCreated',{context:{id:n,uniqueId:'authored-'+n,auxData:{frameId:'frame'}}});f.event('Runtime.exceptionThrown',{exceptionDetails:{text:'Authored page error'}});f.event('Log.entryAdded',{entry:{level:'error',text:'Authored console error'}});await f.barrier();assert.equal(f.panel.lifecycle.length,128);assert.equal(f.panel.contextCount,256);assert.equal(f.panel.errors.length,2);
 const p=track(f.panel.read('Runtime.evaluate',{contextId:1,expression:'PRIVATE_BODY'}));await f.packet('Runtime.evaluate');f.peer.close();await p.done;assert.equal(p.error.code,'CDP_OBSERVATION_RETIRED');await assert.rejects(()=>f.panel.read('Target.getTargets'),{code:'CDP_OBSERVATION_RETIRED'});assert.equal(f.panel.errors.length,2);assert(!JSON.stringify(f.panel.lifecycle).includes('PRIVATE_BODY'));
});
test('a reused numeric context ID never replaces the saved unique identity or lets late old destruction retire its replacement',{timeout:5000},async t=>{
 const f=await fixture(t);f.event('Runtime.executionContextCreated',{context:{id:7,uniqueId:'old',auxData:{frameId:'frame'}}},'child');await f.barrier();const identity=f.panel.context(7,'child'),old=track(f.panel.read('Runtime.evaluate',{uniqueContextId:identity.uniqueId},'child'));await f.packet('Runtime.evaluate');f.event('Runtime.executionContextDestroyed',{executionContextId:7,executionContextUniqueId:'old'},'child');f.event('Runtime.executionContextCreated',{context:{id:7,uniqueId:'new',auxData:{frameId:'frame'}}},'child');await f.barrier();assert.equal(old.status,'rejected');assert.equal(identity.uniqueId,'old');assert.equal(f.panel.context(7,'child').uniqueId,'new');const fresh=track(f.panel.read('Runtime.evaluate',{uniqueContextId:'new'},'child'));f.event('Runtime.executionContextDestroyed',{executionContextId:7,executionContextUniqueId:'old'},'child');await f.barrier();assert.equal(fresh.status,'pending');assert.equal(f.panel.context(7,'child').uniqueId,'new');f.respond(f.packets.find(p=>p.params.uniqueContextId==='new'),{result:{value:'current'}});await fresh.done;assert.equal(fresh.value.result.value,'current');
});

test('late paused traffic during Fetch.disable is released by Chromium, not continued twice',{timeout:5000},async t=>{
 const f=await fixture(t);
 f.panel.pauseRpcMethods=new Set(['models.accountStatus']);
 const paused=id=>f.event('Fetch.requestPaused',{requestId:id,request:{postData:JSON.stringify({method:'session.list'})}});
 const disabling=f.panel.call('Fetch.disable');
 const disable=await f.packet('Fetch.disable');
 paused('late');
 f.respond(disable);
 await disabling;
 await f.barrier();
 assert.equal(f.packets.some(p=>p.method==='Fetch.continueRequest'),false);
 assert.deepEqual(f.panel.pausedRequests,[]);
 const enabling=f.panel.call('Fetch.enable');
 f.respond(await f.packet('Fetch.enable'));
 await enabling;
 paused('current');
 const next=await f.packet('Fetch.continueRequest');
 assert.equal(next.params.requestId,'current');
 f.respond(next);
 await f.barrier();
 assert.deepEqual(f.panel.errors,[]);
});
