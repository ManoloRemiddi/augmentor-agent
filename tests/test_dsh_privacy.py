# Copyright © 2026 Manolo Remiddi · SPDX-License-Identifier: LicenseRef-Augmentor-MIT-Resale-1.0
"""Exercise the actual CLI overlay rather than just checking policy text."""
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/'services'))
from dsh.privacy import web
from dsh.setup import modules_directory


class LaunchPolicy(unittest.TestCase):
    def test_missing_policy_does_not_launch(self):
        with tempfile.TemporaryDirectory() as folder:
            with self.assertRaisesRegex(ValueError, 'Missing DSH privacy'):
                web(folder, {})

    def test_effective_profile(self):
        cli = os.environ.get('AUGMENTOR_TEST_DSH') or shutil.which('dsh')
        if not cli:
            self.skipTest('Requires a qualified DSH CLI')
        modules, versions = modules_directory(Path(cli).resolve())
        with tempfile.TemporaryDirectory(prefix='private DSH ') as folder:
            home = Path(folder)
            profile = home/'profiles/web'
            profile.mkdir(parents=True)
            (profile/'node_modules').symlink_to(modules,target_is_directory=True)
            (profile/'package.json').write_text(json.dumps({'name':'test-profile','private':True,
                'type':'module','dsh':{'profile':{'bundles':['@deepseek-ai/dsh-base','@deepseek-ai/dsh-web-app']}}}))
            (profile/'cordis.yml').write_text('[]\n')
            ids = ['session-telemetry-otel','session-log-deepseek','plugin-package-inventory-deepseek']
            patch = profile/'cordis.patch.yml'
            original = json.dumps([{'id':i,'disabled':False} for i in ids])
            patch.write_text(original)
            env = dict(PATH=os.environ['PATH'],HOME=folder,DSH_HOME=folder,
                       DSH_TELEMETRY_DISABLED='0',DSH_TELEMETRY_MODE='ENABLED')
            command = web(ROOT,env)
            self.assertEqual(env.pop('DSH_TELEMETRY_DISABLED'),'1')
            self.assertEqual(env.pop('DSH_TELEMETRY_MODE'),'DISABLED')
            def dump(args):
                return subprocess.run([cli,*args,'--dump-config'],env=env,cwd=home,
                    capture_output=True,text=True,timeout=30,check=True).stdout
            before, after = dump(['web']), dump(command)
            if versions['@deepseek-ai/dsh-base']=='0.2.0-rc.2':
                ids += ['desktop-product-telemetry','product-analytics']
            for name in ids:
                pattern = r'(?m)^- id: '+name+r'\n((?: +[^\n]*\n)*)'
                self.assertNotIn('disabled: true',re.search(pattern,before)[1])
                rows = re.findall(pattern,after)
                self.assertEqual(len(rows),1,name)
                self.assertIn('disabled: true',rows[0],name)
                if name!='desktop-product-telemetry':
                    self.assertIn('mode: DISABLED' if name==ids[0] else 'enabled: false',rows[0],name)
            self.assertEqual(patch.read_text(),original)
