# Copyright © 2026 Manolo Remiddi · SPDX-License-Identifier: LicenseRef-Augmentor-MIT-Resale-1.0
"""Upgrade Desktop without contacting a model or changing an existing account."""
import json
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from augmentor_linux.preferences import Preferences
from augmentor_linux import platform_runtime
from platform_adapters.paths import private_directory
from platform_adapters.private_files import atomic_json


class LegacyChoice(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        root = Path(temp.name).resolve()
        folder = root/'augmentor'
        private_directory(folder)
        self.config = folder/'harnesses.json'
        self.appearance = root/'pi/appearance.json'
        self.profile = dict(home=str(root/'old'), endpoint='http://127.0.0.1:3080', version='0.2.13')
        env = patch.dict(os.environ, XDG_CONFIG_HOME=str(root), AUGMENTOR_PI_CONFIG=str(root/'pi'),
                         AUGMENTOR_AGENT_ENTRIES=str(root/'entries.json'))
        env.start()
        self.addCleanup(env.stop)
        for key in ('AUGMENTOR_AH_CONNECTION','AUGMENTOR_SHARED_CONFIG'):
            os.environ.pop(key,None)

    def test_existing_unmarked_configuration_is_read_only(self):
        self.assertEqual(Preferences().values['harness'],'ah')
        atomic_json(self.config,dict(dsh=self.profile))
        original = self.config.read_bytes()
        with patch('socket.socket.connect',side_effect=AssertionError('unexpected probe')):
            self.assertEqual(Preferences().values['harness'],'dsh')
        self.assertFalse(self.appearance.exists())
        self.assertEqual(self.config.read_bytes(),original)
        self.assertEqual(Preferences(False).values['harness'],'ah')
        os.environ['AUGMENTOR_AH_CONNECTION']='explicit'
        self.assertEqual(Preferences().values['harness'],'ah')

    def test_explicit_and_secondary_preferences_take_priority(self):
        atomic_json(self.config,dict(dsh=self.profile))
        self.appearance.parent.mkdir()
        for harness in ('ah','pi','codex','dsh'):
            self.appearance.write_text(json.dumps(dict(harness=harness)))
            self.assertEqual(Preferences().values['harness'],harness)
        with patch('augmentor_linux.preferences.scoped_path',return_value=self.appearance.with_suffix('.secondary.json')),patch('augmentor_linux.preferences.current_name',return_value='secondary'):
            self.appearance.write_text('{"harness":"ah"}')
            self.assertEqual(Preferences().values['harness'],'ah')
            self.appearance.write_text('{"harness":"dsh"}')
            self.assertEqual(Preferences().values['harness'],'ah')

    def test_incomplete_unknown_or_new_settings_do_not_select_dsh(self):
        for changes in (dict(home=None),dict(endpoint=None),dict(home='relative'),dict(version='0.2.14'),
                        dict(version=None),dict(endpoint='http://example.org:8080')):
            atomic_json(self.config,dict(dsh={**self.profile,**changes}))
            self.assertEqual(Preferences().values['harness'],'ah',changes)
        atomic_json(self.config,dict(dsh=self.profile))
        os.environ['AUGMENTOR_SHARED_CONFIG']='relative'
        self.assertEqual(Preferences().values['harness'],'ah')

    @unittest.skipIf(os.name=='nt','POSIX permissions')
    def test_public_or_redirected_settings_are_ignored(self):
        atomic_json(self.config,dict(dsh=self.profile))
        self.config.chmod(0o644)
        self.assertEqual(Preferences().values['harness'],'ah')
        self.config.chmod(0o600)
        target=self.config.rename(self.config.with_name('target'))
        self.config.symlink_to(target)
        self.assertEqual(Preferences().values['harness'],'ah')
