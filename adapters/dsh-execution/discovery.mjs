// Copyright © 2026 Manolo Remiddi · SPDX-License-Identifier: LicenseRef-Augmentor-MIT-Resale-1.0
import {onDemand} from '../../dist/contracts/src/tool-catalogue.js';

export const name='augmentor-discovery';
export const inject=['tools','llm'];
const loader='augmentor_load_tool';
const presets=new Set(['augmentor-linux-product','augmentor-browser-product']);

export function apply(ctx) {
  // DSH records the effective headers and projects their differences for the
  // selected provider. Never send provider-specific flags or run tools here.
  const sessions=new WeakMap();
  ctx.tools.register({
    name:loader,description:'Load a tool definition by exact name for the next step.',
    parameters:{type:'object',properties:{name:{type:'string'}},required:['name'],additionalProperties:false},
    augmentorExecution:{effect:()=> 'read'},
    output:{schema:{type:'string'},render:(_args,text)=>[{type:'text',text}]},
    async execute({name},exec) {
      const current=sessions.get(exec.agent);
      if(!current?.available.has(name))throw Error('Choose a tool in the current catalogue.');
      exec.signal?.throwIfAborted();
      current.loaded.add(name);
      return 'Definition selected for the next request: '+name;
    }
  });
  ctx.on('system-prompt/assemble',async (_input,{agent,signal},next)=>{
    const assembly=await next();
    const tools=assembly.tools.filter(t=>t.name!==loader);
    const fallback=()=>{sessions.delete(agent);return {...assembly,tools};};
    const header=agent?.session.header;
    const {provider,model}=assembly.variables;
    if(!presets.has(header?.agentPreset)||header.origin==='subagent'||header.parentSession||
       model!=='deepseek-flash'||!provider||!assembly.tools.some(t=>t.name===loader)||
       tools.some(t=>t.name==='run_code'))return fallback();
    let info;
    try{info=await ctx.llm.resolveModelInfo(provider,model,signal);}
    catch{signal?.throwIfAborted();return fallback();}
    if(!['addition-only','in-history'].includes(info.toolUpdate))return fallback();
    const previous=agent.session.requestHeader()?.tools??[];
    const loaded=sessions.get(agent)?.loaded??new Set(previous.some(t=>t.name===loader)
      ? previous.filter(t=>onDemand(t.name)).map(t=>t.name) : []);
    const available=new Set(tools.filter(t=>onDemand(t.name)).map(t=>t.name));
    if(!available.size)return fallback();
    sessions.set(agent,{available,loaded});
    const names=[...available];
    return {...assembly,tools:assembly.tools.filter(t=>!available.has(t.name)||loaded.has(t.name))
      .map(t=>t.name!==loader?t:{...t,description:t.description+' Catalogue: '+names.join(', ')})};
  },{prepend:true});
}
