// Copyright © 2026 Manolo Remiddi · SPDX-License-Identifier: LicenseRef-Augmentor-MIT-Resale-1.0
import test from 'node:test'
import assert from 'node:assert/strict'
import {createServer} from 'node:http'
import {randomBytes,randomUUID} from 'node:crypto'
import {once} from 'node:events'
import {mkdtempSync,writeFileSync,rmSync} from 'node:fs'
import {join} from 'node:path'
import {tmpdir} from 'node:os'
import {apply} from '../adapters/dsh-product/index.mjs'
import {boundedJson} from '../apps/browser/shared/dsh-boundary.mjs'
import {BrowserInteractions} from '../apps/browser/shared/interactions.mjs'

test('browser sees an actionable refusal without taking Desktop ownership',async t=>{
  const dir=mkdtempSync(join(tmpdir(),'augmentor-conflict-'))
  const token=randomBytes(32).toString('hex'),old=process.env.DSH_HOME
  const cleanup=[]
  process.env.DSH_HOME=dir
  writeFileSync(join(dir,'augmentor-product-token'),token,{mode:0o600})
  t.after(async()=>{
    for(const dispose of cleanup.reverse())await dispose()
    if(old===undefined)delete process.env.DSH_HOME
    else process.env.DSH_HOME=old
    rmSync(dir,{recursive:true,force:true})
  })
  let handler
  await apply({
    effect(fn){const dispose=fn();if(dispose)cleanup.push(dispose)},
    on(){},typertGateway:{invoke(){}},jobs:{start(){}},agents:{list:()=>[]},
    webServer:{register(route){handler=route.handler}},
    sessionQuery:{observeSession:async()=>({header:{agentPreset:'augmentor-linux-product'},[Symbol.dispose](){}})}
  })
  const server=createServer(handler)
  server.listen(0,'127.0.0.1')
  await once(server,'listening')
  cleanup.push(()=>new Promise(resolve=>server.close(resolve)))
  const post=payload=>boundedJson('http://127.0.0.1:'+server.address().port+'/api/augmentor-product',{
    method:'POST',headers:{'content-type':'application/json','x-augmentor-product-token':token},
    body:JSON.stringify(payload)})
  const owner=randomUUID()
  const desktop=operation=>post({action:'interaction',surface:'linux',operation,sessionId:'fixture',owner})
  await desktop('claim')
  let attempts=0
  const browser=new BrowserInteractions(payload=>{attempts++;return post(payload)},()=>{})
  cleanup.push(()=>browser.close())
  await assert.rejects(browser.claim('fixture'),/Another Augmentor window.*switch.*new chat/i)
  assert.equal(attempts,1)
  assert.equal(browser.session,null)
  assert.deepEqual((await desktop('poll')).pending,[])
  await assert.rejects(desktop('invalid'),/DSH returned HTTP 400/)
  await desktop('release')
  await browser.claim('fixture')
  assert.equal(browser.session,'fixture')
})
