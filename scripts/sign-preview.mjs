// Copyright © 2026 Manolo Remiddi · SPDX-License-Identifier: LicenseRef-Augmentor-MIT-Resale-1.0
// Operator tool. Read two public gh release view --json assets,tagName exports.
// Keep the private key outside both repositories. Never include it in CI.
import {readFileSync,statSync} from 'node:fs'
import {sign} from 'node:crypto'
import {filenames,authenticate} from '../apps/browser/shared/updates.mjs'
const [version,standard,mac,kid,key]=process.argv.slice(2)
if(!key||statSync(key).mode&0o077)throw Error('Use an owner-only signing key.')
const assets={}
for(const [target,files] of Object.entries(filenames(version))){
  const info=JSON.parse(readFileSync(target==='darwin-arm64'?mac:standard,'utf8'))
  assets[target]=files.map(name=>{
    const rows=info.assets.filter(asset=>asset.name===name)
    const row=rows[0]
    if(rows.length!==1||row.state!=='uploaded'||!row.digest.startsWith('sha256:')||
      row.url!=='https://github.com/ManoloRemiddi/augmentor-agent/releases/download/'+info.tagName+'/'+name)
      throw Error('Missing or unrecognized public asset '+name)
    return {name,size:row.size,sha256:row.digest.slice(7),tag:info.tagName}
  })
}
const issued=Date.now()
const body=JSON.stringify({product:'augmentor-agent/preview/1',version,issued,expires:issued+120*86400000,assets})
const signature=sign(null,Buffer.from(body),readFileSync(key)).toString('base64')
const envelope=JSON.stringify({kid,body,signature})
authenticate(envelope)
console.log(envelope)
