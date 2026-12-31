// Copyright © 2026 Manolo Remiddi · SPDX-License-Identifier: LicenseRef-Augmentor-MIT-Resale-1.0
import test from 'node:test';
import assert from 'node:assert/strict';
import {createRequire} from 'node:module';
import {pathToFileURL} from 'node:url';
import {homedir,tmpdir} from 'node:os';
import {join} from 'node:path';
import {createServer} from 'node:http';
import {once} from 'node:events';
import {existsSync,mkdtempSync,rmSync,readFileSync} from 'node:fs';
import * as discovery from '../adapters/dsh-execution/discovery.mjs';

const root=process.env.DSH_INSTALL_ROOT||join(homedir(),'.local/node/lib/node_modules/@deepseek-ai/dsh');
const require=createRequire(join(root,'package.json'));
const load=async name=>import(pathToFileURL(require.resolve('@deepseek-ai/'+name)).href);
const version=existsSync(join(root,'package.json')) && JSON.parse(readFileSync(join(root,'package.json'))).version;

function stream(res,step) {
  res.writeHead(200,{'content-type':'text/event-stream'});
  const send=(type,fields={})=>res.write('event: '+type+'\ndata: '+JSON.stringify({type,...fields})+'\n\n');
  send('message_start',{message:{usage:{input_tokens:100,output_tokens:1}}});
  const name=step===1?'augmentor_load_tool':'response_metrics';
  send('content_block_start',{index:0,content_block:step<=2?
    {type:'tool_use',id:'call_'+step,name,input:step===1?{name:'response_metrics'}:{}}:
    {type:'text',text:'Recorded result.'}});
  send('content_block_stop',{index:0});
  send('message_delta',{delta:{stop_reason:step<=2?'tool_use':'end_turn'},usage:{output_tokens:25}});
  send('message_stop');res.end();
}

for(const preset of ['augmentor-linux-product','augmentor-browser-product'])test('DSH native discovery: '+preset,{skip:version!=='0.2.0-rc.2',timeout:20000},async t=>{
  const {Context}=await load('cordis'),{createUserMessage}=await load('dsh-llm'),{installModelSelection}=await load('dsh-agent');
  const ctx=new Context(),requests=[],errors=[],store=mkdtempSync(join(tmpdir(),'augmentor-discovery-'));
  const server=createServer(async(req,res)=>{
    let raw='';for await(const chunk of req)raw+=chunk;
    requests.push(JSON.parse(raw));
    if(req.url.endsWith('/chat/completions')){
      res.writeHead(200,{'content-type':'text/event-stream'});
      res.end('data: '+JSON.stringify({id:'fallback',object:'chat.completion.chunk',model:'deepseek-flash',
        choices:[{index:0,delta:{role:'assistant',content:'Fallback ready.'},finish_reason:'stop'}]})+'\n\ndata: [DONE]\n\n');
    }else stream(res,requests.length);
  });
  server.listen(0,'127.0.0.1');await once(server,'listening');
  let handle;
  t.after(async()=>{server.closeAllConnections();server.close();await handle?.dispose();await ctx.fiber.dispose();rmSync(store,{recursive:true,force:true});});
  ctx.on('agent/error',({error})=>errors.push(String(error)));
  for(const name of ['dsh-session-projection','dsh-session','dsh-session-persistence-jsonl','dsh-session-query','dsh-llm','dsh-system-prompt','dsh-tools','dsh-agent','dsh-agent-loop']){
    const m=await load(name);await ctx.plugin(m.default??m,name==='dsh-agent-loop'?{agents:[]}:name.endsWith('-jsonl')?{root:store}:{}).await();
  }
  const {DeepSeekAdapter,resolveAdapterOptions}=await load('dsh-llm-deepseek');
  const connection=resolveAdapterOptions({baseURL:'http://127.0.0.1:'+server.address().port});
  ctx.llm.registerAdapter(['fixture'],new DeepSeekAdapter({options:()=>connection,resolveUserId:()=> 'fixture',resolveAuth:async()=>({headers:{}}),resolveFiles:()=>({}),prepareExtensions:async()=>({fields:{},accept:async()=>{}})}));
  const persona=readFileSync('config/agent-persona.md','utf8')+'\n\n'+readFileSync('config/browser-recovery.md','utf8');
  process.env.AUGMENTOR_DISCOVERY_FIXTURE_KEY='fixture';
  await ctx.plugin(await load('dsh-llm-pi-ai'),{providers:{standard:{api:'openai-completions',
    baseURL:'http://127.0.0.1:'+server.address().port+'/v1',apiKeyEnv:'AUGMENTOR_DISCOVERY_FIXTURE_KEY',
    models:[{id:'deepseek-flash',contextWindow:131072,maxTokens:2048}]}}}).await();
  let called=0;
  for(const name of ['response_metrics','linux_desktop_stop'])ctx.tools.register({name,description:'Fixture '+name,parameters:{type:'object',properties:{}},output:{schema:{type:'string'},render:(_a,text)=>[{type:'text',text}]},execute:async()=>{called++;return 'fixture measurement';}});
  const route={provider:'fixture',model:'deepseek-flash'};
  const selection={current:route};
  handle=await ctx.agents.create({sessionId:'fixture',meta:{cwd:store,agentPreset:preset},agentOptions:route,async setup(c){
    installModelSelection(c,selection);
    await c.plugin(await load('dsh-persona'),{prefix:persona,complete:true,includeRuntimeContext:false}).await();
    await c.plugin(discovery).await();
  }});
  handle.agent.followup(createUserMessage({content:[{type:'text',text:'Measure the response.'}],source:{kind:'user'}}));
  await handle.agent.whenIdle();
  assert.deepEqual(errors,[]);
  assert.equal(requests.length,3);
  assert.equal(requests[0].thinking.type,'enabled');
  assert.match(requests[0].system,/outside that integration/);
  assert(!requests[0].tools.some(t=>t.name==='response_metrics'),JSON.stringify(requests[0].tools));
  assert(requests.every(r=>r.tools.some(t=>t.name==='linux_desktop_stop'&&!t.defer_loading)));
  assert.match(JSON.stringify(requests[0].tools),/response_metrics/);
  assert(requests[1].tools.some(t=>t.name==='response_metrics'));
  assert.match(JSON.stringify(requests[1].messages),/tool_addition/);
  assert.match(JSON.stringify(requests[2].messages),/fixture measurement/);
  assert.equal(called,1);
  selection.current={provider:'standard',model:'deepseek-flash'};
  handle.agent.followup(createUserMessage({content:[{type:'text',text:'Switch route.'}],source:{kind:'user'}}));
  await handle.agent.whenIdle();
  assert.deepEqual(errors,[]);
  assert.equal(requests.length,4);
  const names=requests[3].tools.map(t=>t.function.name);
  assert(names.includes('response_metrics'));
  assert(!names.includes('augmentor_load_tool'));
  assert.equal(called,1);
});

test('DSH preserves direct tools on unsupported routes and isolates catalogue selections',async()=>{
  let loader,assemble;
  const ctx={
    tools:{register(definition){loader=definition;}},
    llm:{resolveModelInfo:async provider=>provider==='native'?{toolUpdate:'addition-only'}:{}},
    on(name,fn){assert.equal(name,'system-prompt/assemble');assemble=fn;}
  };
  discovery.apply(ctx);
  const create=()=>({session:{header:{agentPreset:'augmentor-linux-product'},requestHeader(){}}});
  const first=create(),second=create();
  async function visible(agent,provider='native'){
    const assembly={variables:{provider,model:'deepseek-flash'},tools:[loader,{name:'home_devices'},{name:'home_cancel'}]};
    return (await assemble(assembly,{agent},async()=>assembly)).tools.map(t=>t.name);
  }
  assert.deepEqual(await visible(first,'pi-ai'),['home_devices','home_cancel']);
  assert.deepEqual(await visible(first),[loader.name,'home_cancel']);
  await assert.rejects(loader.execute({name:'bash'},{agent:first}),/current catalogue/);
  await assert.rejects(loader.execute({name:'home_devices'},{agent:first,signal:AbortSignal.abort()}),/abort/i);
  assert.deepEqual(await visible(first),[loader.name,'home_cancel']);
  await loader.execute({name:'home_devices'},{agent:first});
  assert.deepEqual(await visible(first),[loader.name,'home_devices','home_cancel']);
  assert.deepEqual(await visible(second),[loader.name,'home_cancel']);
  second.session.header.origin='subagent';
  assert.deepEqual(await visible(second),['home_devices','home_cancel']);
  await assert.rejects(loader.execute({name:'home_devices'},{agent:second}),/current catalogue/);
});
