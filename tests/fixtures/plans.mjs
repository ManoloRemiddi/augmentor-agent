// Copyright © 2026 Manolo Remiddi · SPDX-License-Identifier: LicenseRef-Augmentor-MIT-Resale-1.0
// Independent local provider, real private Host/SDK; no owner profile/service source.
import assert from 'node:assert/strict';
import http from 'node:http';
import {spawn,execFile} from 'node:child_process';
import {promisify} from 'node:util';
import {once} from 'node:events';
import {mkdtemp,mkdir,readFile,writeFile,rm,realpath} from 'node:fs/promises';
import {tmpdir} from 'node:os';
import {join,resolve} from 'node:path';
import {setTimeout as delay} from 'node:timers/promises';
import {PiConnection} from '../../dist/client/src/socket.js';
import {localConnect} from '../../dist/platform/src/transport.js';
import {pythonExecutable} from '../../dist/platform/src/index.js';
import {privateDir,atomicJson} from '../../dist/runtime/src/storage.js';
import {desktopJobPeer} from './desktop-job-peer.mjs';
export async function until(fn,label,ms=15000){const end=Date.now()+ms;while(Date.now()<end){if(await fn())return;await delay(25);}throw Error('Plan fixture timeout: '+label);}
export async function planFixture(t,{policy='danger-full-access',discovery=false,goalMode,jobMode,desktopMode,questionMode=false,planMode=false,permissionMode=false,forcePrompt=false,voiceMode,metricsMode=false,attachmentMode=false,localRouteMode}={}){
 // The resolved per-user Darwin temp path can push shared-state/dual-memory.sock
 // beyond sockaddr_un. Keep a private mkdtemp profile under the short system root.
 // Keep durable fixtures off the hosted Windows system volume. Use one
 // resolved parent for the private ACL, child processes and cleanup guard.
 const hostedWindows=(process.platform==='win32'&&process.env.GITHUB_ACTIONS==='true'&&process.env.RUNNER_ENVIRONMENT==='github-hosted');
 const fixtureTemp=hostedWindows?await realpath(process.env.RUNNER_TEMP):process.platform==='darwin'?'/private/tmp':tmpdir();
 const root=await realpath(process.platform==='win32'?privateDir(join(fixtureTemp,'augmentor-plan-'+crypto.randomUUID())):await mkdtemp(join(fixtureTemp,'augmentor-plan-'))),config=join(root,'config'),state=join(root,'state'),workspace=join(root,'work');
 const runtime=join(root,'runtime');for(const path of [join(config,'agent'),workspace,runtime])privateDir(path);
 const desktop=desktopMode?await desktopJobPeer(runtime,state,desktopMode):undefined;
 if(forcePrompt){const extension=join(root,'authored-force-prompt.mjs');await writeFile(extension,"export default pi=>pi.on('before_agent_start',event=>({systemPrompt:event.systemPrompt+'\\n\\nAUTHORED_FORCED_PROMPT'}));\n");atomicJson(join(config,'resources.json'),{sources:[extension],skills:[]});}
 const requests=[],children=[],connections=[],frames=[];let lastProviderAt=0;let child,owner,errors='';
 const model=http.createServer(async(req,res)=>{
  if(localRouteMode&&req.method==='GET'&&req.url==='/v1/models'){localRouteMode.metadataReads=(localRouteMode.metadataReads??0)+1;res.writeHead(200,{'content-type':'application/json'}).end(JSON.stringify({data:[{id:localRouteMode.advertised??'plan-fixture'}]}));return;}
  if(req.url!='/v1/chat/completions'){res.writeHead(404).end();return;}
  let raw='';for await(const bytes of req)raw+=bytes;const body=JSON.parse(raw);requests.push(body);lastProviderAt=performance.now();if(localRouteMode?.changeAfterFirst&&requests.length===1)localRouteMode.advertised='different-loaded-model';
  const user=body.messages.findLast(message=>message.role==='user'),text=typeof user?.content==='string'?user.content:user?.content?.map(p=>p.text??'').join('');
  let op;try{op=JSON.parse(text);}catch{op={kind:'read'};}
  if(goalMode?.failGoal&&text?.startsWith('Continue the explicitly started goal')){res.writeHead(500,{'content-type':'application/json'}).end(JSON.stringify({error:{message:'Independent synthetic provider failure'}}));return;}
  res.writeHead(200,{'content-type':'text/event-stream'});
  const send=(delta,finish=null)=>res.write('data: '+JSON.stringify({id:'plan-fixture',object:'chat.completion.chunk',model:'plan-fixture',choices:[{index:0,delta,finish_reason:finish}]})+'\n\n');
  const last=body.messages.at(-1),proposal=body.messages.findLast(m=>m.role==='assistant'&&m.tool_calls?.length),toolName=proposal?.tool_calls?.at(-1)?.function?.name;
  if(discovery&&op.kind==='discover'){
   const name=last?.role!=='tool'?'tool_search':toolName==='tool_search'?op.tool:null;
   if(name)send({role:'assistant',tool_calls:[{index:0,id:'probe-'+requests.length,type:'function',function:{name,arguments:JSON.stringify(name==='tool_search'?{query:op.tool,limit:1}:op.args??{})}}]},'tool_calls');
   else send({role:'assistant',content:'Probe finished.'},'stop');
   res.end('data: [DONE]\n\n');return;
  }
  if(attachmentMode&&op.kind==='read-attachment'){
   if(last?.role!=='tool'){
    const text=body.messages.filter(m=>m.role==='user').flatMap(m=>typeof m.content==='string'?[m.content]:m.content?.filter(p=>p.type==='text').map(p=>p.text)??[]).findLast(text=>text.includes('Attached files (read their exact contents using the file tools):'));
    const record=text?.split('Attached files (read their exact contents using the file tools):\n').at(-1)?.split('\n')[0],guide=body.messages.filter(m=>m.role==='user').flatMap(m=>typeof m.content==='string'?[m.content]:m.content?.filter(p=>p.type==='text').map(p=>p.text)??[]).find(text=>text.startsWith('Managed attachments were copied into this profile.'));
    const path=record?JSON.parse(record).path:guide?JSON.parse(guide.split('\n').at(-1))[0].current:undefined;if(!path)throw Error('Authored provider has no effective attachment path');
    send({role:'assistant',tool_calls:[{index:0,id:'relocated-read-'+requests.length,type:'function',function:{name:'read',arguments:JSON.stringify({path})}}]},'tool_calls');
   }else send({role:'assistant',content:'Authored attachment result: '+JSON.stringify(last.content)},'stop');
   res.end('data: [DONE]\n\n');return;
  }
  if(metricsMode){
   const id='metrics-fixture-'+requests.length,chunk=(delta,finish=null)=>({id,object:'chat.completion.chunk',model:'plan-fixture',choices:[{index:0,delta,finish_reason:finish}]}),emit=value=>res.write('data: '+JSON.stringify(value)+'\n\n');
   if(last?.role!=='tool'){
    emit(chunk({role:'assistant',reasoning_content:'Authored private reasoning; not a preview.'}));
    emit(chunk({content:op.text??'Authored response measured before its tool call.'}));
    emit(chunk({tool_calls:[{index:0,id:'metrics-call-'+requests.length,type:'function',function:{name:'response_metrics',arguments:JSON.stringify(op.arguments??{limit:3})}}]},'tool_calls'));
   }else emit(chunk({role:'assistant',content:'Authored metrics tool result received.'},'stop'));
   if(!op.omitUsage)emit({id,choices:[],usage:{prompt_tokens:20,completion_tokens:10,total_tokens:30},...(last?.role!=='tool'&&op.serverTiming?{timings:{predicted_n:12,predicted_ms:240,predicted_per_second:50}}:{})});
   res.end('data: [DONE]\n\n');return;
  }
  if(permissionMode&&['permission-write','permission-hold-write'].includes(op.kind)){
   const complete=()=>{if(res.writableEnded||res.destroyed)return;if(last?.role!=='tool')send({role:'assistant',tool_calls:[{index:0,id:'permission-'+requests.length,type:'function',function:{name:'write',arguments:JSON.stringify({path:op.path,content:'Authored permission action.'})}}]},'tool_calls');else send({role:'assistant',content:'Authored permission result received.'},'stop');res.end('data: [DONE]\n\n');};
   if(op.kind==='permission-hold-write'&&last?.role!=='tool'){send({role:'assistant',content:'Authored provider awaiting a permission choice. '});permissionMode.release=complete;return;}complete();return;
  }
  if(planMode){
   if(planMode.goalReview&&text?.startsWith('Continue the explicitly started goal'))op={kind:'mode-review',plan:'# Authored goal plan\n\nWait for the human review.'};
   const tool=(name,args)=>send({role:'assistant',tool_calls:[{index:0,id:'mode-'+requests.length,type:'function',function:{name,arguments:JSON.stringify(args)}}]},'tool_calls');
   if(op.kind==='mode-hold'){send({role:'assistant',content:'Authored provider holding for a mode selection. '});const timer=setInterval(()=>send({content:' '}),100);if(typeof planMode==='object')planMode.release=()=>{clearInterval(timer);if(!res.writableEnded){send({content:'Authored held response released.'},'stop');res.end('data: [DONE]\n\n');}};res.once('close',()=>clearInterval(timer));return;}
   if(op.kind==='mode-review'&&last?.role!=='tool')tool('exit_plan_mode',{plan:op.plan});
   else if(op.kind==='mode-review'&&toolName==='exit_plan_mode'&&op.write)tool('write',{path:op.write,content:'This write still needs existing tool permission.'});
   else send({role:'assistant',content:'Authored plan-mode result received.'},'stop');
   res.end('data: [DONE]\n\n');return;
  }
  if(questionMode){
   if(last?.role!=='tool')send({role:'assistant',tool_calls:[{index:0,id:'question-'+requests.length,type:'function',function:{name:'ask_user',arguments:JSON.stringify(op.input)}}]},'tool_calls');
   else send({role:'assistant',content:'Authored human answer received.'},'stop');
   res.end('data: [DONE]\n\n');return;
  }
  if(desktopMode){
   const tool=(name,args={})=>send({role:'assistant',tool_calls:[{index:0,id:'desktop-call-'+requests.length,type:'function',function:{name,arguments:JSON.stringify(args)}}]},'tool_calls');
   const worker=body.tools?.some(tool=>tool.function.name==='desktop_finish');
   if(worker){
    for(const message of body.messages.filter(message=>message.role==='user')){const value=typeof message.content==='string'?message.content:message.content?.map(part=>part.text??'').join('');try{const brief=JSON.parse(value);if(typeof brief.task==='string'&&typeof brief.successCriteria==='string'){op=brief;break;}}catch{}}
    if(desktopMode.holdBeforeConnect||desktopMode.holdAfterAction&&toolName==='desktop_action'){
     send({role:'assistant',content:'Synthetic desktop provider holding. '});const timer=setInterval(()=>send({content:' '}),100);res.once('close',()=>clearInterval(timer));return;
    }
    if(!toolName)tool('desktop_connect');
    else if(toolName==='desktop_connect'||toolName==='desktop_action')tool('desktop_snapshot');
    else if(toolName==='desktop_snapshot'&&!body.messages.some(m=>m.role==='assistant'&&m.tool_calls?.some(c=>c.function.name==='desktop_action'))){
     const result=body.messages.findLast(message=>message.role==='tool'),metadata=typeof result.content==='string'?result.content:result.content.find(p=>p.type==='text')?.text;tool('desktop_action',{token:JSON.parse(metadata).token,kind:'click',x:0,y:0});
    }else tool('desktop_finish',{status:'completed',summary:op.task,verification:op.successCriteria});
   }else if(op.kind==='desktop-direct'&&last?.role!=='tool')tool(op.tool,{});
   else if(op.kind==='desktop-parent'&&last?.role!=='tool')tool('desktop_delegate',op.brief);
   else if(op.kind==='desktop-parent'&&desktopMode.doubleDelegate&&toolName==='desktop_delegate'&&!body.messages.some(m=>m.role==='tool'&&String(m.content).includes('Only one desktop delegation')))tool('desktop_delegate',op.brief);
   else send({role:'assistant',content:op.reply??'Synthetic parent result; inspect evidence.'},'stop');
   res.write('data: '+JSON.stringify({id:'desktop-usage',object:'chat.completion.chunk',choices:[],usage:{prompt_tokens:10,completion_tokens:5,total_tokens:15}})+'\n\n');res.end('data: [DONE]\n\n');return;
  }
  if(jobMode){
   if(text?.startsWith('Delegated task from the parent conversation.')){try{op=JSON.parse(text.split('\n\n').slice(1).join('\n\n'));}catch{op={kind:'worker-reply'};}}
   const tool=(name,args)=>send({role:'assistant',tool_calls:[{index:0,id:'job-call-'+requests.length,type:'function',function:{name,arguments:JSON.stringify(args)}}]},'tool_calls');
   if(op.kind==='worker-hold'){send({role:'assistant',content:'Synthetic delegated worker holding. '});const timer=setInterval(()=>send({content:' '}),100);res.once('close',()=>clearInterval(timer));return;}
   if(op.kind==='worker-loop'||last?.role!=='tool'&&['worker-write','worker-forbidden','worker-nested'].includes(op.kind))tool(op.kind==='worker-nested'?'worker_nested':op.kind==='worker-loop'?'read':'write',op.kind==='worker-nested'?{path:op.path}:{path:op.path,content:op.content??'Independent synthetic worker output'});
   else if(op.kind==='job-start'&&last?.role!=='tool')tool('job_start',op.spec);
   else if(op.kind==='job-start'&&toolName==='job_start')tool('job_wait',{jobId:JSON.parse(last.content).job.id,timeoutMs:10000});
   else if(op.kind==='job-start'&&toolName==='job_wait')tool('job_read',{jobId:JSON.parse(last.content).job.id});
   else send({role:'assistant',content:op.reply??'Synthetic job reply; verify tool outcomes.'},'stop');
   res.write('data: '+JSON.stringify({id:'job-usage',object:'chat.completion.chunk',choices:[],usage:{prompt_tokens:10,completion_tokens:5,total_tokens:15}})+'\n\n');
   res.end('data: [DONE]\n\n');return;
  }

  if(goalMode){
   const tool=(name,args)=>send({role:'assistant',tool_calls:[{index:0,id:'goal-'+requests.length,type:'function',function:{name,arguments:JSON.stringify(args)}}]},'tool_calls');
   if(last?.role!=='tool')tool('get_goal',{});
   else if(toolName==='get_goal'){
    const view=JSON.parse(last.content),g=view.goal,expectedRef=g?{id:g.id,revision:g.revision}:null;
    if(op.kind==='goal-create')tool('create_goal',{expectedRef,...op.change});
    else if(op.kind==='goal-update')tool('update_goal',{expectedRef,...op.change});
    else if(text?.startsWith('Continue the explicitly started goal')&&goalMode.hold){
     send({role:'assistant',content:'Synthetic goal round holding after admission. '});const timer=setInterval(()=>send({content:' '}),100);res.once('close',()=>clearInterval(timer));return;
    }else if(text?.startsWith('Continue the explicitly started goal')&&goalMode.completeAfter&&g?.roundsStarted>=goalMode.completeAfter)tool('update_goal',{operation:'complete',expectedRef});
    else send({role:'assistant',content:'Synthetic goal progress report.'},'stop');
   }else send({role:'assistant',content:'Synthetic goal tool result observed.'},'stop');
   res.end('data: [DONE]\n\n');return;
  }

  if(last?.role!=='tool')send({role:'assistant',tool_calls:[{index:0,id:'plan-read-call',type:'function',function:{name:'plan_read',arguments:'{}'}}]},'tool_calls');
  else if(toolName==='plan_read'&&op.kind==='update'){
   const result=JSON.parse(last.content),args={expectedRevision:op.expectedRevision??result.revision,title:op.title,steps:op.steps};
   send({role:'assistant',tool_calls:[{index:0,id:'plan-update-call',type:'function',function:{name:'plan_update',arguments:JSON.stringify(args)}}]},'tool_calls');
  }else if(op.slow){send({role:'assistant',content:'Synthetic provider holding after the recorded plan. '});const timer=setInterval(()=>send({content:' '}),100);res.once('close',()=>clearInterval(timer));return;}
  else send({role:'assistant',content:'Synthetic planning reply. The tools report progress without verifying task completion.'},'stop');
  res.end('data: [DONE]\n\n');
 });model.listen(0,'127.0.0.1');await once(model,'listening');
 const selection={provider:'fixture',model:discovery?'deepseek-flash':'plan-fixture'};
 atomicJson(join(config,'agent','models.json'),{providers:{fixture:{api:'openai-completions',baseUrl:'http://127.0.0.1:'+model.address().port+'/v1',apiKey:'synthetic-plan-key',models:[{id:selection.model,name:'Synthetic planning provider',reasoning:discovery,...(discovery?{compat:{thinkingFormat:'deepseek',requiresReasoningContentOnAssistantMessages:true}}:{}),input:desktopMode&&!desktopMode.textOnly?['text','image']:['text'],contextWindow:131072,maxTokens:2048},...(discovery?[{id:'standard',name:'Standard fixture',reasoning:false,input:['text'],contextWindow:131072,maxTokens:2048}]:[])]}}});
 atomicJson(join(config,'settings.json'),{revision:0,defaultPreset:policy,pinned:[],hidden:[],defaultModel:selection,observation:{capturePayloads:true}});
 const env=Object.fromEntries(Object.entries(process.env).filter(([k])=>!/^(AUGMENTOR_|DSH_|PI_)/.test(k)));
 Object.assign(env,{HOME:root,XDG_CONFIG_HOME:join(root,'xdg-config'),XDG_STATE_HOME:join(root,'xdg-state'),XDG_DATA_HOME:join(root,'xdg-data'),XDG_CACHE_HOME:join(root,'xdg-cache'),XDG_RUNTIME_DIR:runtime,AUGMENTOR_PI_CONFIG:config,AUGMENTOR_PI_STATE:state,AUGMENTOR_SHARED_STATE:join(root,'shared-state'),AUGMENTOR_SHARED_DATA:join(root,'shared-data'),AUGMENTOR_PI_LINUX_TOOLS:desktopMode||questionMode?'1':'0',AUGMENTOR_DESKTOP_NO_AUTOSTART:'1',AUGMENTOR_HARNESS:'1',PI_OFFLINE:'1'});
 if(hostedWindows)Object.assign(env,{TEMP:fixtureTemp,TMP:fixtureTemp});
 if(localRouteMode)env.AUGMENTOR_PI_LLAMA_CPP_PROVIDERS='fixture';
 if(voiceMode)env.RESONANT_VOICE_HOME=voiceMode.home;
 // Keep only the explicitly resolved component interpreter in this private
 // profile; source Windows proofs use the hash-locked prepared interpreter.
 env.AUGMENTOR_PYTHON=pythonExecutable();
 if(desktopMode&&process.platform==='darwin'){
  // Satisfy the existing installed-helper presence gate in this synthetic profile.
  // Actual control goes to the private wire peer; this stub cannot capture/input.
  env.AUGMENTOR_MACOS_HELPER=join(root,'synthetic-macos-helper');await writeFile(env.AUGMENTOR_MACOS_HELPER,'#!/bin/sh\nexit 3\n',{mode:0o700});
 }
 const source=resolve(process.env.AUGMENTOR_PI_TEST_ROOT??'.');
 async function start(){
  const profile=process.env.AUGMENTOR_TEST_HOST_TIMING==='1'||
   hostedWindows;
  const preload=profile?['--import',new URL('./host-timing.mjs',import.meta.url).href]:[];
  errors='';child=spawn(process.execPath,[...preload,join(source,'dist/runtime/src/main.js')],{env,cwd:workspace,stdio:['ignore','pipe','pipe']});children.push(child);let ready=false;
  child.stdout.on('data',data=>{for(const line of String(data).split('\n'))try{
    const message=JSON.parse(line);
    if(message.ready)ready=true;
    const values=message.profileMs;
    if(profile&&Array.isArray(values)&&values.length===10&&values.every(Number.isSafeInteger))
     t.diagnostic('Host ms [elapsed,loopMax,loopP99,wait,spawn,handshake,reply,starts,handshakes,replies]: '+values.join(','));
   }catch{}});child.stderr.on('data',data=>errors+=data);
  await until(()=>{assert.equal(child.exitCode,null,errors);return ready;},'owner startup');
  const socket=localConnect(join(state,'runtime.sock'));await once(socket,'connect');owner=new PiConnection(socket,frame=>frames.push(frame));connections.push(owner);await call('host.hello',{protocol:'augmentor-pi/1'});
 }
 async function stop(){owner?.close();if(child?.exitCode===null&&child.signalCode===null){const ended=once(child,'exit');child.kill('SIGTERM');await ended;}}
 async function shutdown(){
  const ended=once(child,'exit');
  assert.equal((await call('host.shutdown')).accepted,true);
  owner.close();
  assert.deepEqual(await ended,[0,null]);
 }
 async function crash(){owner?.close();if(child?.exitCode===null&&child.signalCode===null){const ended=once(child,'exit');child.kill('SIGKILL');await ended;}}
 t.after(async()=>{for(const connection of connections)connection.close();for(const process of children)if(process.exitCode===null&&process.signalCode===null){const ended=once(process,'exit');process.kill('SIGTERM');await ended;}model.closeAllConnections();await new Promise(done=>model.close(done));await desktop?.close();
  if(process.platform==='win32'){
   const {stdout}=await promisify(execFile)(pythonExecutable(),['-I','-Xutf8','-B',resolve('tests/fixtures/windows-plan-cleanup.py'),source,root],{env,windowsHide:true,timeout:55000,maxBuffer:65536});
   t.diagnostic('Private companion cleanup: '+stdout.trim());
  }
  await rm(root,{recursive:true,force:true,maxRetries:5,retryDelay:100});});
 // Report only the operation name, never synthetic request payloads or profiles.
 // This identifies a stalled Windows boundary even if a later file cannot exit.
 const call=async(method,params={})=>{try{return await owner.call(method,params);}catch(error){error.message=method+': '+error.message;throw error;}};
 if(process.platform==='win32'){
  const {stdout}=await promisify(execFile)(pythonExecutable(),['-I','-Xutf8','-B',resolve('tests/fixtures/windows-plan-cleanup.py'),source,root,'--prepare'],{env,windowsHide:true,timeout:35000,maxBuffer:65536});
  t.diagnostic('Private companion preparation: '+stdout.trim());
 }
 await start();
 async function settled(sid){
  const started=performance.now(),initialRequests=requests.length;
  let polls=0,longestMs=0,compacting=false,jobsRunning=false;
  try{
   await until(async()=>{
    const before=performance.now();
    const item=(await call('session.list')).items.find(m=>m.sessionId===sid);
    polls++;longestMs=Math.max(longestMs,Math.round(performance.now()-before));
    compacting=!!item?.compacting;jobsRunning=!!item?.jobsRunning;
    return !item?.running;
   },'settled '+sid);
  }catch(error){
   // Never include provider messages, local paths, or raw companion output.
   t.diagnostic('Settlement timing: '+JSON.stringify({
    waitedMs:Math.round(performance.now()-started),polls,longestMs,compacting,jobsRunning,
    requestsWhileWaiting:requests.length-initialRequests,
    lastProviderMs:lastProviderAt>=started?Math.round(lastProviderAt-started):null,
    memoryWarnings:errors.split('[augmentor-memory]').length-1,stderrBytes:Buffer.byteLength(errors)
   }));
   throw error;
  }
 }
 async function prompt(sid,op,{wait=true}={}){const result=await call('session.prompt',{sessionId:sid,requestId:crypto.randomUUID(),content:[{type:'text',text:JSON.stringify(op)}]});if(wait)await settled(sid);return result;}
 async function native(sid){const meta=JSON.parse(await readFile(join(state,'sessions',sid+'.meta.json'),'utf8'));return {file:meta.file,bytes:await readFile(meta.file)};}
 const link=()=>readFile(join(state,'harness.json'),'utf8').then(JSON.parse);
 return {root,env,workspace,state,config,selection,requests,frames,desktop,call,prompt,settled,native,link,stop,shutdown,crash,start,errors:()=>errors};
}
