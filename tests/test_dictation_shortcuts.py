# Copyright © 2026 Manolo Remiddi · SPDX-License-Identifier: LicenseRef-Augmentor-MIT-Resale-1.0
"""No real shortcuts, desktop agents or device access needed."""
import json
import os
from pathlib import Path
import plistlib
import tempfile
import unittest
from unittest.mock import patch

from augmentor_linux import dictation, dictation_shortcuts as shortcuts


class ShortcutTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        env = patch.dict(os.environ, XDG_CONFIG_HOME=tmp.name)
        env.start()
        self.addCleanup(env.stop)
        shortcuts._system_keys.cache_clear()
        self.addCleanup(shortcuts._system_keys.cache_clear)

    def test_conflict_requires_enabled_matching_key_and_modifier(self):
        keys = {'60': {'enabled': True, 'value': {'parameters': [32, 49, 262144]}}}
        with patch.object(shortcuts.sys, 'platform', 'darwin'), patch.object(shortcuts, '_system_keys', return_value=keys):
            self.assertIn('Input Sources', shortcuts.shortcut_warning('Control+Space'))
            self.assertFalse(shortcuts.shortcut_warning('ctrl+shift+space'))
            self.assertFalse(shortcuts.shortcut_warning('ctrl+f'))
            keys['60']['enabled'] = False
            self.assertFalse(shortcuts.shortcut_warning('ctrl+space'))
            keys['60']['enabled'] = True
            keys['60']['value']['parameters'][1] = 50
            self.assertFalse(shortcuts.shortcut_warning('ctrl+space'))

    def test_qt_control_is_command_and_meta_is_control_on_mac(self):
        window = self.root/'augmentor/shortcut.json'
        window.parent.mkdir()
        window.write_text(json.dumps({'sequence': 'Meta+Shift+Space'}))
        with patch.object(shortcuts.sys, 'platform', 'darwin'), patch.object(shortcuts, '_system_keys', return_value={}):
            self.assertIn('window', shortcuts.shortcut_warning('ctrl+shift+space'))
            self.assertFalse(shortcuts.shortcut_warning('cmd+shift+space'))
            self.assertFalse(shortcuts.shortcut_warning('ctrl+space'))

    def test_read_only_probe_and_unavailable_preferences(self):
        with patch.object(shortcuts.subprocess, 'check_output', return_value=plistlib.dumps({'AppleSymbolicHotKeys': {}})) as read:
            self.assertEqual(shortcuts._system_keys(1), {})
            self.assertEqual(shortcuts._system_keys(1), {})
            self.assertEqual(read.call_count, 1)
            self.assertEqual(read.call_args.args[0], ['/usr/bin/defaults','export','com.apple.symbolichotkeys','-'])
            read.return_value = b'invalid'
            self.assertEqual(shortcuts._system_keys(2), {})
            read.side_effect = OSError()
            self.assertEqual(shortcuts._system_keys(3), {})

    def test_other_platforms_do_not_query_apple(self):
        with patch.object(shortcuts, '_system_keys') as read:
            for platform in ['linux','win32']:
                with patch.object(shortcuts.sys, 'platform', platform):
                    self.assertFalse(shortcuts.shortcut_warning('ctrl+space'))
            read.assert_not_called()

    def test_ssh_may_not_start_owner_broker_on_mac(self):
        base = self.root/'.local/share/augmentor/dictation'
        with patch.dict(os.environ, SSH_CONNECTION='fixture'), patch.object(dictation.sys, 'platform','darwin'), \
             patch.object(Path,'home',return_value=self.root), patch.object(dictation,'location',return_value=(base,'socket',b'test')), \
             patch.object(dictation,'Client',side_effect=FileNotFoundError), patch.object(dictation.subprocess,'Popen') as launch:
            with self.assertRaisesRegex(RuntimeError,'Desktop on the Mac'):
                dictation.request()
            launch.assert_not_called()
