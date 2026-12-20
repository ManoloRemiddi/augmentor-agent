# Copyright © 2026 Manolo Remiddi · SPDX-License-Identifier: LicenseRef-Augmentor-MIT-Resale-1.0
import importlib.util
from contextlib import contextmanager
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch
from augmentor_linux import dictation

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'services'))
spec=importlib.util.spec_from_file_location('dictation_broker',ROOT/'services/dictation/server.py')
broker=importlib.util.module_from_spec(spec);spec.loader.exec_module(broker)


class DictationTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory(prefix='augmentor-dictation-test-');self.addCleanup(self.temp.cleanup)
        self.base=Path(self.temp.name)
        if os.name=='nt':
            from platform_adapters.windows_identity import private_directory
            self.base=private_directory(self.base/'private')
        self.backend=broker.Backend(self.base)

    @contextmanager
    def owned_brokers(self):
        # Shutdown acknowledges its reply before the broker's native process
        # has exited. Keep the actual Popen handles and wait before fixture
        # cleanup, including the Windows lock file held until process exit.
        original=subprocess.Popen;children=[]
        def launch(*args,**options):
            child=original(*args,**options);children.append(child);return child
        with patch.object(subprocess,'Popen',side_effect=launch):
            try:yield
            finally:
                for child in children:self.assertEqual(child.wait(timeout=10),0)

    def test_onboarding_uses_selected_model_and_persists_only_after_activation(self):
        backend=self.backend
        backend.preferences['theme']=dictation.theme({})
        model={'id':'saved','installed':True}
        status={'revision':1,'settings':{'model':'saved','shortcut':'custom'},'enabled':True,'phase':'ready'}
        with patch.object(backend,'child',object()),patch.object(backend,'start'),patch.object(backend,'activate') as activate,patch.object(backend,'call',side_effect=[[model],status.copy(),status.copy()]):
            result=backend.request('initialize',{'theme':dictation.theme({}),'onboard':True})
        self.assertEqual(result,{'setup':'ready','shortcut':'custom'})
        activate.assert_called_once()
        self.assertTrue(broker.Backend(self.base).preferences['enabled'])

    def test_disabled_choice_survives_startup_and_late_download(self):
        self.backend.request('enable',{'enabled':False})
        backend=broker.Backend(self.base)
        with patch.object(backend,'start') as start:
            for method,params in [('initialize',{'theme':dictation.theme({}),'onboard':True}),
                                  ('first_run',{'waiting':True,'id':'saved'})]:
                self.assertFalse(backend.request(method,params)['enabled'])
            start.assert_not_called()

    def test_empty_model_requires_matching_consent_and_no_duplicate_download(self):
        backend=self.backend
        backend.preferences['theme']=dictation.theme({})
        model={'id':'handy-computer/parakeet-unified-en-0.6b-gguf/parakeet-unified-en-0.6b-Q8_0.gguf',
               'installed':False,'downloading':False}
        calls=[]
        def native(method,params):
            calls.append(method)
            if method=='models':return [model]
            if method=='status':return {'revision':1,'settings':{'model':'','shortcut':'test'}}
            return {}
        with patch.object(backend,'child',object()),patch.object(backend,'stop'),patch.object(backend,'start'),patch.object(backend,'call',side_effect=native):
            self.assertEqual(backend.request('first_run',{})['setup'],'download')
            with self.assertRaisesRegex(RuntimeError,'changed'):
                backend.request('first_run',{'id':'other','terms_reviewed':True})
            self.assertNotIn('model.download',calls)
            self.assertEqual(backend.request('first_run',{'id':model['id'],'terms_reviewed':True})['setup'],'waiting')
            backend.request('first_run',{'id':model['id'],'waiting':True})
            self.assertEqual(calls.count('model.download'),1)
            model['installed']=True
            with patch.object(backend,'activate',side_effect=RuntimeError('Accessibility')):
                with self.assertRaisesRegex(RuntimeError,'Accessibility'):
                    backend.request('first_run',{'waiting':True,'id':model['id']})
            self.assertIn('model.select',calls)
            self.assertNotIn('enabled',backend.preferences)

    def test_enabled_or_owned_dictation_never_retires(self):
        self.backend.preferences['enabled']=True
        self.assertFalse(self.backend.idle_ready())
        self.backend.preferences['enabled']=False
        self.backend.owner={'token':'a'*32,'pid':os.getpid()}
        self.assertFalse(self.backend.idle_ready())
        self.backend.owner=None
        self.assertTrue(self.backend.idle_ready())

    def test_saved_enabled_startup_retries_without_status_or_settings_requests(self):
        self.backend.preferences['enabled']=True;self.backend.save()
        before=self.backend.statefile.read_bytes()
        with patch.object(broker.time,'monotonic',return_value=100),patch.object(self.backend,'start',side_effect=[TimeoutError('Cold startup'),None]) as start,patch.object(broker.sys,'stderr'):
            self.backend.restore_enabled()
            self.backend.restore_enabled()
            self.assertEqual(start.call_count,1)
            self.assertEqual(self.backend.statefile.read_bytes(),before)
            with patch.object(broker.time,'monotonic',return_value=110):self.backend.restore_enabled()
            self.assertEqual(start.call_count,2)

    def test_disabled_or_running_component_is_not_automatically_started(self):
        from unittest.mock import Mock
        with patch.object(self.backend,'start') as start:
            self.backend.restore_enabled();start.assert_not_called()
            self.backend.preferences['enabled']=True
            self.backend.child=Mock();self.backend.child.poll.return_value=None
            self.backend.restore_enabled();start.assert_not_called()

    def test_exited_component_releases_resources_before_replacement(self):
        from unittest.mock import Mock
        self.backend.preferences['enabled']=True
        self.backend.child=Mock();self.backend.child.poll.return_value=1
        order=[]
        with patch.object(self.backend,'stop',side_effect=lambda:order.append('stop')),patch.object(self.backend,'start',side_effect=lambda:order.append('start')):
            self.backend.restore_enabled()
        self.assertEqual(order,['stop','start']);self.assertTrue(self.backend.preferences['enabled'])

    @unittest.skipIf(os.name=='nt','Fixture executable uses a POSIX interpreter shebang')
    def test_broker_login_and_child_recovery_enable_without_client_probe(self):
        import time
        checkout=self.base/'checkout'
        for relative in ('services/dictation/server.py','services/dictation/portal.py','services/lifecycle/idle.py','services/lifecycle/lease.py','apps/native/augmentor_linux/dictation.py'):
            target=checkout/relative;target.parent.mkdir(parents=True,exist_ok=True)
            shutil.copy2(ROOT/relative,target)
        if (ROOT/'services/platform_adapters').is_dir():
            shutil.copytree(ROOT/'services/platform_adapters',checkout/'services/platform_adapters',ignore=shutil.ignore_patterns('__pycache__','*.pyc'))
        binary=checkout/'components/handy/runtime/bin/handy';binary.parent.mkdir(parents=True)
        receipt=self.base/'enabled.json'
        # A shebang splits an interpreter path containing spaces. This fixture
        # must launch through the workspace's actual qualification interpreter.
        import shlex
        program=binary.with_suffix('.py')
        program.write_text('''import json,os,sys
from pathlib import Path
enabled=False
for line in sys.stdin:
 request=json.loads(line)
 if request['method']=='enable':
  enabled=request['params']['enabled']
  Path('''+repr(str(receipt))+''').write_text(json.dumps({'pid':os.getpid(),'enabled':enabled}))
 result={'enabled':enabled,'phase':'ready','revision':0,'settings':{'shortcut':'ctrl+space'}} if request['method']=='status' else {}
 print(json.dumps({'id':request['id'],'result':result}),flush=True)
''')
        binary.write_text('#!/bin/sh\nexec '+shlex.quote(sys.executable)+' -B '+shlex.quote(str(program))+' "$@"\n');binary.chmod(0o700)
        state=self.base/'login';state.mkdir(mode=0o700)
        original=b'{"enabled": true}\n';(state/'preferences.json').write_bytes(original)
        env={**os.environ,'AUGMENTOR_DICTATION_STATE':str(state),'XDG_SESSION_TYPE':'x11','PYTHONPATH':str(checkout/'apps/native'),'PYTHONDONTWRITEBYTECODE':'1'}
        process=subprocess.Popen([sys.executable,'-B',str(checkout/'services/dictation/server.py')],env=env,stdout=subprocess.DEVNULL,stderr=subprocess.PIPE)
        try:
            def await_native(previous=None):
                deadline=time.monotonic()+15
                while time.monotonic()<deadline:
                    if process.poll() is not None:self.fail(process.stderr.read().decode())
                    try:
                        value=json.loads(receipt.read_text())
                        if value['enabled'] and value['pid']!=previous:return value['pid']
                    except (FileNotFoundError,ValueError):pass
                    time.sleep(.05)
                self.fail('Saved dictation was not enabled without a client probe')
            first=await_native()
            # This PID belongs only to the synthetic child just launched above.
            import signal
            os.kill(first,signal.SIGTERM)
            self.assertNotEqual(await_native(first),first)
            self.assertEqual((state/'preferences.json').read_bytes(),original)
        finally:
            with patch.dict(os.environ,env):
                try:dictation.request('shutdown',start=False,timeout=5)
                except RuntimeError:process.terminate()
            process.wait(timeout=10);process.stderr.close()

    def test_disabled_native_child_needs_idle_and_no_download_evidence(self):
        from unittest.mock import Mock
        self.backend.child=Mock();self.backend.child.poll.return_value=None
        idle={'enabled':False,'phase':'disabled'}
        for status,models,expected in ((idle,[{'downloading':False}],True),
                                      (idle,[{'downloading':True}],False),
                                      (idle,[{}],False),
                                      ({'enabled':False,'phase':'transcribing'},[],False)):
            with patch.object(self.backend,'call',side_effect=[status,models]):
                self.assertEqual(self.backend.idle_ready(),expected)
        with patch.object(self.backend,'call',side_effect=TimeoutError):
            self.assertFalse(self.backend.idle_ready())

    def test_theme_round_trip_while_disabled_never_starts_microphone(self):
        value=dictation.theme({'theme':'light','accent_hue':32,'opacity':70,'animation':False})
        with patch.object(self.backend,'start',side_effect=AssertionError('Started capture')):
            self.backend.request('theme',value)
            result=self.backend.request('status',{})
        self.assertFalse(result['enabled']);self.assertEqual(result['theme'],value)
        self.assertEqual(broker.Backend(self.base).preferences['theme'],value)
        for invalid in ({**value,'accent':'red'},{**value,'opacity':float('nan')},{**value,'extra':'ignored'}):
            with self.assertRaises(ValueError):self.backend.request('theme',invalid)
        self.assertEqual(json.loads((self.base/'preferences.json').read_text())['theme'],value)

    def test_first_component_response_has_a_distinct_bounded_startup_window(self):
        from unittest.mock import Mock
        with patch.object(broker.sys,'platform','fixture'),patch.object(self.backend,'binary',return_value=self.base/'handy'),patch.object(broker.subprocess,'Popen',return_value=Mock()),patch.object(broker.threading.Thread,'start'),patch.object(self.backend,'call',return_value={}) as call:
            self.backend.start()
            call.assert_called_once_with('status',{},timeout=60)

    def test_warm_status_keeps_its_short_response_deadline(self):
        from unittest.mock import Mock
        self.backend.child=Mock();waiter=Mock();waiter.get.return_value={'result':{'phase':'setup-needed'}}
        with patch.object(broker.queue,'Queue',return_value=waiter):
            self.assertEqual(self.backend.call('status',{}),{'phase':'setup-needed'})
        waiter.get.assert_called_once_with(timeout=15)

    def test_only_matching_conversation_owner_can_release_capture(self):
        first={'token':'a'*32,'pid':os.getpid()};second={'token':'b'*32,'pid':os.getpid()}
        self.backend.request('conversation.acquire',first)
        self.backend.request('conversation.acquire',first)
        with self.assertRaisesRegex(RuntimeError,'busy'):self.backend.request('conversation.acquire',second)
        self.backend.request('conversation.release',second);self.assertEqual(self.backend.owner,first)
        self.backend.request('conversation.release',first);self.assertIsNone(self.backend.owner)
        self.backend.request('conversation.acquire',second);self.assertEqual(self.backend.owner,second)

    def test_unknown_operations_and_invalid_owner_cannot_start_component(self):
        with patch.object(self.backend,'start',side_effect=AssertionError('Started component')):
            with self.assertRaises(ValueError):self.backend.request('shell',{'command':'echo ignored'})
            with self.assertRaises(ValueError):self.backend.request('conversation.acquire',{'token':'a','pid':os.getpid()})
            with self.assertRaises(ValueError):self.backend.request('enable',{'enabled':'true'})
            with self.assertRaisesRegex(ValueError,'publisher terms'):self.backend.request('model.download',{'id':'unreviewed'})

    def test_uncertain_native_save_releases_portal_binding_and_disables_capture(self):
        from unittest.mock import Mock
        self.backend.generation=42;self.backend.portal=Mock();self.backend.preferences['enabled']=True
        current={'revision':0,'phase':'ready','settings':{'shortcut':'ctrl+space'}}
        with patch.object(self.backend,'start'),patch.object(self.backend,'stop') as stop,patch.object(self.backend,'call',side_effect=[current,TimeoutError('Lost acknowledgement')]):
            with self.assertRaises(TimeoutError):self.backend.request('settings',{'revision':'42/0','values':{'shortcut':'ctrl+shift+space'}})
        self.backend.portal.bind.assert_called_once_with('ctrl+shift+space');stop.assert_called_once()
        self.assertFalse(self.backend.preferences['enabled'])

    def test_last_explicit_colour_edit_wins_even_when_messages_arrive_late(self):
        old=dictation.theme({'accent_hue':10});new=dictation.theme({'accent_hue':280})
        self.backend.request('theme',{**old,'edited_at':100})
        self.backend.request('theme',{**new,'edited_at':200})
        self.backend.request('theme',{**old,'edited_at':150})
        self.assertEqual(self.backend.preferences['theme'],new)

    def test_maintenance_refuses_live_conversation_capture(self):
        self.backend.request('conversation.acquire',{'token':'a'*32,'pid':os.getpid()})
        with self.assertRaisesRegex(RuntimeError,'Nothing was cancelled'):self.backend.request('shutdown',{})
        self.assertIsNotNone(self.backend.owner)
        self.backend.request('conversation.release',{'token':'a'*32})
        self.backend.request('shutdown',{})

    def test_lost_acquire_acknowledgement_releases_its_exact_owner(self):
        admitted=[]
        def call(method,params,**options):
            admitted.append((method,params))
            if method=='conversation.acquire':raise TimeoutError('Lost reply after admission')
            return {}
        lease=dictation.MicrophoneLease()
        with patch.object(dictation,'request',side_effect=call):
            with self.assertRaises(TimeoutError):lease.acquire()
        self.assertIsNone(lease.token)
        self.assertEqual(admitted[1][0],'conversation.release')
        self.assertEqual(admitted[0][1]['token'],admitted[1][1]['token'])

    def test_old_snapshot_cannot_write_after_component_restart(self):
        self.backend.generation=42
        with patch.object(self.backend,'start'),patch.object(self.backend,'call',return_value={'revision':0}) as calls:
            with self.assertRaisesRegex(RuntimeError,'refresh'):self.backend.request('settings',{'revision':'41/0','values':{'shortcut':'ctrl+space'}})
            calls.assert_not_called()
            self.backend.request('settings',{'revision':'42/0','values':{'shortcut':'ctrl+space'}})
            self.assertEqual(calls.call_args.args[1]['revision'],0)

    def test_timed_out_voice_request_cannot_be_admitted_after_slow_model_work(self):
        from unittest.mock import Mock
        value={'token':'a'*32,'pid':os.getpid(),'expires_at':100}
        with patch.object(broker.time,'time_ns',return_value=101),patch.object(self.backend,'call') as native:
            with self.assertRaisesRegex(RuntimeError,'expired'):self.backend.request('conversation.acquire',value)
            native.assert_not_called();self.assertIsNone(self.backend.owner)
        self.backend.child=Mock();self.backend.child.poll.return_value=None
        with patch.object(broker.time,'time_ns',side_effect=[99,101]),patch.object(self.backend,'call') as native:
            with self.assertRaisesRegex(RuntimeError,'expired'):self.backend.request('conversation.acquire',value)
            self.assertEqual([entry.args[0] for entry in native.call_args_list],['conversation.acquire','conversation.release'])
            self.assertEqual(native.call_args_list[0].args[1]['expires_at'],100)
            self.assertEqual(native.call_args.args[1]['token'],value['token']);self.assertIsNone(self.backend.owner)

    def test_private_authenticated_ipc_and_single_owner(self):
        with patch.dict(os.environ,{'AUGMENTOR_DICTATION_STATE':str(self.base)}),self.owned_brokers():
            state=dictation.request('status');self.assertFalse(state['enabled']);self.assertFalse(state['tray'])
            try:
                _,address,key=dictation.location()
                from multiprocessing.connection import Client
                from multiprocessing import AuthenticationError
                with self.assertRaises(AuthenticationError):Client(address,family='AF_PIPE' if os.name=='nt' else 'AF_UNIX',authkey=b'x'*32)
                value=dictation.theme({'accent_hue':280,'animation':False})
                dictation.request('theme',value)
                self.assertEqual(dictation.request('status')['theme'],value)
                lease=dictation.MicrophoneLease();lease.acquire();self.assertIsNotNone(lease.token);lease.release();self.assertIsNone(lease.token)
                if os.name=='nt':
                    from platform_adapters.windows_identity import private_file_descriptor
                    os.close(private_file_descriptor(self.base/'auth.key'))
                else:self.assertEqual((self.base/'auth.key').stat().st_mode&0o777,0o600)
            finally:dictation.request('shutdown',start=False)

    def test_incomplete_checkout_cannot_own_an_enabled_session(self):
        checkout=self.base/'checkout'
        for relative in ('services/dictation/server.py','services/dictation/portal.py','services/lifecycle/idle.py','apps/native/augmentor_linux/dictation.py'):
            target=checkout/relative;target.parent.mkdir(parents=True,exist_ok=True)
            shutil.copy2(ROOT/relative,target)
        if os.name=='nt':
            # Preserve native private-path/authentication adapters while leaving
            # the compiled component absent. Refusal must reach binary intake.
            shutil.copytree(ROOT/'services/platform_adapters',checkout/'services/platform_adapters',
                            ignore=shutil.ignore_patterns('__pycache__','*.pyc'))
        state=self.base/'state'
        if os.name=='nt':
            from platform_adapters.windows_identity import private_directory
            private_directory(state)
        else:state.mkdir(mode=0o700)
        original=b'{"enabled": true}\n';(state/'preferences.json').write_bytes(original)
        env={**os.environ,'AUGMENTOR_DICTATION_STATE':str(state),'PYTHONPATH':str(checkout/'apps/native')}
        result=subprocess.run([sys.executable,'-B',str(checkout/'services/dictation/server.py')],env=env,capture_output=True,timeout=8)
        self.assertNotEqual(result.returncode,0)
        self.assertIn(b'bundled Handy component is unavailable',result.stderr)
        self.assertEqual((state/'preferences.json').read_bytes(),original)
        with patch.dict(os.environ,{'AUGMENTOR_DICTATION_STATE':str(state)}):
            with self.assertRaisesRegex(RuntimeError,'not running'):dictation.request('status',start=False)

    def test_offscreen_ui_cannot_share_the_login_session_broker(self):
        home=self.base/'home';home.mkdir()
        with patch.dict(os.environ,{'HOME':str(home),'QT_QPA_PLATFORM':'offscreen'}),self.owned_brokers():
            os.environ.pop('AUGMENTOR_DICTATION_STATE',None)
            state,address,key=dictation.location()
            self.addCleanup(shutil.rmtree,state)
            try:
                self.assertNotEqual(state,home/'.local/share/augmentor/dictation')
                self.assertEqual(os.environ['AUGMENTOR_DICTATION_STATE'],str(state))
                if os.name=='nt':
                    from platform_adapters.windows_identity import require_private_directory
                    require_private_directory(state)
                else:self.assertEqual(state.stat().st_mode&0o777,0o700)
                self.assertFalse((home/'.local/share/augmentor/dictation').exists())
                self.assertEqual(dictation.location(),(state,address,key))
                lease=dictation.MicrophoneLease();lease.acquire();lease.release()
                self.assertFalse(dictation.request('status',start=False)['enabled'])
                self.assertFalse((home/'.local/share/augmentor/dictation').exists())
            finally:
                dictation.request('shutdown',start=False)

    @unittest.skipIf(os.name=='nt','Unix socket path limit')
    def test_long_state_path_uses_private_short_socket_and_preserves_capture_ownership(self):
        long_base=self.base/('long-home-'+'a'*110)
        with patch.dict(os.environ,{'AUGMENTOR_DICTATION_STATE':str(long_base)}):
            _,address,_=dictation.location();socket_base=Path(address).parent
            self.addCleanup(socket_base.rmdir)
            self.assertLess(len(os.fsencode(address)),100)
            self.assertEqual(socket_base.stat().st_mode&0o777,0o700)
            try:
                state=dictation.request('status');self.assertFalse(state['enabled'])
                lease=dictation.MicrophoneLease();lease.acquire();self.assertIsNotNone(lease.token);lease.release()
                self.assertEqual((long_base/'auth.key').stat().st_mode&0o777,0o600)
            finally:
                dictation.request('shutdown',start=False)
                import time
                for _ in range(100):
                    if not Path(address).exists():break
                    time.sleep(.01)
                Path(address).unlink(missing_ok=True)

    def test_theme_matches_native_colour_math(self):
        from PySide6.QtGui import QColor
        from augmentor_linux.preferences import DEFAULTS
        for mode in ('dark','light'):
            values={**DEFAULTS,'theme':mode,'hue':28,'accent_hue':278,'brightness':5,'accent_brightness':-4}
            actual=dictation.theme(values);s=values['saturation']/100
            background=QColor.fromHslF(28/360,s*.5625,(.12 if mode=='dark' else .92)+5/150)
            self.assertEqual(actual['background'],background.name())
            accent=QColor.fromHslF(278/360,s,(.73 if mode=='dark' else .30)-4/150)
            self.assertEqual(actual['accent'],accent.name())

if __name__=='__main__':unittest.main()
