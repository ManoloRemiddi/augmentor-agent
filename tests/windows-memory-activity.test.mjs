// Copyright © 2026 Manolo Remiddi · SPDX-License-Identifier: LicenseRef-Augmentor-MIT-Resale-1.0
import test from 'node:test';
import assert from 'node:assert/strict';
import {execFile} from 'node:child_process';
import {resolve} from 'node:path';
import {promisify} from 'node:util';
import {planFixture} from './fixtures/plans.mjs';

test('private Windows memory relay serves twenty distinct activity owners',
  {skip:process.platform!=='win32',timeout:145000},async t=>{
    const f=await planFixture(t);
    const {stdout,stderr}=await promisify(execFile)(process.execPath,
      [resolve('tests/fixtures/memory-activity-timing.mjs')],
      {cwd:resolve(process.env.AUGMENTOR_PI_TEST_ROOT??'.'),env:f.env,windowsHide:true,timeout:65000});
    const result=JSON.parse(stdout);
    t.diagnostic('Memory activity timings (ms): '+JSON.stringify(result));
    assert.deepEqual(result.failures,{});
    assert.equal(result.warnings,0);
    assert.equal(stderr,'');
    assert.equal(f.errors(),'');
  });

test('Windows relay grace is bounded and a queued Stop retains its previous deadline',
  {skip:process.platform!=='win32',timeout:10000},async t=>{
    const {DualMemoryClient}=await import('../dist/memory/src/dual.js');
    t.mock.timers.enable({apis:['setTimeout']});
    for(const mode of ['delayed','hung','stop']){
      const entered=Promise.withResolvers(),warnings=[],phases=[];
      const call=async(method,params,id,signal)=>{
        if(method==='memory.dual.bind')return {};
        phases.push(params.phase);
        if(params.phase==='stop')return {};
        return new Promise((resolve,reject)=>{
          entered.resolve();
          signal.addEventListener('abort',()=>reject(signal.reason),{once:true});
          if(mode==='delayed')setTimeout(()=>resolve({}),1100);
        });
      };
      const memory=new DualMemoryClient('pi:deadline','/synthetic',call,message=>warnings.push(message));
      const active=memory.activity('foreground');
      await entered.promise;
      const stopping=mode==='stop'?memory.activity('stop'):undefined;
      t.mock.timers.tick(mode==='stop'?1000:mode==='delayed'?1100:1499);
      if(mode==='hung'){
        await Promise.resolve();
        assert.equal(warnings.length,0);
        t.mock.timers.tick(1);
      }
      await active;
      await (stopping??memory.activity('stop'));
      assert.deepEqual(phases,['foreground','stop']);
      assert.equal(warnings.length,mode==='delayed'?0:1);
      if(mode!=='delayed')assert.match(warnings[0],/deadline/);
    }
  });
