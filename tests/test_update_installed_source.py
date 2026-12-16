# Copyright © 2026 Manolo Remiddi · SPDX-License-Identifier: LicenseRef-Augmentor-MIT-Resale-1.0
"""Private receipt readback; inert installer bytes are never executed."""
import hashlib
import json
import os
from pathlib import Path
import sys
import tempfile
import unittest

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'services'))
from lifecycle.installed_source import open_installed_source, PREFIX
from platform_adapters.paths import private_directory
from platform_adapters.private_files import descriptor


class InstalledSourceTests(unittest.TestCase):
    def setUp(self):
        temporary=tempfile.TemporaryDirectory();self.addCleanup(temporary.cleanup)
        self.root=private_directory(Path(temporary.name)/'recovery')
        self.installer=b'MZ inert source-retention fixture'
        self.digest=hashlib.sha256(self.installer).hexdigest()
        self.release={'version':'1.0.0','channel':'preview','sourceCommit':'a'*40,
            'target':'windows-x64','dataSchema':1,'readableDataSchemas':[1]}
        self.raw=json.dumps(self.release).encode('utf-8')
        self.release_digest=hashlib.sha256(self.raw).hexdigest().encode('ascii')
        self.selected=PREFIX+self.digest.encode('ascii')+b'\n'+self.release_digest+b'\n'
        self.write(self.digest+'.exe',self.installer)
        self.write(self.digest+'.release',self.release_digest)
        self.write('selected-installer',self.selected)

    def write(self,name,value):
        with os.fdopen(descriptor(self.root/name,writable=True,create=True),'wb') as stream:
            stream.write(value);stream.truncate()

    def open(self, raw=None, target='windows-x64'):
        return open_installed_source(self.root,self.raw if raw is None else raw,target=target)

    def upgrade(self):
        from lifecycle.update_journal import UpdateJournal
        from lifecycle.installed_source import complete_installed_update
        with self.open() as old:
            source = old.identity
        self.release.update(version='1.1.0', sourceCommit='c'*40)
        metadata = json.dumps(self.release).encode()
        installer = b'MZ inert new version'
        digest = hashlib.sha256(installer).hexdigest()
        receipt = hashlib.sha256(metadata).hexdigest().encode()
        self.write(digest+'.exe', installer)
        self.write(digest+'.release', receipt)
        self.write('selected-installer', PREFIX+digest.encode()+b'\n'+receipt+b'\n')
        directory = private_directory(self.root.parent/'updates')
        target = dict(self.release, sha256=digest)
        with UpdateJournal(directory, source, target) as journal:
            for phase in ('preparing','prepared','drained','installer-ready','apply-intent'):
                journal.advance(phase)
        def finish(health):
            return complete_installed_update(directory,self.root,source,target,
                original_metadata=self.raw,installed_metadata=metadata,verify_health=health)
        return finish, directory/'active.json'

    def test_cross_version_completion_keeps_original_installer(self):
        finish, active = self.upgrade()
        self.assertTrue(finish(lambda record: True).is_file())
        self.assertFalse(active.exists())
        self.assertEqual((self.root/(self.digest+'.exe')).read_bytes(), self.installer)

    def test_missing_rollback_blocks_completion_before_health(self):
        finish, active = self.upgrade()
        before = active.read_bytes()
        (self.root/(self.digest+'.exe')).unlink()
        with self.assertRaises((OSError,ValueError)):
            finish(lambda record: self.fail('unexpected health call'))
        self.assertEqual(active.read_bytes(), before)

    def test_changed_selection_during_health_keeps_recovery_record(self):
        finish, active = self.upgrade()
        before = active.read_bytes()
        def changed(record):
            self.write('selected-installer', self.selected)
            return True
        with self.assertRaises(ValueError):
            finish(changed)
        self.assertEqual(active.read_bytes(), before)

    def test_exact_selection_pins_original_source_without_execution(self):
        with self.open() as source:
            self.assertEqual(source.identity,{**self.release,'sha256':self.digest})
            self.assertEqual(source.release_digest,self.release_digest.decode('ascii'))
            self.assertEqual(source.installer.read_bytes(),self.installer)
            if sys.platform=='win32':
                with self.assertRaises(OSError):os.close(descriptor(source.installer,writable=True))
                with self.assertRaises(OSError):source.installer.unlink()
        self.assertIsNone(source.fd)

    def test_changed_installed_metadata_and_wrong_cpu_refuse(self):
        with self.assertRaisesRegex(ValueError,'identified application'):self.open(self.raw+b' ')
        with self.assertRaisesRegex(ValueError,'CPU'):self.open(target='windows-arm64')

    def test_missing_selection_never_guesses_from_cached_files(self):
        (self.root/'selected-installer').unlink()
        with self.assertRaises(FileNotFoundError):self.open()
        self.assertEqual((self.root/(self.digest+'.exe')).read_bytes(),self.installer)

    def test_invalid_or_oversized_selection_is_preserved(self):
        for raw in (b'',self.selected[:-1],self.selected+b'extra',self.selected.upper(),b'X'*65536):
            self.write('selected-installer',raw)
            with self.subTest(size=len(raw)),self.assertRaises(ValueError):self.open()
            self.assertEqual((self.root/'selected-installer').read_bytes(),raw)

    def test_damaged_source_or_receipt_does_not_select_alternative_or_delete_data(self):
        for name,original in ((self.digest+'.exe',self.installer),(self.digest+'.release',self.release_digest)):
            self.write(name,b'X'+original[1:])
            with self.subTest(name=name),self.assertRaises(ValueError):self.open()
            self.assertEqual((self.root/name).read_bytes(),b'X'+original[1:])
            self.write(name,original)

    def test_hardlinked_selection_receipt_and_installer_refuse(self):
        for name in ('selected-installer',self.digest+'.release',self.digest+'.exe'):
            alias=self.root/'alias';os.link(self.root/name,alias)
            try:
                with self.subTest(name=name),self.assertRaises((ValueError,PermissionError)):self.open()
            finally:alias.unlink()


if __name__=='__main__':unittest.main()
