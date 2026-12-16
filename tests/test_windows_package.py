# Copyright © 2026 Manolo Remiddi · SPDX-License-Identifier: LicenseRef-Augmentor-MIT-Resale-1.0
"""Build intake rejects incomplete, redirected and wrongly identified payloads."""
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('package_windows',ROOT/'scripts/package-windows.py')
package=importlib.util.module_from_spec(spec);spec.loader.exec_module(package)


class PackageTests(unittest.TestCase):
    def setUp(self):
        temporary=tempfile.TemporaryDirectory();self.addCleanup(temporary.cleanup)
        self.root=Path(temporary.name)/'payload';self.root.mkdir()
        self.release={'version':'1.2.3','sourceCommit':'a'*40,'target':'windows-arm64',
                      'customerDistribution':False,'qualificationStatus':'development-candidate'}
        self.write_release()
        for name in ('Augmentor.exe','AugmentorBrowserHost.exe','python/python.exe','node/node.exe',
                     'powershell/pwsh.exe','updater/WinSparkle.dll','apps/harness/index.html', 'apps/harness/app.js', 'apps/harness/browser-access.js',
                                                                    'dist/harness-web/assets.json', 'dist/harness-web/dsh-gui.js', 'dist/harness-web/dsh-gui.css',
                                                                    'scripts/ah-connection.py', 'apps/native/augmentor_linux/ah_connection.py',
                                                                    'scripts/setup-complete.py','dsh/payload.json','scripts/launch-windows.py',
                     'scripts/windows-local-health.py','scripts/windows-inspect-payload.py',
                     'scripts/windows-recover-source.py','services/lifecycle/source_restoration.py',
                     'services/lifecycle/payload_integrity.py','services/lifecycle/recovery_source.py',
                     'services/lifecycle/health_report.py',
                     'components/handy/runtime/bin/handy.exe','components/handy/runtime/BUILD.json',
                     'licenses/Windows-installation-terms.txt',
                     'services/lifecycle/update_journal.py','services/platform_adapters/private_files.py',
                     'services/platform_adapters/locks.py'):
            path=self.root/name;path.parent.mkdir(parents=True,exist_ok=True);path.write_text('fixture')
        from lifecycle.payload_integrity import seal_payload
        self.release=seal_payload(self.root)

    def write_release(self): (self.root/'release.json').write_text(json.dumps(self.release))

    def test_foreign_architecture_and_public_artifacts_never_enter_candidate_builder(self):
        self.assertEqual(package.candidate(self.root,'arm64'),self.release)
        with self.assertRaises(ValueError):package.candidate(self.root,'x64')
        self.release['customerDistribution']=True;self.write_release()
        with self.assertRaises(ValueError):package.candidate(self.root,'arm64')

    def test_public_preview_requires_opt_in_and_exact_limitations(self):
        from lifecycle.payload_integrity import seal_payload
        profile=json.loads((ROOT/'release/windows/public-preview-0.2.15.json').read_text())
        (self.root/'payload-integrity.json').unlink();self.release.pop('payloadSHA256')
        self.release.update(version=profile['previewVersion'],spokenReplies=False)
        self.release.update(profile);self.write_release();self.release=seal_payload(self.root)
        with self.assertRaises(ValueError):package.candidate(self.root,'arm64')
        self.assertEqual(package.candidate(self.root,'arm64',public_preview=True),self.release)
        self.release['automaticUpdates']=True;self.write_release()
        with self.assertRaisesRegex(ValueError,'limitations'):
            package.candidate(self.root,'arm64',public_preview=True)

    def test_public_harness_profile_is_versioned_and_explicit(self):
        from platform_adapters.windows_harness import supervised_release
        release=json.loads((ROOT/'release/product.json').read_text())
        release.update(json.loads((ROOT/'release/windows/public-preview-0.2.15.json').read_text()))
        self.assertTrue(supervised_release(release))
        previous=json.loads((ROOT/'release/windows/public-preview-0.2.14.json').read_text())
        self.assertFalse(supervised_release({**release,**previous}))
        self.assertFalse(supervised_release({**release,**previous,'version':previous['previewVersion']}))
        for key,value in dict(version='0.2.13',previewVersion=None,spokenReplies=True,
                              supportedHarness='dsh',qualificationStatus='development-candidate',
                              customerDistribution=False,windowsHarness=None,schema=None).items():
            with self.subTest(key=key):
                self.assertFalse(supervised_release({**release,key:value}))
        self.assertFalse(supervised_release(json.loads((ROOT/'release/windows/public-preview.json').read_text())))

    def test_missing_harness_surface_refuses_before_build(self):
        for name in ('apps/harness/index.html','dist/harness-web/dsh-gui.js','scripts/ah-connection.py'):
            with self.subTest(name=name):
                path=self.root/name
                path.unlink()
                with self.assertRaisesRegex(ValueError,'Incomplete'):
                    package.candidate(self.root,'arm64')
                path.write_text('fixture')

    def test_partial_payload_refuses_before_build(self):
        (self.root/'node/node.exe').unlink()
        with self.assertRaisesRegex(ValueError,'Incomplete'):package.candidate(self.root,'arm64')

    def test_dictation_is_a_required_part_of_complete_windows_payload(self):
        (self.root/'components/handy/runtime/bin/handy.exe').unlink()
        with self.assertRaisesRegex(ValueError,'Incomplete.*handy.exe'):package.candidate(self.root,'arm64')

    def test_changed_or_extra_build_files_cannot_silently_reseal(self):
        (self.root/'node/node.exe').write_text('changed')
        with self.assertRaisesRegex(ValueError,'changed'):package.candidate(self.root,'arm64')
        (self.root/'node/node.exe').write_text('fixture')
        (self.root/'unintended-secret.txt').write_text('fixture never distribute')
        with self.assertRaisesRegex(ValueError,'unexpected'):package.candidate(self.root,'arm64')

    def test_distribution_never_follows_source_link_to_outside_files(self):
        other=self.root.parent/'foreign';other.mkdir();(other/'secret').write_text('fixture')
        link=self.root/'redirected'
        try:link.symlink_to(other,target_is_directory=True)
        except OSError as error:
            if sys.platform != 'win32' or error.winerror != 1314:raise
            # Standard Windows accounts can create a junction without symlink privileges.
            subprocess.run(['cmd.exe','/d','/c','mklink','/J',str(link),str(other)],check=True,capture_output=True)
            self.addCleanup(link.rmdir)
        with self.assertRaisesRegex(ValueError,'reparse/link'):package.candidate(self.root,'arm64')
        self.assertEqual((other/'secret').read_text(),'fixture')


if __name__=='__main__':unittest.main()
