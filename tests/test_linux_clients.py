# Copyright © 2026 Manolo Remiddi · SPDX-License-Identifier: LicenseRef-Augmentor-MIT-Resale-1.0
"""Exercise a cold two-release selection including browser code and Remote pins."""
import json
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'services'))
from lifecycle import linux_clients as clients


@unittest.skipUnless(sys.platform=='linux','Linux user units')
class ColdClients(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        home = Path(temp.name)
        env = patch.dict(os.environ,XDG_CONFIG_HOME=str(home/'cfg'))
        env.start()
        self.addCleanup(env.stop)
        self.data = home/'augmentor'
        self.external = home/'external'
        def write(path,body):
            path.parent.mkdir(parents=True,exist_ok=True)
            path.write_text(body)
            path.chmod(0o600)
        def release(version):
            root = self.data/'releases'/version
            config = dict(version=version,releaseId=version,root=str(root),sourceRef=version,
                          artifactSha256=version,dshService='test.service',dshHome=str(self.external))
            for item in ('apps/mobile/start.py','apps/mobile/server.mjs','apps/mobile/native_runner.py',
                         'apps/mobile/build/app.js','apps/mobile/build/third-party.txt',
                         'LICENSE','licenses/upstream/marked-12.0.2.txt','adapters/dsh-product/index.mjs',
                         'apps/browser/plugin/package.json','apps/browser/plugin/dist/index.js'):
                write(root/item,version)
            write(root/'apps/browser/extension/manifest.json',json.dumps(dict(key='fixed',version=version)))
            return config
        self.old = release('0.2.17')
        self.new = release('0.2.18')
        self.ext = self.data/'browser/0.2.11'
        for name,raw in clients.extension_files(Path(self.old['root'])).items():
            write(self.ext/name,raw.decode())
        self.base = self.data/'dsh-compat/older/browser'
        for name in ('ws','@deepseek-ai/dsh-tools','@deepseek-ai/schemastery'):
            (self.base/'node_modules'/name).mkdir(parents=True)
        for name in ('dist/index.js','package.json'):
            write(self.base/name,'0.2.17')
        self.patch = self.external/'profiles/web/cordis.patch.yml'
        write(self.patch,f"""- insert:
    - id: augmentor-product
      name: {self.old['root']}/adapters/dsh-product/index.mjs
    - id: augmentor-product-browser
      name: {self.base}/dist/index.js
- id: augmentor-product-browser
  disabled: false
# preserve user comments
""")
        self.before = self.patch.read_bytes()
        unit = home/'cfg/systemd/user/augmentor-mobile.service.d'
        self.pin = unit/'16-release-remote.conf'
        self.override = unit/'90-augmentor-selected.conf'
        write(self.pin, f'[Service]\nExecStart=\nExecStart=/usr/bin/python3 -B {self.data}/remote/0.2.17/selected.py "--origin" "https://example.test"\n')
        write(self.data/'desktop.json',json.dumps(self.old))
        self.reload = patch.object(clients.subprocess,'run').start()
        self.addCleanup(patch.stopall)

    def verify_original(self):
        self.assertEqual(self.patch.read_bytes(),self.before)
        self.assertFalse(self.override.exists())
        self.assertEqual(json.loads((self.data/'desktop.json').read_bytes()),self.old)
        self.assertEqual(json.loads((self.ext/'manifest.json').read_bytes())['version'],'0.2.17')
        self.assertFalse((self.data/'dsh-preservation.json').exists())

    def test_promote_reverse_reapply(self):
        for _ in range(2):
            clients.transition(self.data,self.old,self.new)
            self.assertIn('0.2.18/apps/mobile/start.py',self.override.read_text())
            self.assertIn('https://example.test',self.override.read_text())
            self.assertIn('0.2.17/selected.py',self.pin.read_text())
            self.assertIn('0.2.18/adapters/dsh-product',self.patch.read_text())
            self.assertIn('0.2.18/browser/dist/index.js',self.patch.read_text())
            self.assertIn('# preserve user comments',self.patch.read_text())
            self.assertEqual(json.loads((self.ext/'manifest.json').read_bytes())['version'],'0.2.18')
            clients.transition(self.data,self.new,self.old,rollback=True)
            self.verify_original()

    def test_interruption_is_recoverable(self):
        original = clients.write
        def fail(path,raw):
            if path==self.patch:
                raise OSError('injected')
            original(path,raw)
        with patch.object(clients,'write',side_effect=fail):
            with self.assertRaises(OSError):
                clients.transition(self.data,self.old,self.new)
        self.verify_original()
        with patch.object(clients,'settle',side_effect=OSError('simulated power loss')):
            with self.assertRaises(OSError):
                clients.transition(self.data,self.old,self.new)
        self.assertTrue((self.data/'dsh-preservation.json').exists())
        clients.recover(self.data)
        self.verify_original()

    def test_custom_browser_and_service_are_not_overwritten(self):
        self.pin.write_text('other command')
        with self.assertRaisesRegex(ValueError,'Custom Remote'):
            clients.transition(self.data,self.old,self.new)
        self.verify_original()
        (self.ext/'edit.js').write_text('custom')
        (self.ext/'edit.js').chmod(0o600)
        with self.assertRaisesRegex(ValueError,'Custom files'):
            clients.transition(self.data,self.old,self.new)
        self.verify_original()
