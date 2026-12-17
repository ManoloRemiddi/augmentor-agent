// Copyright © 2026 Manolo Remiddi · SPDX-License-Identifier: LicenseRef-Augmentor-MIT-Resale-1.0
import test from 'node:test'
import assert from 'node:assert/strict'
import {createServer} from 'node:http'
import {WebSocketServer} from 'ws'
import {createRemoteAdapter} from '../apps/browser/shared/dsh-remote.mjs'

test('Browser history and Stop use live idle status even without turn/end',async t=>{
 const server=createServer(),wss=new WebSocketServer({server}),sockets=[],calls=[],notifications=[]
 wss.on('connection',socket=>{sockets.push(socket);socket.on('message',()=>socket.send(JSON.stringify({type:'item',value:{type:'snapshot',cursor:2,records:[],header:{id:'s'}}})))})
 await new Promise(resolve=>server.listen(0,'127.0.0.1',resolve))
 const adapter=createRemoteAdapter(`http://127.0.0.1:${server.address().port}`,{
  websocketHeaders:async()=>({}),fetch:async(_url,options)=>{
   const body=JSON.parse(options.body);calls.push(body.method)
   const value=body.method==='session/list'?{items:[{sessionId:'s',running:false}]}:body.method==='session/page'?{records:[{event:{seq:1,type:'turn/start'}},{event:{seq:2,type:'step/end'}}],hasMore:false}:{accepted:true}
   return Response.json({type:'server-response',rpcId:body.rpcId,result:{ok:true,value}})
  }
 },frame=>notifications.push(frame))
 t.after(()=>{adapter.close();for(const s of sockets)s.terminate();wss.close();server.close()})
 const history=await adapter.call('session.history',{sessionId:'s'})
 assert.equal(history.running,false);assert.equal(history.events.at(-1).event.type,'step/end')
 assert.equal(notifications.at(-1).params.status,'idle')
 const result=await adapter.call('session.cancel',{sessionId:'s'})
 assert.equal(result.accepted,true);assert.equal(notifications.at(-1).params.status,'idle')
 assert.equal(calls.filter(x=>x==='session/cancel').length,1)
 assert(!calls.includes('session/prompt'))
})

test('Browser transport forwards a stream opening before any model text',async t=>{
 // History resolves on the snapshot. The following WebSocket frames may
 // arrive in separate reads, especially on a busy runner.
 let receivedChunk
 const chunk=new Promise(resolve=>{receivedChunk=resolve})
 const server=createServer(),wss=new WebSocketServer({server}),sockets=[],notifications=[]
 wss.on('connection',socket=>{sockets.push(socket);socket.on('message',()=>{
  for(const value of [
   {type:'snapshot',cursor:0,records:[],header:{id:'s'}},
   {type:'assistant-stream',frame:{type:'start',time:1}},
   {type:'assistant-stream',frame:{type:'chunk',time:2,chunk:{type:'reasoning-delta',text:'Thought'}}}
  ])socket.send(JSON.stringify({type:'item',value}))
 })})
 await new Promise(resolve=>server.listen(0,'127.0.0.1',resolve))
 const adapter=createRemoteAdapter(`http://127.0.0.1:${server.address().port}`,{
  websocketHeaders:async()=>({}),fetch:async(_url,options)=>{
   const body=JSON.parse(options.body)
   const value=body.method==='session/list'?{items:[{sessionId:'s',running:true}]}:{records:[],hasMore:false}
   return Response.json({type:'server-response',rpcId:body.rpcId,result:{ok:true,value}})
  }
 },frame=>{
  notifications.push(frame)
  if(frame.method==='session.event'&&frame.params.event.type==='assistant/chunk')receivedChunk()
 })
 t.after(()=>{adapter.close();for(const s of sockets)s.terminate();wss.close();server.close()})
 await adapter.call('session.history',{sessionId:'s'})
 let timer
 try{
  await Promise.race([chunk,new Promise((_,reject)=>{
   timer=setTimeout(()=>reject(new Error('Missing stream chunk after snapshot')),3000)
  })])
 }finally{clearTimeout(timer)}
 const events=notifications.filter(n=>n.method==='session.event').map(n=>n.params.event)
 assert.deepEqual(events.map(e=>e.type),['assistant/start','assistant/chunk'])
 assert(events.every(e=>e.seq===undefined))
})
