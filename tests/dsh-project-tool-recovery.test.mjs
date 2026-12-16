// Copyright © 2026 Manolo Remiddi · SPDX-License-Identifier: LicenseRef-Augmentor-MIT-Resale-1.0
import test from 'node:test';import assert from 'node:assert/strict';import {mkdtemp,mkdir,readFile,writeFile,readdir,rm,realpath} from 'node:fs/promises';import {existsSync} from 'node:fs';import {join,resolve} from 'node:path';import {tmpdir} from 'node:os';import {createHash} from 'node:crypto';import {pathToFileURL} from 'node:url';
import {authoredToolRecoveryProject} from './fixtures/dsh-tool-recovery-project.mjs';import {toolOwnership} from '../apps/harness/dsh-call-identity.mjs';import {projectChat} from '../apps/harness/chat-projection.js';import {projectDsh} from '../apps/harness/dsh-pi-projection.mjs';
const root=resolve(process.env.AUGMENTOR_PI_TEST_ROOT??'.'),{importDshProject,dshHistoryCut}=await import(pathToFileURL(join(root,'dist/runtime/src/dsh-project-import.js'))),pkg=JSON.parse(await readFile(join(root,'node_modules/@earendil-works/pi-coding-agent/package.json'))),{SessionManager}=await import(pathToFileURL(join(root,'node_modules/@earendil-works/pi-coding-agent',pkg.exports['.'].import)));
async function fixture(t,options={}){const base=await realpath(await mkdtemp(join(tmpdir(),'augmentor-tool-recovery-')));t.after(()=>rm(base,{recursive:true,force:true}));const cwd=join(base,'project');await mkdir(cwd);const f=authoredToolRecoveryProject(cwd,options),source=join(base,'source.json');const save=async()=>{const raw=JSON.stringify(f.value);await writeFile(source,raw,{mode:0o600});return {sourceSha256:createHash('sha256').update(raw).digest('hex'),selection:{provider:'fixture',model:'chosen'}};};return {...f,base,cwd,source,state:join(base,'state'),save};}
for(const cause of ['interrupted','forked'])for(const started of [false,true])test('source '+cause+' '+(started?'unknown outcome':'not-started')+' remains historical, visible and never a fabricated call',async t=>{
 const f=await fixture(t,{cause,started}),options=await f.save(),raw=await readFile(f.source),receipt=await importDshProject(f.source,f.state,options),row=receipt.sessions[0],meta=JSON.parse(await readFile(join(f.state,'sessions',row.sessionId+'.meta.json'))),manager=SessionManager.open(meta.file),context=manager.buildSessionContext().messages,events=(await readFile(join(f.state,'sessions',row.sessionId+'.events.jsonl'),'utf8')).trim().split('\n').map(JSON.parse),result=events.find(e=>e.seq===f.result.event.seq+1),r=result.data.sourceToolRecovery,counts={notStarted:started?0:1,unknownOutcome:started?1:0};
 assert.deepEqual(row.sourceToolRecoveries,counts);assert.deepEqual(manager.getEntries().find(e=>e.type==='custom'&&e.customType==='augmentor.dsh-import.v1').data.sourceToolRecoveries,counts);assert.equal(r.code,f.code);assert.equal(r.recordedCall,started);assert.equal(r.sourceCallSeq,f.sourceCall?.event.seq??null);assert.equal(events.filter(e=>e.type==='tool/call'&&e.data.toolCallId===f.id).length,started?1:0);assert(!context.some(m=>m.role==='assistant'||m.role==='toolResult'));assert(JSON.stringify(context).includes(f.code));assert(!existsSync(join(f.cwd,'must-not-execute.txt')));assert.equal(meta.policy,'read-only');assert.deepEqual(await readFile(join(f.state,receipt.rawArchive)),raw);assert.deepEqual(await readFile(f.source),raw);
 const ownership=toolOwnership(events),binding=ownership.get(result.seq);assert.equal(binding.proposalSeq,f.proposal.event.seq+1);assert.equal(binding.startSeq,f.sourceCall?f.sourceCall.event.seq+1:undefined);const chat=projectChat(events,{toolBindings:ownership});assert(chat.some(item=>item.kind==='warning'&&item.text.includes(started?'outcome':'not recorded as started')));assert.equal(chat.filter(item=>item.kind==='tool'&&item.toolCallId===f.id).length,started?1:0);
 const projected=projectDsh({sessions:[{sessionId:row.sessionId}],sessionId:row.sessionId,events,records:[]});const node=projected.trajectory.eventNodes.find(n=>n.seq===result.seq);assert.equal(node.call.name,'write');assert.equal(node.callTime,null);assert.equal(node.sourceRecovery.code,f.code);
 const cut=dshHistoryCut(f.session,f.value,options.sourceSha256,f.state,f.result.event.seq);assert(JSON.stringify(cut.manager.buildSessionContext().messages).includes(f.code));assert(!cut.manager.buildSessionContext().messages.some(m=>m.role==='assistant'||m.role==='toolResult'));
});
for(const [name,change,options={}] of [
 ['unknown without its recorded call',f=>{f.sourceCall.event.type='session/title';},{started:true}],
 ['unknown missing call citation',f=>{delete f.result.event.sourceEventSeqs;},{started:true}],
 ['unknown wrong call citation',f=>{f.result.event.sourceEventSeqs=[f.proposal.event.seq];},{started:true}],
 ['forged display marker',f=>{delete f.result.event.data.error;f.result.event.data.sourceToolRecovery={schema:'augmentor-dsh-tool-recovery/1',code:'TOOL_NOT_STARTED',recordedCall:false};}],
 ['untyped source',f=>{delete f.session.opening.header.version;}],
 ['success result',f=>{f.result.event.data.message.isError=false;}],
 ['wrong error name',f=>{f.result.event.data.error.name='OtherError';}],
 ['missing recovery code',f=>{delete f.result.event.data.error;}],
 ['source id mismatch',f=>{f.result.event.data.message.source.callId='foreign';}],
 ['wrong turn',f=>{f.result.event.data.turn=99;}],
 ['wrong step',f=>{f.result.event.data.step=99;}],
 ['altered wording',f=>{f.result.event.data.message.content[0].text+=' Authored addition';}],
 ['extra plaintext metadata',f=>{f.result.event.data.message.content[0].signature='authored-opaque-metadata';}],
 ['additional content',f=>{f.result.event.data.message.content.push({type:'text',text:'extra'});}],
 ['changed synthetic identity',f=>{f.result.event.data.message.id+='-changed';}],
 ['invented start citation',f=>{f.result.event.sourceEventSeqs=[f.proposal.event.seq];}],
 ['duplicate result',f=>{const r=structuredClone(f.result);f.session.records.splice(f.result.event.seq+1,0,r);f.session.records.forEach((r,i)=>r.event.seq=i);f.session.opening.cursor++;}],
 ['proposal absent',f=>{f.proposal.event.data.message.content=[];}],
 ['closed step before recovery',f=>{const rows=f.session.records,at=f.result.event.seq;[rows[at],rows[at+1]]=[rows[at+1],rows[at]];rows.forEach((r,i)=>r.event.seq=i);f.result.event.data.message.id=f.cause+'-tool-result-'+f.id+'-'+f.result.event.seq;}],
 ['later call after recovery',f=>{f.session.records.splice(f.result.event.seq+1,0,{type:'event',event:{type:'tool/call',time:1700000002000,seq:0,data:{turn:2,step:1,callId:f.id,name:'write',arguments:'{}'}}});f.session.records.forEach((r,i)=>r.event.seq=i);f.session.opening.cursor++;}],
])test('source recovery refuses '+name+' atomically',async t=>{const f=await fixture(t,options);change(f);const importOptions=await f.save();await assert.rejects(()=>importDshProject(f.source,f.state,importOptions));assert(!existsSync(f.state));assert(!(await readdir(f.base)).some(n=>n.startsWith('.dsh-import-')));assert(!existsSync(join(f.cwd,'must-not-execute.txt')));});

for(const started of [false,true])test('source replacement keeps the verified recovery and counts its original once '+started,async t=>{
 const f=await fixture(t,{started}),rows=f.session.records,seq=rows.length;rows.push({type:'event',event:{seq,time:1700000010000,type:'compaction/prune',data:{shadowedRange:{start:f.result.event.seq,end:f.result.event.seq},shadowedSeqs:[f.result.event.seq],shadowedTokenCount:80}}});const data=structuredClone(f.result.event.data);data.message.content=[{type:'text',text:'Authored pruned error, full original remains preserved'}];rows.push({type:'event',event:{seq:seq+1,time:1700000010001,type:'tool/result',data,surfaceOp:{op:'replace',startSeq:f.result.event.seq,endSeq:f.result.event.seq},sourceEventSeqs:[f.result.event.seq]}});f.session.opening.cursor=rows.length-1;const receipt=await importDshProject(f.source,f.state,await f.save()),row=receipt.sessions[0],meta=JSON.parse(await readFile(join(f.state,'sessions',row.sessionId+'.meta.json'))),text=JSON.stringify(SessionManager.open(meta.file).buildSessionContext().messages);assert.deepEqual(row.sourceToolRecoveries,{notStarted:started?0:1,unknownOutcome:started?1:0});assert(text.includes(f.code));assert(text.includes('Authored pruned error'));assert(!existsSync(join(f.cwd,'must-not-execute.txt')));
});

for(const format of ['json','bundle'])test(format+' archived child recovery is a scoped historical result without a native job or invented start',{skip:format==='bundle'&&process.platform!=='linux'},async t=>{
 const {bundleFixture}=await import('./fixtures/dsh-bundle.mjs'),{authoredDshFamily}=await import('./fixtures/dsh-family-project.mjs'),{DshArchivedFamily}=await import(pathToFileURL(join(root,'dist/runtime/src/dsh-archived-family.js')));
 const build=async cwd=>{const family=await authoredDshFamily(cwd),recovered=authoredToolRecoveryProject(cwd);family.value.relatedSessions=family.value.relatedSessions.slice(0,1);const child=family.value.relatedSessions[0];child.records=recovered.session.records;child.opening.cursor=child.records.length-1;return family;};
 // Bundle publication is Linux-only. Exercise the same archived recovery
 // assertions on every platform with a portable, attachment-free project.
 const portable=async()=>{
  const {cwd,base,state,source}=await fixture(t);
  const {value}=await build(cwd);
  value.attachments=[];value.files=[];
  const raw=JSON.stringify(value);
  await writeFile(source,raw,{mode:0o600});
  return {cwd,base,state,source,options:{sourceSha256:createHash('sha256').update(raw).digest('hex'),selection:{provider:'fixture',model:'chosen'}}};
 };
 const f=format==='bundle'?await bundleFixture(t,build):await portable();
 const receipt=await importDshProject(f.source,f.state,f.options),id=receipt.sessions[0].sessionId,meta=JSON.parse(await readFile(join(f.state,'sessions',id+'.meta.json'))),manager=SessionManager.open(meta.file),binding=manager.getEntries().find(e=>e.type==='custom'&&e.customType==='augmentor.dsh-import.v1').data,events=(await readFile(join(f.state,'sessions',id+'.events.jsonl'),'utf8')).trim().split('\n').map(JSON.parse),family=new DshArchivedFamily(f.state,id,binding,events),page=family.history(family.scope(family.items()[0].sessionId),{maxMessages:100}),childEvents=page.events.map(r=>r.event),recovery=childEvents.find(e=>e.data.sourceToolRecovery);assert(recovery);assert.equal(recovery.data.name,'write');assert.equal(childEvents.filter(e=>e.type==='tool/call'&&e.data.toolCallId==='authored-unfinished-write').length,0);assert(projectChat(childEvents,{toolBindings:toolOwnership(childEvents)}).some(item=>item.kind==='warning'&&item.text.includes('not recorded as started')));assert(!existsSync(join(f.cwd,'must-not-execute.txt')));
});
