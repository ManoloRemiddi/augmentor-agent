# Copyright © 2026 Manolo Remiddi · SPDX-License-Identifier: LicenseRef-Augmentor-MIT-Resale-1.0
"""Only unmodified, product-owned defaults may follow a managed upgrade."""
import json
from pathlib import Path
import runpy
import shutil
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'services'))
from dsh.browser_release import preset_overlay
from dsh.setup import PRESETS, digest


class ReleaseDefaults(unittest.TestCase):
    def test_existing_owned_defaults_and_user_edits(self):
        with tempfile.TemporaryDirectory() as work:
            home = Path(work).resolve()
            receipt = {'presets':{}}
            for role in PRESETS.values():
                folder = home/'.agent-presets'/role
                folder.mkdir(parents=True)
                files = receipt['presets'][role] = {}
                for name in ('agent.cordis.yml','preset.yml'):
                    (folder/name).write_text('previous')
                    files[name] = digest(folder/name)
            def launch():
                rows = preset_overlay(home, home, receipt)
                return Path(rows[0]['config']['roots'][0]['path'])
            first = launch()
            for role in PRESETS.values():
                entries = json.loads((first/role/'agent.cordis.yml').read_bytes())
                self.assertIn((ROOT/'config/agent-persona.md').read_text(), entries[0]['config']['prefix'])
            original = home/'.agent-presets'/PRESETS['linux']/'agent.cordis.yml'
            self.assertEqual(original.read_text(),'previous')
            original.write_text('custom')
            second = launch()
            self.assertFalse((second/PRESETS['linux']).exists())
            self.assertTrue((second/PRESETS['browser']).exists())
            self.assertEqual(original.read_text(),'custom')
            self.assertEqual(preset_overlay(home,home,{}),[])

    def test_public_package_config(self):
        check = runpy.run_path(str(ROOT/'scripts/check-session-assets.py'))['check_public_assets']
        with tempfile.TemporaryDirectory() as work:
            path = Path(work)
            shutil.copytree(ROOT/'config',path/'config')
            for name in ('release/product.json','adapters/dsh-execution/discovery.mjs',
                         'dist/runtime/src/discovery.js','dist/contracts/src/tool-catalogue.js',
                         'apps/browser/plugin/package.json'):
                (path/name).parent.mkdir(parents=True,exist_ok=True)
                if name.startswith('dist/'):
                    (path/name).write_text('fixture')
                else:
                    shutil.copyfile(ROOT/name,path/name)
            check(path)
            extra = path/'config/profile.json'
            extra.write_text('{}')
            with self.assertRaises(ValueError): check(path)
            extra.unlink()
            (path/'config/agent-persona.md').write_text('private override')
            with self.assertRaises(ValueError): check(path)
