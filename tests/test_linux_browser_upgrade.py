# Copyright © 2026 Manolo Remiddi · SPDX-License-Identifier: LicenseRef-Augmentor-MIT-Resale-1.0
"""Exercise the actual native host across package maintenance with framed Chromium I/O."""
import json
import os
from pathlib import Path
import select
import struct
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/'services'))
from lifecycle.linux_browser import drain_browser, runtime


@unittest.skipUnless(sys.platform == 'linux', 'Linux package maintenance')
class BrowserUpgrade(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        env = patch.dict(os.environ, {'HOME':temp.name, 'XDG_RUNTIME_DIR':temp.name,
                                      'XDG_CONFIG_HOME':temp.name, 'XDG_DATA_HOME':temp.name})
        env.start()
        self.addCleanup(env.stop)
        self.release = json.loads((ROOT/'release/product.json').read_text())

    def host(self):
        p = subprocess.Popen(['node', ROOT/'apps/browser/native-host.mjs'],
                             stdin=subprocess.PIPE, stdout=subprocess.PIPE)
        def stop():
            p.stdin.close()
            p.wait(timeout=5)
            p.stdout.close()
        self.addCleanup(stop)
        return p

    def send(self, p, obj):
        raw = json.dumps(obj).encode()
        p.stdin.write(struct.pack('<I', len(raw))+raw)
        p.stdin.flush()

    def read(self, p):
        self.assertTrue(select.select([p.stdout], [], [], 4)[0], 'No browser frame')
        return json.loads(p.stdout.read(struct.unpack('<I', p.stdout.read(4))[0]))

    def handshake(self, p):
        self.send(p, dict(id=1,method='augmentor/handshake',
                          params=dict(protocol='augmentor/1',version=self.release['version'])))
        self.assertEqual(self.read(p)['result']['version'],self.release['version'])

    def test_absent_login_directory(self):
        os.environ.pop('XDG_RUNTIME_DIR')
        # Map both absolute paths into the fixture without touching the real login.
        home = Path.home()
        with patch('lifecycle.linux_browser.Path', side_effect=lambda name: home/name.lstrip('/')):
            fallback = home/f'tmp/augmentor-browser-{os.getuid()}'
            fallback.parent.mkdir()
            self.assertEqual(runtime(),fallback)
            self.assertEqual(fallback.stat().st_mode & 0o777,0o700)
            fallback.chmod(0o755)
            with self.assertRaises(RuntimeError):
                runtime()
            fallback.rmdir()
            fallback.symlink_to(home)
            with self.assertRaises(RuntimeError):
                runtime()
            os.environ['XDG_RUNTIME_DIR'] = '/missing'
            with self.assertRaises(FileNotFoundError):
                runtime()

    def test_idle_reconnect_and_busy(self):
        import threading
        for busy in [True, False]:
            p = self.host()
            self.handshake(p)
            errors = []
            def prepare():
                try:
                    with drain_browser(ROOT, timeout=2):
                        pass
                except Exception as exc:
                    errors.append(exc)
            worker = threading.Thread(target=prepare)
            worker.start()
            for action, phase in [('prepare','prepared'),('commit','closing')]:
                request = self.read(p)
                self.assertEqual(request['method'], 'augmentor/maintenance')
                self.assertEqual(request['params']['method'], 'host.maintenance.'+action)
                if busy:
                    self.send(p, dict(id=request['id'],error=dict(message='draft')))
                    break
                self.send(p, dict(id=request['id'],result=dict(protocol='augmentor-component-maintenance/1',
                          phase=phase,active=0,expiresInSeconds=30)))
            worker.join(5)
            self.assertFalse(worker.is_alive())
            if busy:
                self.assertEqual(len(errors),1)
                self.assertIsNone(p.poll())
                p.stdin.close()
                p.wait(4)
            else:
                self.assertEqual(errors,[])
                self.assertEqual(p.wait(4),0)
                self.assertEqual(self.host().wait(4),0)
