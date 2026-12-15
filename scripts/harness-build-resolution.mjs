// Copyright © 2026 Manolo Remiddi · SPDX-License-Identifier: LicenseRef-Augmentor-MIT-Resale-1.0
import {readFileSync} from 'node:fs';
import paths from 'node:path';

/** Compare filesystem paths using their native rules, including Windows separators/case. */
export function relativeBuildInput(directory, importer, pathApi=paths){
 if(!directory||!importer||!pathApi.isAbsolute(directory)||!pathApi.isAbsolute(importer))return;
 const relative=pathApi.relative(directory,importer);
 if(relative&&!pathApi.isAbsolute(relative)&&relative!=='..'&&!relative.startsWith('..'+pathApi.sep))return relative;
}

// Keep the installed module identity for nested imports, notices and output hashes.
export function spreadsheetOverlayResolver(entries,origins,pathApi=paths){
 const ids=new Map(),patched=new Map();
 for(const [name,file] of entries){
  for(const [overlay,original] of origins){
   const relative=relativeBuildInput(overlay,file,pathApi);
   if(relative===undefined)continue;
   const id=pathApi.resolve(original,relative);
   ids.set(name,id);
   patched.set(id,file);
   break;
  }
  if(!ids.has(name))throw Error('Unknown spreadsheet overlay entry.');
 }
 return {name:'original-spreadsheet-patches',setup(build){
  build.onResolve({filter:/^[^./]/},args=>ids.has(args.path)?{path:ids.get(args.path)}:undefined);
  build.onLoad({filter:/[.]m?js$/,namespace:'file'},args=>{
   const file=patched.get(args.path);
   if(file)return {contents:readFileSync(file),loader:'js',resolveDir:pathApi.dirname(args.path)};
  });
 }};
}
