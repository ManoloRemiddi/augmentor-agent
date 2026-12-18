# Copyright © 2026 Manolo Remiddi · SPDX-License-Identifier: LicenseRef-Augmentor-MIT-Resale-1.0
import importlib.util
import io
import itertools
import json
import os
from pathlib import Path
import plistlib
import tempfile
import unittest
import urllib.error
from unittest.mock import patch
from unittest.mock import Mock
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('managed_mac_setup', ROOT/'scripts/setup-macos.py')
managed = importlib.util.module_from_spec(spec); spec.loader.exec_module(managed)
complete = managed.load_complete(ROOT)
import sys
sys.path.insert(0, str(ROOT/'services'))
import dsh.setup as dsh


class Agent:
    label = 'com.augmentor.Agent.DSH'
    def __init__(self): self.active = False; self.stopped = False; self.exists = False
    def loaded(self): return self.active
    def owned(self): return self.exists
    def start(self): self.active = True; self.exists = True
    def stop_failed_setup(self): self.active = False; self.stopped = True


class SetupFixture:
    def check(self, params): self.params = params; return {'installed': True, 'token': 'checked'}
    def save(self, token, managed=None):
        assert token == 'checked'
        dsh.atomic(dsh.configuration(), json.dumps({'dsh': {**self.params, 'version': '0.2.12', 'managed': managed}}))


class ManagedMacSetupTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory(); self.addCleanup(self.temporary.cleanup)
        self.base = Path(self.temporary.name); self.root = self.base/'app'; self.state = self.base/'managed'
        for relative in ('dsh/node_modules/.bin/dsh', 'node/bin/node'):
            file = self.root/relative; file.parent.mkdir(parents=True, exist_ok=True); file.write_text('fixture')
        self.request = {'url': 'https://model.example/v1', 'model': 'example-model', 'apiKey': 'private-test-key', 'context': 32768}
        env = patch.dict(os.environ, {'AUGMENTOR_SHARED_CONFIG': str(self.base/'config')})
        env.start(); self.addCleanup(env.stop)
        loader = patch.object(managed, 'load_complete', return_value=complete)
        loader.start(); self.addCleanup(loader.stop)
        bootstrap = patch.object(complete, 'configure_product')
        self.bootstrap = bootstrap.start(); self.addCleanup(bootstrap.stop)
        setup = patch.object(dsh, 'Setup', SetupFixture)
        setup.start(); self.addCleanup(setup.stop)
        self.agent = Agent()
        voice = patch.object(managed, 'initialize_voice')
        self.voice = voice.start(); self.addCleanup(voice.stop)

    def provision(self, probe=lambda *_: None):
        return managed.provision(self.root, self.state, self.request, agent=self.agent, probe=probe)

    def test_launchd_applies_shared_privacy_policy_before_web_options(self):
        self.provision()
        overlay = self.root/'services/dsh/privacy.yml'
        overlay.parent.mkdir(parents=True, exist_ok=True)
        overlay.write_bytes((ROOT/'services/dsh/privacy.yml').read_bytes())
        with patch.object(managed, 'ROOT', self.root), patch.object(sys, 'path', sys.path.copy()), \
                patch.dict(sys.modules, {'lease': Mock()}), patch.object(os, 'execve') as execute:
            managed.run_service(self.state)
            _, argv, env = execute.call_args.args
            self.assertEqual(argv[2:6], ['web', '--patch', str(overlay), '--no-open'])
            self.assertEqual(env['DSH_TELEMETRY_DISABLED'], '1')
            self.assertEqual(env['DSH_TELEMETRY_MODE'], 'DISABLED')
            overlay.unlink()
            with self.assertRaisesRegex(ValueError, 'Missing DSH privacy policy'):
                managed.run_service(self.state)
            execute.assert_called_once()

    def test_launchd_selects_current_browser_after_privacy_policy(self):
        self.provision()
        overlay = self.root/'services/dsh/privacy.yml'
        overlay.parent.mkdir(parents=True, exist_ok=True)
        overlay.write_bytes((ROOT/'services/dsh/privacy.yml').read_bytes())
        with patch.object(managed, 'ROOT', self.root), patch.object(sys, 'path', sys.path.copy()), \
                patch.dict(sys.modules, {'lease': Mock()}), patch.object(os, 'execve') as execute, \
                patch('dsh.browser_release.browser_overlay', return_value=['--patch', 'browser.json']) as browser:
            managed.run_service(self.state)
            browser.assert_called_once_with(self.root, self.state)
            self.assertEqual(execute.call_args.args[1][2:8],
                ['web', '--patch', str(overlay), '--patch', 'browser.json', '--no-open'])

    def test_private_credentials_managed_owner_and_repeat_without_reconfiguration(self):
        self.assertTrue(self.provision()['saved'])
        self.bootstrap.assert_called_once()

        self.voice.assert_called_once()
        profile = json.loads((self.state/'home/profiles/web/package.json').read_text())
        self.assertEqual(profile['dsh']['profile']['bundles'], managed.BUNDLES)
        self.assertFalse(self.bootstrap.call_args.kwargs['save'])
        settings = json.loads((self.state/'home/settings.yaml').read_text())
        self.assertNotIn(self.request['apiKey'], json.dumps(settings))
        runtime = managed.private_json(self.state/'runtime.json')
        self.assertEqual(runtime['apiKey'], self.request['apiKey'])
        self.assertEqual((self.state/'runtime.json').stat().st_mode & 0o777, 0o600)
        descriptor = managed.service_plist(self.root, self.state)
        self.assertNotIn(self.request['apiKey'].encode(), descriptor)
        service = plistlib.loads(descriptor)
        self.assertTrue(service['KeepAlive'])
        self.assertEqual(service['ProcessType'], 'Interactive')
        self.assertTrue(managed.private_json(self.state/'startup-check.json')['integrationInstalled'])
        self.assertEqual(dsh.current()['managed']['type'], 'launchd')
        self.assertTrue(self.agent.active)
        self.assertTrue(self.provision()['saved'])
        self.bootstrap.assert_called_once()

    def test_progress_identifies_real_setup_boundaries_without_credentials(self):
        phases=[]
        managed.provision(self.root,self.state,self.request,agent=self.agent,probe=lambda *_:None,progress=phases.append)
        self.assertEqual(phases,['model','runtime','integration','service','ready'])
        self.assertNotIn(self.request['apiKey'],json.dumps(phases))

    def test_runtime_installs_without_provider_or_model_request(self):
        phases=[]; probe=Mock(side_effect=AssertionError('No model is configured'))
        result=managed.provision(self.root,self.state,{'action':'install-runtime'},agent=self.agent,probe=probe,progress=phases.append)
        self.assertTrue(result['saved']); self.assertTrue(self.agent.active)
        probe.assert_not_called()
        self.assertEqual(phases,['runtime','integration','service','ready'])
        self.assertEqual(json.loads((self.state/'home/settings.yaml').read_text()),{})
        self.assertEqual(managed.private_json(self.state/'runtime.json')['apiKey'],'')

    def test_runtime_retry_preserves_model_edits_and_finishes_lost_ack(self):
        self.provision()
        marker=managed.private_json(self.state/'setup.json');marker['status']='starting'
        managed.atomic_json(self.state/'setup.json',marker)
        settings=self.state/'home/settings.yaml';settings.write_text('{"owner-edited":true}')
        dsh.configuration().unlink()
        managed.provision(self.root,self.state,{'action':'install-runtime'},agent=self.agent,probe=Mock())
        self.assertEqual(settings.read_text(),'{"owner-edited":true}')
        self.assertEqual(managed.private_json(self.state/'runtime.json')['apiKey'],self.request['apiKey'])
        self.bootstrap.assert_called_once();self.assertFalse(self.agent.stopped)

    def test_model_failure_stops_progress_before_installation(self):
        phases=[]
        def reject(*_):raise ValueError('HTTP 401')
        with self.assertRaisesRegex(ValueError,'401'):
            managed.provision(self.root,self.state,self.request,agent=self.agent,probe=reject,progress=phases.append)
        self.assertEqual(phases,['model']); self.bootstrap.assert_not_called()

    def test_bad_key_can_be_corrected_without_an_unrecognized_partial_folder(self):
        def fail(*_): raise ValueError('HTTP 401')
        with self.assertRaisesRegex(ValueError, '401'): self.provision(probe=fail)
        self.assertFalse(dsh.current()); self.assertFalse(self.agent.active)
        self.assertEqual(managed.private_json(self.state/'setup.json')['status'], 'preparing')
        self.assertTrue(self.provision()['saved'])

    def test_existing_external_configuration_is_preserved(self):
        dsh.atomic(dsh.configuration(), json.dumps({'dsh': {'home': '/existing/private', 'endpoint': 'http://127.0.0.1:3080'}}))
        before = dsh.configuration().read_bytes()
        with self.assertRaisesRegex(ValueError, 'already exists'): self.provision()
        self.assertEqual(dsh.configuration().read_bytes(), before)
        self.bootstrap.assert_not_called(); self.assertFalse(self.agent.active)

    def test_bootstrap_failure_leaves_no_selected_connection_and_can_retry(self):
        self.bootstrap.side_effect = ValueError('bootstrap fixture failed')
        with self.assertRaisesRegex(ValueError, 'fixture failed'): self.provision()
        self.assertEqual(managed.private_json(self.state/'setup.json')['status'], 'failed')
        self.assertFalse(dsh.current()); self.assertTrue(self.agent.stopped)
        self.bootstrap.side_effect = None
        self.assertTrue(self.provision()['saved'])

    def test_readiness_timeout_preserves_retry_and_private_redacted_diagnostics(self):
        ticks = itertools.count(0, 20)
        with patch.object(SetupFixture, 'check', side_effect=ValueError('rejected private-test-key')), \
             patch.object(managed.time, 'monotonic', side_effect=lambda: next(ticks)), \
             patch.object(managed.time, 'sleep'):
            with self.assertRaisesRegex(ValueError, 'did not become ready'): self.provision()
        self.assertFalse(dsh.current()); self.assertTrue(self.agent.stopped)
        diagnostic = managed.private_json(self.state/'startup-check.json')
        self.assertFalse(diagnostic['integrationInstalled'])
        self.assertGreater(diagnostic['attempts'], 0)
        self.assertNotIn(self.request['apiKey'], json.dumps(diagnostic))
        self.assertTrue(self.provision()['saved'])

    def test_foreign_service_is_not_stopped_or_overwritten(self):
        self.agent.active = True
        with self.assertRaisesRegex(ValueError, 'different DSH login service'): self.provision()
        self.assertTrue(self.agent.active); self.assertFalse(self.agent.stopped)
        self.bootstrap.assert_not_called()

    def test_changed_configuration_during_bootstrap_is_not_overwritten(self):
        def configure(*args, **kwargs):
            dsh.atomic(dsh.configuration(), json.dumps({'dsh': {'home': '/new-choice', 'endpoint': 'http://127.0.0.1:3090'}}))
        self.bootstrap.side_effect = configure
        with self.assertRaisesRegex(ValueError, 'Another window'): self.provision()
        self.assertEqual(dsh.current()['home'], '/new-choice')
        self.assertFalse(self.agent.active); self.assertTrue(self.agent.stopped)

    def test_lost_final_acknowledgement_recovers_without_reconfiguring_or_stopping(self):
        self.provision()
        marker = managed.private_json(self.state/'setup.json'); marker['status'] = 'starting'
        managed.atomic_json(self.state/'setup.json', marker)
        dsh.configuration().unlink()
        self.assertTrue(self.provision()['saved'])
        self.bootstrap.assert_called_once(); self.assertFalse(self.agent.stopped)
        self.assertEqual(managed.private_json(self.state/'setup.json')['status'], 'ready')

    def test_linked_private_data_is_refused(self):
        outside = self.base/'outside'; outside.mkdir(mode=0o700)
        self.state.symlink_to(outside, target_is_directory=True)
        with self.assertRaisesRegex(ValueError, 'private data'): self.provision()
        self.assertFalse(list(outside.iterdir()))

    def test_service_file_cannot_silently_replace_an_existing_job(self):
        directory = self.base/'agents'; directory.mkdir()
        agent = managed.LaunchAgent(self.root, self.state, directory=directory)
        agent.path.write_bytes(b'unrelated existing job')
        with self.assertRaisesRegex(ValueError, 'preserved'): agent.owned()
        self.assertEqual(agent.path.read_bytes(), b'unrelated existing job')

    def test_recovery_keeps_launchd_as_owner_instead_of_spawning_without_credentials(self):
        import recovery
        saved = {'home': str(self.state/'home'), 'endpoint': 'http://127.0.0.1:31999',
                 'managed': {'type': 'launchd', 'label': managed.LABEL, 'state': str(self.state)}}
        client = SimpleNamespace(home=self.state/'home', base=saved['endpoint'])
        owner = SimpleNamespace(start_saved=Mock())
        with patch.object(dsh, 'current', return_value=saved), patch.object(recovery.sys, 'platform', 'darwin'), \
             patch.object(recovery, 'port_open', side_effect=[False, True]), \
             patch('importlib.util.spec_from_file_location'), patch('importlib.util.module_from_spec', return_value=owner), \
             patch.object(recovery.subprocess, 'run') as command:
            recovery._start_dsh(client, lambda _: None)
        owner.start_saved.assert_called_once_with(saved); command.assert_not_called()

    def test_saved_recovery_requires_matching_owned_profile(self):
        self.provision(); saved = dsh.current()
        with patch.object(managed, 'ROOT', self.root), patch.object(managed, 'LaunchAgent') as factory:
            factory.return_value.owned.return_value = True
            managed.start_saved(saved); factory.return_value.start.assert_called_once()
            changed = {**saved, 'home': '/some-other-profile'}
            with self.assertRaisesRegex(ValueError, 'does not match'): managed.start_saved(changed)
            factory.return_value.start.assert_called_once()

    def test_provider_errors_do_not_expose_secrets_and_empty_results_are_rejected(self):
        settings, secret = managed.model_configuration(self.root, self.request)
        with patch.object(managed.urllib.request, 'build_opener') as build:
            build.return_value.open.side_effect = urllib.error.HTTPError(self.request['url'], 401,
                'private-test-key', {}, io.BytesIO(b'private-test-key'))
            with self.assertRaisesRegex(ValueError, 'HTTP 401') as error: managed.probe_model(settings, secret)
            self.assertNotIn(secret, str(error.exception))
            build.return_value.open.side_effect = None
            build.return_value.open.return_value = io.BytesIO(b'{"choices":[]}')
            with self.assertRaisesRegex(ValueError, 'compatible chat response'): managed.probe_model(settings, secret)


if __name__ == '__main__': unittest.main()
