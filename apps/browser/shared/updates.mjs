// Augmentor — dsh-augmentor plugin, pipe, and Chromium extension
// Copyright © 2026 Manolo Remiddi
// SPDX-License-Identifier: LicenseRef-Augmentor-MIT-Resale-1.0
// License: MIT with Augmentor Resale Restriction — see LICENSE at the repository root.

import {createHash,verify,createPublicKey} from 'node:crypto'
import {createWriteStream} from 'node:fs'
import {mkdir,mkdtemp,readFile,writeFile,rename,rm,statfs} from 'node:fs/promises'
import {pipeline} from 'node:stream/promises'
import {homedir} from 'node:os'
import {join,basename} from 'node:path'
import {execFile} from 'node:child_process'
import {promisify} from 'node:util'
import {pathToFileURL} from 'node:url'

const channel='https://augmentoragent.com/updates/preview.json'
const release='https://github.com/ManoloRemiddi/augmentor-agent/releases/download/'
const keys=new Map([
  ['preview-1','MCowBQYDK2VwAyEAyPM9Qa3oYoLfXVqiP0b3WTubzB9bCVOnkebScghpH8s='],
  ['preview-2','MCowBQYDK2VwAyEAfDUa8GImg5p4yOLdreB2hqQVdZeNbV18gYsqzZjJB7c=']
])
const day=86400000
function requireValue(ok){if(!ok)throw Error('Update verification failed. Nothing was installed.')}
function versionParts(v){
  requireValue(typeof v==='string' && /^(0|[1-9]\d{0,5})(\.(0|[1-9]\d{0,5})){2}$/.test(v))
  return v.split('.').map(Number)
}
export function compare(a,b){
  const x=versionParts(a),y=versionParts(b)
  return x[0]-y[0]||x[1]-y[1]||x[2]-y[2]
}
export function filenames(v){
  versionParts(v)
  return {
    'darwin-arm64':['augmentor-desktop-'+v+'-macos-arm64-preview.dmg'],
    'linux-x64':['augmentor-runtime_'+v+'_amd64.deb','augmentor-desktop_'+v+'_amd64.deb','augmentor-browser-'+v+'.zip'],
    'win32-x64':['Augmentor-'+v+'-windows-x64-preview.exe'],
    'win32-arm64':['Augmentor-'+v+'-windows-arm64-preview.exe']
  }
}
export function validate(data,now=Date.now()){
  requireValue(data?.product==='augmentor-agent/preview/1' && Number.isSafeInteger(data.issued) &&
    Number.isSafeInteger(data.expires) && data.issued<=now+300000 && data.expires>now &&
    data.expires>data.issued && data.expires-data.issued<=120*day)
  for(const [target,names] of Object.entries(filenames(data.version))){
    const items=data.assets?.[target]
    requireValue(Array.isArray(items)&&items.length===names.length)
    for(const [i,item] of items.entries()){
      requireValue(item?.name===names[i] && Number.isSafeInteger(item.size) && item.size>0 &&
        item.size<2**31 && typeof item.sha256==='string' && /^[a-f0-9]{64}$/.test(item.sha256))
      const tag='v'+data.version
      requireValue(typeof item.tag==='string' && item.tag.startsWith(tag) &&
        (target==='darwin-arm64'?/^-(macos-)?preview\.[1-9]\d{0,3}$/:/^-preview\.[1-9]\d{0,3}$/).test(item.tag.slice(tag.length)))
    }
  }
  return data
}
export function authenticate(envelope,now=Date.now(),trusted=keys){
  const {kid,body,signature}=JSON.parse(envelope)
  requireValue(trusted.has(kid)&&typeof body==='string'&&typeof signature==='string')
  const key=createPublicKey({key:Buffer.from(trusted.get(kid),'base64'),type:'spki',format:'der'})
  requireValue(key.asymmetricKeyType==='ed25519'&&verify(null,Buffer.from(body),key,Buffer.from(signature,'base64')))
  return validate(JSON.parse(body),now)
}

const headers={'User-Agent':'Augmentor-Updates','Accept-Encoding':'identity'}
async function fetchChannel(){
  const response=await fetch(channel,{redirect:'error',headers,signal:AbortSignal.timeout(15000)})
  if(response.status!==200)throw Error('Update service unavailable. Try again later.')
  const blocks=[]
  let size=0
  for await(const block of response.body){
    size+=block.length
    requireValue(size<=32768)
    blocks.push(block)
  }
  return Buffer.concat(blocks).toString('utf8')
}
async function fetchAsset(item){
  const signal=AbortSignal.timeout(30*60*1000)
  const options={headers,signal,redirect:'manual'}
  const redirect=await fetch(release+item.tag+'/'+item.name,options)
  await redirect.body?.cancel()
  requireValue([302,303,307].includes(redirect.status))
  const url=new URL(redirect.headers.get('location'))
  requireValue(url.origin==='https://release-assets.githubusercontent.com'&&!url.username&&!url.password)
  const response=await fetch(url,options)
  requireValue(response.status===200&&Number(response.headers.get('content-length'))===item.size)
  return response.body
}
async function markDownload(file,platform){
  if(platform==='darwin')await promisify(execFile)('/usr/bin/xattr',['-w','com.apple.quarantine','0081;'+Math.floor(Date.now()/1000).toString(16)+';Augmentor;',file])
  if(platform==='win32')await writeFile(file+':Zone.Identifier','[ZoneTransfer]\r\nZoneId=3\r\n')
}
export async function stage(items,parent,source=fetchAsset,platform=process.platform){
  await mkdir(parent,{recursive:true,mode:0o700})
  const disk=await statfs(parent)
  if(disk.bavail*disk.bsize<items.reduce((n,a)=>n+a.size,0)+256*1024*1024)throw Error('Not enough space to download this update.')
  const dir=await mkdtemp(join(parent,'Augmentor-update-'))
  try{
    for(const item of items){
      const file=join(dir,item.name),partial=file+'.part'
      const hash=createHash('sha256')
      let size=0
      const stream=await source(item)
      await pipeline(stream,async function*(chunks){
        for await(const chunk of chunks){
          size+=chunk.length
          requireValue(size<=item.size)
          hash.update(chunk)
          yield chunk
        }
      },createWriteStream(partial,{flags:'wx',mode:0o600,flush:true}))
      requireValue(size===item.size&&hash.digest('hex')===item.sha256)
      await markDownload(partial,platform)
      await rename(partial,file)
    }
    return basename(dir)
  }catch(error){
    await rm(dir,{recursive:true,force:true})
    throw error
  }
}

async function local(path,fallback){
  try{return await readFile(path,'utf8')}catch(e){if(e.code==='ENOENT')return fallback;throw e}
}
async function store(dir,name,value){
  await mkdir(dir,{recursive:true,mode:0o700})
  const tmp=join(dir,name+'.'+crypto.randomUUID())
  try{
    await writeFile(tmp,value,{flag:'wx',mode:0o600,flush:true})
    await rename(tmp,join(dir,name))
  }finally{await rm(tmp,{force:true})}
}
export async function updates(request,running,options={}){
  const {home=homedir(),target=process.platform+'-'+process.arch,now=Date.now(),trusted=keys,
    get=fetchChannel,download=stage}=options
  versionParts(running)
  const dir=join(home,'.augmentor','updates')
  const {action}=request
  requireValue(['status','weekly','check','schedule','download'].includes(action))
  if(action==='weekly'){
    requireValue(typeof request.enabled==='boolean')
    await store(dir,'weekly',request.enabled?'yes':'no')
  }
  const weekly=await local(join(dir,'weekly'),'no')==='yes'
  const last=Number(await local(join(dir,'attempt'),'0'))
  const cached=await local(join(dir,'preview.json'),'')
  const state={running,weekly,available:false,target}
  if(!Object.hasOwn(filenames(running),target))return {...state,message:'There is no installer for this platform.'}
  if(target==='linux-x64'&&!options.target){
    const os=await local('/etc/os-release','')
    if(!/^ID=Debian$/im.test(os)||!/^VERSION_ID="?13"?$/m.test(os))
      return {...state,message:'The Linux installer requires Debian 13 x64.'}
  }
  // An expired signed record still supplies a lower bound for the next release.
  let previous
  if(cached){
    try{
      const issued=JSON.parse(JSON.parse(cached).body).issued
      previous=authenticate(cached,issued,trusted)
    }catch{
      // A stale signing key or obsolete schema must not lock users out.
      // Keep the independent minimum even if this cache is unreadable.
      previous=undefined
    }
  }
  const refresh=action==='check'||action==='download'||(action==='schedule'&&weekly&&now-last>=7*day)
  const floorPath=join(dir,'floor.json')
  const floor=JSON.parse(await local(floorPath,'null'))
  const digest=envelope=>createHash('sha256').update(JSON.parse(envelope).body).digest('hex')
  function allowed(candidate,raw,minimum){
    return !minimum||(candidate.issued>=minimum.issued&&compare(candidate.version,minimum.version)>=0&&
      (candidate.issued!==minimum.issued||digest(raw)===minimum.digest))
  }
  if(previous&&!allowed(previous,cached,floor))previous=undefined
  let data=previous
  if(refresh){
    if(weekly)await store(dir,'attempt',String(now))
    const envelope=await get()
    data=authenticate(envelope,now,trusted)
    if(previous)requireValue(data.issued>=previous.issued&&compare(data.version,previous.version)>=0&&
      (data.issued!==previous.issued||JSON.parse(envelope).body===JSON.parse(cached).body))
    requireValue(allowed(data,envelope,JSON.parse(await local(floorPath,'null'))))
    const {issued,version}=data
    await store(dir,'floor.json',JSON.stringify({issued,version,digest:digest(envelope)}))
    await store(dir,'preview.json',envelope)
  }
  if(!data||data.expires<=now)return {...state,message:'Check for a newer preview.'}
  const available=compare(data.version,running)>0
  const items=data.assets[target]
  const result={...state,available,version:data.version,issued:data.issued,
    size:items.reduce((sum,item)=>sum+item.size,0),
    message:available?'Augmentor '+data.version+' is available.':
      data.version===running?'You have the latest available preview.':'This build is newer than the public preview ('+data.version+').'}
  if(action==='download'){
    requireValue(available)
    if(request.version!==data.version||request.issued!==data.issued||previous?.issued!==data.issued)
      return {...result,available:false,message:'The update changed. Check again before downloading.'}
    const folder=await download(items,join(home,'Downloads'))
    const guide=target==='linux-x64'?'Install both Debian packages together and reload Browser.':
      target==='darwin-arm64'?'Open the disk image and follow the Mac guide.':'Follow the Windows upgrade guide before opening Setup.'
    return {...result,folder,message:'Verified in Downloads/'+folder+'. Finish your work and quit Augmentor first. '+guide}
  }
  return result
}
export function safeMessage(e){
  if(['EACCES','EPERM'].includes(e.code))return 'Check permission to save files in Downloads and your user profile.'
  return /^(Update verification failed|Not enough space|Update service unavailable)/.test(e.message)
    ?e.message:'Could not verify the update. Check your connection and free space, then try again.'
}
if(process.argv[1]&&pathToFileURL(process.argv[1]).href===import.meta.url){
  try{
    const {RELEASE}=await import('../../../dist/contracts/src/release.js')
    process.stdout.write(JSON.stringify(await updates(JSON.parse(process.argv[2]),RELEASE.version)))
  }catch(e){process.stdout.write(JSON.stringify({error:safeMessage(e)}))}
}
