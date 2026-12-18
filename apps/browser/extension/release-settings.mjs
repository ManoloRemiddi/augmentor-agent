// Augmentor — dsh-augmentor plugin, pipe, and Chromium extension
// Copyright © 2026 Manolo Remiddi
// SPDX-License-Identifier: LicenseRef-Augmentor-MIT-Resale-1.0
// License: MIT with Augmentor Resale Restriction — see LICENSE at the repository root.

import {HOST} from './state.mjs'

// A dedicated port lets updates work even if model setup has not completed.
// Only the native companion contacts the release service.
export function updateRequest(params){
  return new Promise((resolve,reject)=>{
    const port=chrome.runtime.connectNative(HOST)
    const timeout=setTimeout(()=>finish(null,'Update request timed out.'),params.action==='download'?5500000:25000)
    let finished=false
    function finish(value,error){
      if(finished)return
      finished=true
      clearTimeout(timeout)
      port.disconnect()
      if(error)reject(Error(error))
      else resolve(value)
    }
    port.onDisconnect.addListener(()=>finish(null,chrome.runtime.lastError?.message||'Install the matching Augmentor companion.'))
    port.onMessage.addListener(message=>{
      if(message.error)return finish(null,message.error.message)
      if(message.id===1)port.postMessage({id:2,method:'augmentor/updates',params})
      if(message.id===2)finish(message.result)
    })
    port.postMessage({id:1,method:'augmentor/handshake',params:{protocol:'augmentor/1',version:chrome.runtime.getManifest().version}})
  })
}

export function releaseSettings(container,request=updateRequest){
  const element=(tag,text)=>{
    const item=document.createElement(tag)
    item.textContent=text
    container.append(item)
    return item
  }
  element('h2','Augmentor Browser '+chrome.runtime.getManifest().version)
  const status=element('p','Reading saved update status…')
  status.setAttribute('role','status')
  const check=element('button','Check for updates')
  const download=element('button','Download update')
  download.hidden=true
  const label=element('label',' Check weekly when using Augmentor')
  const weekly=document.createElement('input')
  weekly.type='checkbox'
  label.prepend(weekly)
  element('p','Checks contact augmentoragent.com, which can see your IP address. No conversations or device identifiers are sent. Downloads come from GitHub. Approve installation on your computer, then reload the matching extension.')
  let result
  async function run(params){
    for(const item of [check,download,weekly])item.disabled=true
    if(params.action==='download')status.textContent='Downloading and verifying. Keep this page open.'
    if(params.action==='check')status.textContent='Checking the preview channel…'
    try{
      result=await request(params)
      status.textContent='Companion '+result.running+' · '+result.message
      download.hidden=!result.available||!!result.folder
      if(result.available)download.textContent='Download '+result.version+' · '+Math.ceil(result.size/1e6)+' MB'
    }catch(error){
      status.textContent=error.message
      download.hidden=true
    }finally{
      weekly.checked=result?.weekly===true
      for(const item of [check,download,weekly])item.disabled=false
    }
  }
  check.onclick=()=>run({action:'check'})
  weekly.onchange=()=>run({action:'weekly',enabled:weekly.checked})
  download.onclick=()=>run({action:'download',version:result.version,issued:result.issued})
  return run({action:'schedule'})
}
