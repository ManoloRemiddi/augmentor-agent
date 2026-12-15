# Copyright © 2026 Manolo Remiddi · SPDX-License-Identifier: LicenseRef-Augmentor-MIT-Resale-1.0
"""Attach only to a protected registration in the selected Windows profile."""
import os
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/'apps/native'))
sys.path.insert(0, str(ROOT/'services'))


@unittest.skipUnless(sys.platform == 'win32', 'requires Windows file ownership and ACL APIs')
class WindowsRegistrationTests(unittest.TestCase):
    def setUp(self):
        from augmentor_linux import __version__
        from platform_adapters.windows_identity import private_directory
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        base = Path(tmp.name).resolve()
        profile = {k:str(private_directory(base/k)) for k in ('state','config','workspace','sharedData','sharedState')}
        profile['socket'] = str(base/'state/runtime.sock')
        self.record = base/'state/connection.json'
        self.value = dict(schema='augmentor-ah-connection/1', version=__version__, root=str(ROOT), profile=profile)
        env = patch.dict(os.environ, {'AUGMENTOR_AH_CONNECTION':str(self.record)})
        env.start()
        self.addCleanup(env.stop)

    def test_registration_matches_installed_client_and_owner(self):
        from augmentor_linux.ah_connection import selection, ensure_running
        from platform_adapters.private_files import atomic_json
        atomic_json(self.record, self.value)
        current = selection()
        self.assertEqual(current['profile'], self.value['profile'])
        self.assertIsNone(current['start'])
        with self.assertRaises(ValueError):
            ensure_running(current)

    def test_missing_unprotected_or_changed_registration_fails_closed(self):
        from augmentor_linux.ah_connection import selection
        from platform_adapters.private_files import atomic_json
        profile = self.value['profile']
        with self.assertRaises(OSError):
            selection()
        for change in (dict(version='old'), dict(root=str(ROOT.parent)),
                       dict(profile=dict(profile, workspace=str(self.record.parents[1]))),
                       dict(profile=dict(profile, socket=str(self.record.with_name('other.sock'))))):
            atomic_json(self.record, {**self.value, **change})
            with self.assertRaises((ValueError, PermissionError)):
                selection()
        atomic_json(self.record, self.value)
        os.link(self.record, self.record.with_name('alias'))
        with self.assertRaises(PermissionError):
            selection()

    def test_absent_record_does_not_create_profiles(self):
        from augmentor_linux.ah_connection import selection
        path = self.record.parent/'missing/connection.json'
        os.environ['AUGMENTOR_AH_CONNECTION'] = str(path)
        with self.assertRaises((OSError, ValueError)):
            selection()
        self.assertFalse(path.parent.exists())
