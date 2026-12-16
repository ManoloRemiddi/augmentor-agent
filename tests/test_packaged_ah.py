# Copyright © 2026 Manolo Remiddi · SPDX-License-Identifier: LicenseRef-Augmentor-MIT-Resale-1.0
import concurrent.futures
import json
import os
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch


@unittest.skipUnless(sys.platform in ('linux','darwin'), 'Unix installer')
class PackagedHarnessTests(unittest.TestCase):
    def setUp(self):
        from augmentor_linux import __version__, packaged_ah
        from augmentor_linux.ah_connection import selection
        self.select = selection
        temp = tempfile.TemporaryDirectory(dir='/tmp')
        self.addCleanup(temp.cleanup)
        home = self.home = Path(temp.name).resolve()
        root = self.root = home/'package'
        for file in ('node/bin/node','dist/runtime/src/main.js','scripts/run-component.py',
                     'apps/harness/index.html','dist/harness-web/dsh-gui.js',
                     'config/agent-persona.md','config/browser-recovery.md'):
            (root/file).parent.mkdir(parents=True,exist_ok=True)
            (root/file).write_text('fixture')
        self.manifest = root/'release.json'
        self.manifest.write_text(json.dumps(dict(unixHarness='embedded/1',version=__version__,
            target='macos-arm64' if sys.platform=='darwin' else 'debian13-amd64')))
        self.external = (home/'Library/LaunchAgents/com.augmentor.Harness.plist' if sys.platform=='darwin'
                         else home/'.local/share/augmentor-harness/startup/current.json')
        for change in (patch.object(packaged_ah,'ROOT',root),
                       patch.dict(os.environ,dict(HOME=str(home),XDG_RUNTIME_DIR=str(home/'run'),
                           AUGMENTOR_PI_STATE=str(home/'legacy')),clear=True)):
            change.start()
            self.addCleanup(change.stop)

    def test_one_private_choice_under_contention(self):
        with concurrent.futures.ThreadPoolExecutor(8) as pool:
            values = list(pool.map(lambda _: self.select(), range(16)))
        self.assertTrue(all(v==values[0] for v in values))
        value = values[0]
        self.assertEqual(value['start'],'packaged-unix')
        marker = Path(value['profile']['state'])/'owner.json'
        self.assertEqual(marker.stat().st_mode & 0o777,0o600)
        self.assertFalse((self.home/'legacy').exists())
        marker.chmod(0o644)
        with self.assertRaises(ValueError):self.select()

    def test_broken_external_registration_never_becomes_fresh(self):
        self.external.parent.mkdir(parents=True)
        self.external.symlink_to(self.home/'missing')
        with self.assertRaises((ValueError,OSError)):self.select()
        self.external.unlink()
        with self.assertRaisesRegex(ValueError,'ownership changed'):self.select()

    def test_incomplete_package_and_conflicting_selection_fail_closed(self):
        self.select()
        self.external.parent.mkdir(parents=True)
        self.external.write_text('{}')
        with self.assertRaisesRegex(ValueError,'ownership changed'):self.select()
        self.external.unlink()
        (self.root/'config/agent-persona.md').unlink()
        with self.assertRaisesRegex(ValueError,'Incomplete'):self.select()

    def test_unmarked_older_release_does_not_start(self):
        self.manifest.write_text('{}')
        with self.assertRaises(FileNotFoundError): self.select()
