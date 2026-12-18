#!/usr/bin/env node
// Augmentor — dsh-augmentor plugin, pipe, and Chromium extension
// Copyright © 2026 Manolo Remiddi
// SPDX-License-Identifier: LicenseRef-Augmentor-MIT-Resale-1.0
// License: MIT with Augmentor Resale Restriction — see LICENSE at the repository root.
import {surfaceRequest} from './shared/surface.mjs'
import {PRODUCT_PROTOCOL,HARNESS_CAPABILITIES} from '../../dist/contracts/src/index.js'
import {RELEASE} from '../../dist/contracts/src/release.js'
import {promptLibrary} from './shared/prompts.mjs'
import {dshSetup,dshConfiguration} from './shared/dsh-setup.mjs'
import {supportReport} from './shared/support.mjs'
import {startOnboarding} from './shared/onboarding.mjs'
import {memoryRequest} from './shared/memory.mjs'
import {existsSync} from 'node:fs'
import {spawn} from 'node:child_process'
import {loadProfile} from '../../services/workspaces/profiles.mjs'
const workspaceProfile=loadProfile()
const defaultHarness=workspaceProfile?.harness??(
  ['linux','win32','darwin'].includes(process.platform)&&existsSync(new URL('../../dsh/payload.json',import.meta.url))?'dsh':'ah')
import {describeWorkspace} from '../../services/workspaces/capabilities.mjs'
import {guardWorkspaceMethod,voiceEnabled,SDK_PROTOCOL} from '../../services/workspaces/policy.mjs'
import {fileURLToPath} from 'node:url'
import {observeLinuxMaintenance} from './shared/linux-maintenance.mjs'
import {NativeBrowserMaintenance,connectBrowserOwner} from './shared/native-maintenance.mjs'
let child,childClosed=false,closing=false,compatible=false
const pending=new Set()
const childRequests=new Set(),childActions=new Set()
const reply=value=>{if(process.stdout.destroyed||process.stdout.writableEnded)return;const b=Buffer.from(JSON.stringify(value)),h=Buffer.alloc(4);h.writeUInt32LE(b.length);process.stdout.write(Buffer.concat([h,b]))}
const maintenance=new NativeBrowserMaintenance({send:reply,busy:()=>pending.size+childRequests.size+childActions.size,onCommit:()=>close(0)})
if(!process.env.AUGMENTOR_BROWSER_OWNER_ENDPOINT&&observeLinuxMaintenance(maintenance,RELEASE.version)===false)process.exit(0)
const owner=process.env.AUGMENTOR_BROWSER_OWNER_ENDPOINT?connectBrowserOwner({
  endpoint:process.env.AUGMENTOR_BROWSER_OWNER_ENDPOINT,nonce:process.env.AUGMENTOR_BROWSER_OWNER_NONCE,
  pid:Number(process.env.AUGMENTOR_BROWSER_OWNER_PID),root:process.env.AUGMENTOR_BROWSER_OWNER_ROOT,maintenance,
}):null
// Harness children do not receive the private bridge-registration capability.
for(const key of ['AUGMENTOR_BROWSER_OWNER_ENDPOINT','AUGMENTOR_BROWSER_OWNER_NONCE','AUGMENTOR_BROWSER_OWNER_PID','AUGMENTOR_BROWSER_OWNER_ROOT'])delete process.env[key]
function finish(){
  if(closing&&!pending.size&&(!child||childClosed)&&!process.stdout.writableEnded){owner?.close();process.stdout.end()}
}
function close(code=0){
  if(code)process.exitCode=code
  else process.exitCode??=0
  if(!closing){closing=true;maintenance.close();process.stdin.destroy();child?.stdin.end()}
  finish()
}
function shared(id,operation){
  const task=Promise.resolve().then(operation).then(result=>reply({id,result}),error=>reply({id,error:{message:error.message}}))
  pending.add(task)
  void task.finally(()=>{pending.delete(task);finish()}).catch(()=>close(1))
}
function readFrames(stream,receive){
  let buffer=Buffer.alloc(0),failed=false
  stream.on('data',chunk=>{
    if(failed)return
    buffer=Buffer.concat([buffer,chunk])
    try{
      while(buffer.length>=4){
        const n=buffer.readUInt32LE(0);if(n>1024*1024)throw Error('Invalid native frame.');if(buffer.length<n+4)return
        const value=JSON.parse(buffer.subarray(4,n+4));buffer=buffer.subarray(n+4)
        if(!value||typeof value!=='object'||Array.isArray(value))throw Error('Invalid native frame.')
        receive(value)
      }
    }catch{failed=true;buffer=Buffer.alloc(0);close(1)}
  })
}
function childSend(value){const body=Buffer.from(JSON.stringify(value)),head=Buffer.alloc(4);head.writeUInt32LE(body.length);child.stdin.write(Buffer.concat([head,body]))}
readFrames(process.stdin,first=>{
    if(closing)return
    if(maintenance.receive(first))return
    if(!RELEASE.spokenReplies && workspaceProfile?.sdkProtocol!==SDK_PROTOCOL && typeof first.method==='string' && first.method.startsWith('augmentor/voice/')){
      reply({id:first.id,error:{code:'UNAVAILABLE',message:'Spoken replies are paused. Use Handy dictation for text input.'}})
      return
    }
    if(first.method!==undefined&&maintenance.paused){reply({id:first.id,error:{message:'Augmentor maintenance is in progress. This request was not started.'}});return}
    if(child){
      if(first.id!==undefined){if(first.method!==undefined)childRequests.add(first.id);else childActions.delete(first.id)}
      childSend(first);return
    }
    if(first.method==='workspace.describe'){
      if(!workspaceProfile?.sdkProtocol||first.params?.protocol!==SDK_PROTOCOL){reply({id:first.id,error:{code:'INCOMPATIBLE_RUNTIME',message:'Register an SDK v1 workspace profile before connecting'}});return}
      reply({id:first.id,result:describeWorkspace(loadProfile())});return
    }
    if(first.method==='augmentor/handshake'){
      compatible=first.params?.protocol===PRODUCT_PROTOCOL&&first.params?.version===RELEASE.version
      reply(compatible?{id:first.id,result:{protocol:PRODUCT_PROTOCOL,version:RELEASE.version,defaultHarness}}:{id:first.id,error:{message:'Extension and companion versions differ. Update both Augmentor components, reload the extension, then reconnect.'}});return
    }
    if(!compatible){reply({id:first.id,error:{message:'Check Augmentor component compatibility before connecting.'}});return}
    try{guardWorkspaceMethod(workspaceProfile,first.method,first.params??{})}catch(error){reply({id:first.id,error:{code:'PERMISSION_DENIED',message:error.message}});return}
    if(first.method==='augmentor/updates'&&!workspaceProfile){
      shared(first.id,async()=>{
        const {updates,safeMessage}=await import('./shared/updates.mjs')
        try{return await updates(first.params??{},RELEASE.version)}
        catch(error){throw Error(safeMessage(error))}
      })
      return
    }
    // Shared prompts work even while harness discovery/connection is unavailable.
    if(first.method==='augmentor/surface'){shared(first.id,()=>surfaceRequest(first.params??{}));return}
    if(first.method==='augmentor/dsh'){shared(first.id,()=>dshSetup(first.params??{}));return}
    if(first.method==='augmentor/diagnostics'){shared(first.id,()=>supportReport());return}
    if(workspaceProfile&&first.method==='augmentor/onboarding'){reply({id:first.id,error:{message:'This workspace is already configured. Use standalone Augmentor for personal setup.'}});return}
    if(first.method==='augmentor/onboarding'){shared(first.id,()=>startOnboarding(first.params));return}
    if(first.method==='augmentor/memory'){
      if(workspaceProfile&&first.params?.action==='dual.recall'){reply({id:first.id,error:{message:'Connect the workspace harness before recalling memory.'}});return}
      shared(first.id,()=>memoryRequest(first.params??{}));return
    }
    if(first.method==='augmentor/prompts'){
      shared(first.id,()=>promptLibrary(first.params??{}));return
    }
    if(workspaceProfile&&first.method==='harness.select'&&first.params?.harness!==(workspaceProfile.harness??'dsh')){reply({id:first.id,error:{code:'PERMISSION_DENIED',message:'This workspace uses its registered harness.'}});return}
    if(first.method!=='harness.select'||!['pi','ah','dsh','codex'].includes(first.params?.harness)){reply({id:first.id,error:{message:'Choose Augmentor Harness, DSH, Pi or Codex. Other harnesses are no longer supported; saved data is retained.'}});return}
    const bridge={dsh:'./pipe.mjs',pi:'./pi-bridge.mjs',ah:'./pi-bridge.mjs',codex:'./codex-bridge.mjs'}[first.params.harness]
    child=spawn(process.execPath,[fileURLToPath(new URL(bridge,import.meta.url))],{stdio:['pipe','pipe','inherit'],windowsHide:true,env:{...process.env,AUGMENTOR_UNIFIED:'1',AUGMENTOR_BROWSER_HARNESS:first.params.harness}})
    readFrames(child.stdout,frame=>{
      if(frame.id!==undefined){
        if(frame.method!==undefined){
          if(maintenance.paused){childSend({id:frame.id,error:{message:'Augmentor maintenance is in progress. This request was not started.'}});return}
          childActions.add(frame.id)
        }else childRequests.delete(frame.id)
      }
      reply(frame)
    })
    child.on('error',()=>close(1))
    child.on('close',code=>{childClosed=true;close(Number.isInteger(code)&&code>=0?code:1)})
    child.stdin.on('error',()=>close(1))
    reply({id:first.id,result:{protocol:PRODUCT_PROTOCOL,harness:first.params.harness,capabilities:HARNESS_CAPABILITIES[first.params.harness]}})
})
process.stdin.on('end',()=>close(0));process.on('SIGTERM',()=>close(0));process.on('SIGINT',()=>close(130))
process.stdout.on('error',()=>close(1))
