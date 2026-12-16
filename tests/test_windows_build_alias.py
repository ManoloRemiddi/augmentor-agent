# Copyright © 2026 Manolo Remiddi · SPDX-License-Identifier: LicenseRef-Augmentor-MIT-Resale-1.0
import runpy
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
remove_build_alias = runpy.run_path(str(ROOT/'scripts/stage-windows-application.py'))['remove_build_alias']


class WindowsBuildAliasTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        self.workspace = self.root/'apps/harness'
        self.workspace.mkdir(parents=True)
        for name in ('package-lock.json','apps/harness/package.json'):
            shutil.copyfile(ROOT/name,self.root/name)
        self.alias = self.root/'node_modules/augmentor-harness-dsh-gui'
        self.alias.parent.mkdir()

    def link(self,target):
        if sys.platform == 'win32':
            subprocess.run(['cmd.exe','/d','/c','mklink','/J',str(self.alias),str(target)],check=True)
        else:
            self.alias.symlink_to(target,target_is_directory=True)

    def test_exact_workspace_removed_without_deleting_target(self):
        self.link(self.workspace)
        remove_build_alias(self.root)
        self.assertFalse(self.alias.exists())
        self.assertTrue((self.workspace/'package.json').is_file())
        remove_build_alias(self.root)

    def test_unknown_redirect_preserved(self):
        other = self.root/'other'
        other.mkdir()
        self.link(other)
        with self.assertRaises(ValueError):remove_build_alias(self.root)
        self.assertTrue(self.alias.samefile(other))

    def test_real_directory_preserved(self):
        self.alias.mkdir()
        with self.assertRaises(ValueError):remove_build_alias(self.root)
        self.assertTrue(self.alias.is_dir())
