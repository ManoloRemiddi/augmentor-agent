// Augmentor — dsh-augmentor plugin, pipe, and Chromium extension
// Copyright © 2026 Manolo Remiddi
// SPDX-License-Identifier: LicenseRef-Augmentor-MIT-Resale-1.0
// License: MIT with Augmentor Resale Restriction — see LICENSE at the repository root.

import test from 'node:test'
import assert from 'node:assert/strict'
import {generateKeyPairSync,sign,createHash} from 'node:crypto'
import {mkdtemp,readFile,readdir,rm,writeFile} from 'node:fs/promises'
import {tmpdir} from 'node:os'
import {join} from 'node:path'
import {JSDOM} from 'jsdom'
import {authenticate,filenames,updates,stage,compare} from '../shared/updates.mjs'
import {releaseSettings} from '../extension/release-settings.mjs'

const {privateKey,publicKey}=generateKeyPairSync('ed25519')
const trusted=new Map([['test',publicKey.export({format:'der',type:'spki'}).toString('base64')]])
const now=Date.now(),day=86400000
function record(version='0.2.17'){
  const assets={}
  for(const [target,names] of Object.entries(filenames(version))){
    assets[target]=names.map(name=>({name,size:3,sha256:createHash('sha256').update('abc').digest('hex'),
      tag:'v'+version+(target==='darwin-arm64'?'-macos':'')+'-preview.1'}))
  }
  return {version,product:'augmentor-agent/preview/1',assets,issued:now,expires:now+30*day}
}
function seal(data){
  const body=JSON.stringify(data)
  return JSON.stringify({kid:'test',body,signature:sign(null,Buffer.from(body),privateKey).toString('base64')})
}
async function temporary(t){
  const home=await mkdtemp(join(tmpdir(),'augmentor-update-test-'))
  t.after(()=>rm(home,{recursive:true,force:true}))
  return home
}
test('channel rejects forged, expired, redirected and malformed proposals',()=>{
  const data=record(),valid=seal(data)
  assert.deepEqual(authenticate(valid,now,trusted),data)
  assert.throws(()=>authenticate(valid,now))
  for(const value of [valid.replace('0.2.17','0.2.18'),'<html>login</html>',seal({...data,expires:now}),seal({...data,issued:now+day})])
    assert.throws(()=>authenticate(value,now,trusted))
  for(const change of [{name:'../run.exe'},{tag:'v0.2.17-preview.1/other'},{size:-1},{sha256:'bad'}]){
    const bad=record()
    Object.assign(bad.assets['win32-x64'][0],change)
    assert.throws(()=>authenticate(seal(bad),now,trusted))
  }
  assert.ok(compare('0.2.17','0.2.9')>0)
})
test('no automatic network by default, opt in, seven-day interval, offline and rollback',async t=>{
  let calls=0
  const options={home:await temporary(t),target:'darwin-arm64',trusted,now,get:async()=>{calls++;return seal(record())}}
  const run=async(action,fields={})=>updates({action,...fields},'0.2.17',options)
  assert.equal((await run('schedule')).weekly,false)
  assert.equal(calls,0)
  await run('weekly',{enabled:true})
  assert.equal((await run('schedule')).available,false)
  await run('schedule')
  assert.equal(calls,1)
  options.now+=7*day
  await run('schedule')
  assert.equal(calls,2)
  await run('weekly',{enabled:false})
  options.now+=7*day
  await run('schedule')
  assert.equal(calls,2)
  options.get=async()=>seal({...record('0.2.16'),issued:now+day})
  await assert.rejects(run('check'),/verification/)
  options.get=async()=>{throw Error('offline')}
  await assert.rejects(run('check'),/offline/)
  assert.equal((await run('status')).version,'0.2.17')
})
test('approval binds target and issuance, never downloads an equal version or a changed proposal',async t=>{
  for(const target of Object.keys(filenames('0.2.17'))){
    const home=await temporary(t),data=record()
    let transfers=0
    const options={home,target,trusted,now,get:async()=>seal(data),download:async items=>{
      assert.deepEqual(items,data.assets[target]);transfers++;return 'fixture'
    }}
    const state=await updates({action:'check'},'0.2.16',options)
    const request={action:'download',version:state.version,issued:state.issued}
    await assert.rejects(updates(request,'0.2.17',options))
    assert.equal((await updates(request,'0.2.16',options)).folder,'fixture')
    data.issued++
    assert.match((await updates(request,'0.2.16',options)).message,/changed/)
    assert.equal(transfers,1)
  }
})
test('streamed bundle is all-or-nothing on hash, truncation and oversize errors',async t=>{
  const dir=await temporary(t),items=record().assets['linux-x64']
  for(const bad of ['a','xyz','abcd']){
    await assert.rejects(stage(items,dir,async item=>[Buffer.from(item===items[1]?bad:'abc')],'linux'))
    assert.deepEqual(await readdir(dir),[])
  }
  const folder=await stage(items,dir,async()=>[Buffer.from('abc')],'linux')
  for(const item of items)assert.equal(await readFile(join(dir,folder,item.name),'utf8'),'abc')
})
test('browser shows installed versions and passes only the confirmed update',async t=>{
  const dom=new JSDOM('<main/>')
  globalThis.document=dom.window.document
  globalThis.chrome={runtime:{getManifest:()=>({version:'0.2.16'})}}
  t.after(()=>{delete globalThis.chrome;delete globalThis.document;dom.window.close()})
  const calls=[]
  await releaseSettings(document.querySelector('main'),async params=>{
    calls.push(params)
    return {running:'0.2.16',weekly:false,message:'Version found',available:params.action==='check',version:'0.2.17',issued:42,size:100}
  })
  assert.match(document.body.textContent,/Browser 0.2.16.*Companion 0.2.16/)
  const [check,get]=document.querySelectorAll('button')
  assert.equal(get.hidden,true)
  await check.onclick()
  assert.equal(get.hidden,false)
  await get.onclick()
  assert.deepEqual(calls.at(-1),{action:'download',version:'0.2.17',issued:42})
})
test('native downloads keep the operating system origin marker',async t=>{
  const dir=await temporary(t)
  const target=process.platform+'-'+process.arch
  const items=record().assets[target]
  if(!items)return t.skip('No preview for this architecture')
  const folder=await stage(items,dir,async()=>[Buffer.from('abc')])
  const file=join(dir,folder,items[0].name)
  assert.equal(await readFile(file,'utf8'),'abc')
  if(process.platform==='win32')assert.match(await readFile(file+':Zone.Identifier','utf8'),/ZoneId=3/)
  if(process.platform==='darwin'){
    const {execFileSync}=await import('node:child_process')
    assert.match(execFileSync('/usr/bin/xattr',['-p','com.apple.quarantine',file],{encoding:'utf8'}),/Augmentor/)
  }
})

test('retired or corrupt cache cannot prevent a fresh check or reset the version floor',async t=>{
  const home=await temporary(t)
  const options={home,target:'win32-arm64',trusted,now,get:async()=>seal(record())}
  const run=()=>updates({action:'check'},'0.2.16',options)
  for(const stale of [seal(record()).replace('"test"','"retired"'),'{',seal({...record(),assets:{}})]){
    options.get=async()=>seal(record())
    assert.equal((await run()).version,'0.2.17')
    await writeFile(join(home,'.augmentor','updates','preview.json'),stale)
    options.get=async()=>seal({...record('0.2.16'),issued:now+1})
    await assert.rejects(run(),/verification/)
    options.get=async()=>seal(record())
    assert.equal((await run()).available,true)
  }
})
