# Copyright © 2026 Manolo Remiddi · SPDX-License-Identifier: LicenseRef-Augmentor-MIT-Resale-1.0
"""Run the shared first-run transaction against actual OS files and fixture DSH."""
import json
import os
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import Mock, patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/'services'))
from dsh import managed, setup
from platform_adapters.paths import private_directory


class AgentFixture:
    label = 'fixture-managed-dsh'
    def __init__(self): self.active = False; self.exists = False
    def loaded(self): return self.active
    def owned(self): return self.exists
    def start(self): self.active = self.exists = True
    def stop_failed_setup(self): self.active = False


class SetupFixture:
    def check(self, params): self.params = params; return {'installed': True, 'token': 'fixture'}
    def save(self, token, managed=None):
        setup.atomic(setup.configuration(), json.dumps({'dsh': {**self.params, 'managed': managed}}))


class ManagedDshTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory(); self.addCleanup(temporary.cleanup)
        self.base = private_directory(Path(temporary.name)/'owned')
        self.root = self.base/'app'; self.state = self.base/'managed'
        for path in managed.runtime_paths(self.root):
            path.parent.mkdir(parents=True, exist_ok=True); path.write_text('fixture')
        self.agent = AgentFixture(); self.complete = managed.load_complete(ROOT)
        self.voice = Mock(); self.probe = Mock()
        for item in (patch.dict(os.environ, {'AUGMENTOR_SHARED_CONFIG': str(private_directory(self.base/'config'))}),
                     patch.object(setup, 'Setup', SetupFixture)):
            item.start(); self.addCleanup(item.stop)
        item = patch.object(self.complete, 'configure_product')
        self.bootstrap = item.start(); self.addCleanup(item.stop)

    def provision(self):
        return managed.provision(self.root, self.state, {'action': 'install-runtime'},
            agent=self.agent, manager_type='fixture', complete=self.complete,
            voice_initializer=self.voice, probe=self.probe)

    def test_proxy_install_uses_private_directory_and_bound_environment(self):
        with patch.object(managed,'proxy_payload',return_value=True), patch.object(managed,'link_directory') as link:
            self.assertTrue(self.provision()['saved'])
            link.assert_not_called()
            modules=self.state/'home/profiles/web/node_modules'
            self.assertTrue(modules.is_dir())
            # macOS may alias /var to /private/var above the test root.
            self.assertEqual(modules.resolve(strict=True),self.state.resolve(strict=True)/'home/profiles/web/node_modules')
            self.assertEqual(self.bootstrap.call_args.args[4][managed.PROXY_ENV],str(self.state/'home'))
            for name in ('setup.json','runtime.json'):
                self.assertEqual(managed.private_json(self.state/name)['moduleLayout'],managed.PROXY_LAYOUT)
            self.assertTrue(self.provision()['saved'])
            self.bootstrap.assert_called_once()
        with patch.object(managed,'proxy_payload',return_value=False):
            with self.assertRaisesRegex(ValueError,'preserved'):
                self.provision()

    def test_old_profile_does_not_change_module_layout_on_retry(self):
        self.assertTrue(self.provision()['saved'])
        marker = self.state/'setup.json'
        old = marker.read_bytes()
        with patch.object(managed,'proxy_payload',return_value=True):
            with self.assertRaisesRegex(ValueError,'another module layout'):
                self.provision()
        self.assertEqual(old,marker.read_bytes())
        self.assertEqual((self.state/'home/profiles/web/node_modules').resolve(),(self.root/'dsh/node_modules').resolve())

    def test_launch_rejects_mismatched_payload_and_clears_inherited_opt_in(self):
        env={managed.PROXY_ENV:'foreign'}
        managed.module_environment(env,self.root,self.state/'home',None)
        self.assertNotIn(managed.PROXY_ENV,env)
        with patch.object(managed,'proxy_payload',return_value=False):
            with self.assertRaisesRegex(ValueError,'matching Windows DSH'):
                managed.module_environment(env,self.root,self.state/'home',managed.PROXY_LAYOUT)
        self.assertNotIn(managed.PROXY_ENV,env)

    def test_managed_loader_digest_is_verified(self):
        import hashlib
        relative='node_modules/@deepseek-ai/dsh-app-boot/lib/index.js'
        loader=self.root/'dsh'/relative
        loader.parent.mkdir(parents=True,exist_ok=True)
        loader.write_bytes(b'fixture')
        payload={'schema':'augmentor-dsh-payload/1','windowsProfileModules':managed.PROXY_LAYOUT,
                 'sourcePatches':[{'path':relative,'preparedSha256':hashlib.sha256(b'fixture').hexdigest()}]}
        (self.root/'dsh/payload.json').write_text(json.dumps(payload))
        with patch.object(sys,'platform','win32'):
            self.assertTrue(managed.proxy_payload(self.root))
            loader.write_bytes(b'changed')
            with self.assertRaisesRegex(ValueError,'incomplete'):managed.proxy_payload(self.root)

    def test_blocked_windows_junction_explains_retry_without_starting_service(self):
        blocked = OSError('private diagnostic')
        blocked.winerror = 448
        with patch.object(managed, 'link_directory', side_effect=blocked):
            for _ in range(2):
                with self.assertRaisesRegex(ValueError, 'node_modules.*WinError 448') as caught:
                    self.provision()
                self.assertNotIn('private diagnostic', str(caught.exception))
        self.bootstrap.assert_not_called()
        self.assertFalse(self.agent.loaded())
        with patch.object(managed, 'link_directory', side_effect=PermissionError()):
            with self.assertRaises(PermissionError):
                self.provision()

    def test_native_profile_links_engine_setup_and_lost_ack_retry(self):
        self.assertTrue(self.provision()['saved']); self.probe.assert_not_called()
        self.assertEqual((self.state/'home/profiles/web/node_modules').resolve(), (self.root/'dsh/node_modules').resolve())
        runtime = managed.private_json(self.state/'runtime.json')
        self.assertEqual(runtime['apiKey'], '')
        record = managed.private_json(self.state/'setup.json'); record['status'] = 'starting'
        managed.atomic_json(self.state/'setup.json', record)
        setup.configuration().unlink()
        self.assertTrue(self.provision()['saved'])
        self.bootstrap.assert_called_once(); self.voice.assert_called_once()
        self.assertEqual(setup.current()['managed']['type'], 'fixture')

    def test_failed_bootstrap_retries_owned_profile(self):
        self.bootstrap.side_effect = ValueError('fixture failure')
        with self.assertRaisesRegex(ValueError, 'fixture failure'): self.provision()
        self.assertFalse(setup.current()); self.assertFalse(self.agent.active)
        self.assertEqual(managed.private_json(self.state/'setup.json')['status'], 'failed')
        self.bootstrap.side_effect = None
        self.assertTrue(self.provision()['saved'])


if __name__ == '__main__': unittest.main()
