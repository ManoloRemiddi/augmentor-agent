// Copyright © 2026 Manolo Remiddi · SPDX-License-Identifier: LicenseRef-Augmentor-MIT-Resale-1.0
import test from 'node:test';
import assert from 'node:assert/strict';
import {randomUUID} from 'node:crypto';
import {tmpdir} from 'node:os';
import {join,resolve} from 'node:path';
import {pathToFileURL} from 'node:url';
import {readdirSync,rmSync} from 'node:fs';

const root=resolve(process.env.AUGMENTOR_PI_TEST_ROOT??'.');
const load=name=>import(pathToFileURL(join(root,'dist/runtime/src',name+'.js')).href);
const {ModelSettings}=await load('model-settings');
const {privateDir,atomicJson,readJson}=await load('storage');

test('first model save validates in a private directory and removes validation state',async t=>{
  const dir=privateDir(join(tmpdir(),'augmentor-save-'+randomUUID()));
  t.after(()=>rmSync(dir,{recursive:true,force:true}));
  const file=join(dir,'models.json');
  const profile={providers:{fixture:{api:'openai-completions',baseUrl:'http://127.0.0.1:1/v1',apiKey:'synthetic',
    models:[{id:'one',name:'One',contextWindow:8192,maxTokens:256}]}}};
  const settings=new ModelSettings(file,()=>({getRegisteredProviderIds:()=>[]}),()=>{},async(config,validated)=>{
    assert.ok(validated.getModel('fixture','one'));
    atomicJson(file,config);
  });
  await settings.configure(profile);
  assert.deepEqual(readJson(file,null),profile);
  assert.deepEqual(readdirSync(dir),['models.json']);
  await assert.rejects(settings.configure({providers:{fixture:{api:'invalid',models:42}}}));
  assert.deepEqual(readJson(file,null),profile);
  assert.deepEqual(readdirSync(dir),['models.json']);
});
