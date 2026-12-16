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
