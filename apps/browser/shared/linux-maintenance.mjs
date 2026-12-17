// Copyright © 2026 Manolo Remiddi · SPDX-License-Identifier: LicenseRef-Augmentor-MIT-Resale-1.0
import {lstatSync, readFileSync, realpathSync} from 'node:fs'
import {join} from 'node:path'
import {fileURLToPath} from 'node:url'

const root=fileURLToPath(new URL('../../../',import.meta.url)).slice(0,-1)

// The marker grants no access to the browser. Only its own user may request
// a drain, and the worker and each open document must still attest to idle.
function request(version) {
  try {
    const uid=process.getuid(), login='/run/user/'+uid
    const dir=process.env.XDG_RUNTIME_DIR || (lstatSync(login,{throwIfNoEntry:false}) ? login : '/tmp/augmentor-browser-'+uid)
    const path=join(dir,'augmentor-browser-maintenance.json')
    const file=lstatSync(path,{throwIfNoEntry:false})
    if(!file?.isFile()||file.uid!==uid||file.mode&0o077||file.size>8192)return
    const parent=lstatSync(dir)
    if(!parent.isDirectory()||parent.uid!==uid||parent.mode&0o077||realpathSync(dir)!==dir)return
    const value=JSON.parse(readFileSync(path,'utf8'))
    const remaining=value.expires-Date.now()
    const targets=value.releases??[value]
    if(Array.isArray(targets)&&targets.some(t=>t.root===root&&t.version===version)&&
       Number.isSafeInteger(value.expires)&&
       remaining>0&&remaining<=300000&&/^[a-f0-9]{48}$/.test(value.token))return value.token
  } catch { /* Missing or incomplete markers never authorize a drain. */ }
}

export function observeLinuxMaintenance(maintenance,version) {
  if(process.platform!=='linux')return
  // A reconnect has accepted no work and must not reacquire the old release.
  if(request(version))return false
  let last,active=false
  const timer=setInterval(async()=>{
    if(active||maintenance.closing)return
    const token=request(version)
    if(!token||token===last)return
    active=true
    last=token
    const control=action=>maintenance.control('host.maintenance.'+action,{token})
    try {
      await control('prepare')
      if(request(version)!==token){await control('cancel');return}
      await control('commit')
      maintenance.finishCommit()
    } catch { /* A busy or lost worker keeps the package lease. Never replay. */ }
    finally {active=false}
  },250)
  timer.unref()
}
