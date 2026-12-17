#!/usr/bin/env python3
# Copyright © 2026 Manolo Remiddi · SPDX-License-Identifier: LicenseRef-Augmentor-MIT-Resale-1.0
"""Isolated real launchd/DSH first-run proof with a deterministic local model.

Run on a graphical ARM64 Mac using bundled Python. This creates one uniquely
named temporary LaunchAgent, removes that exact job afterward, and never uses
the owner's configured DSH profile or a real provider key.
"""
import argparse
import http.server
import importlib.util
import json
import os
import re
from pathlib import Path
import signal
import socket
import struct
import subprocess
import sys
import tempfile
import threading
import time
import uuid
import urllib.request


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--app-root', type=Path, required=True)
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--interfaces', action='store_true', help='Also drive the native composer and a fresh Chrome profile')
    parser.add_argument('--engine-first', action='store_true', help='Install with no model, then configure through DSH settings')
    parser.add_argument('--browser-checkpoint', type=Path, help='Private manual UI checkpoint; resume by creating <path>.continue')
    args = parser.parse_args()
    if sys.platform != 'darwin': parser.error('Requires macOS launchd.')
    root = args.app_root.resolve(); args.out.mkdir(parents=True, exist_ok=False)
    os.umask(0o077)
    calls = []
    class Model(http.server.BaseHTTPRequestHandler):
        def log_message(self, *_): pass
        def do_POST(self):
            body = json.loads(self.rfile.read(int(self.headers['Content-Length'])))
            assert self.headers['Authorization'] == 'Bearer fixture-only-key'
            calls.append(body)
            self.send_response(200)
            self.send_header('Content-Type', 'text/event-stream' if body.get('stream') else 'application/json')
            self.end_headers()
            if body.get('stream'):
                latest = next((m for m in reversed(body.get('messages', [])) if m.get('role') == 'user'), {})
                answer = 'Managed setup reopened.' if 'Managed setup reopened' in json.dumps(latest) else 'Managed setup verified.'
                for delta, finish in [({'role': 'assistant', 'content': answer}, None), ({}, 'stop')]:
                    event = {'id': 'fixture', 'object': 'chat.completion.chunk', 'created': 1, 'model': 'fixture',
                             'choices': [{'index': 0, 'delta': delta, 'finish_reason': finish}]}
                    self.wfile.write(('data: '+json.dumps(event)+'\n\n').encode()); self.wfile.flush()
                self.wfile.write(b'data: [DONE]\n\n')
            else:
                self.wfile.write(json.dumps({'id': 'fixture', 'object': 'chat.completion', 'created': 1, 'model': 'fixture',
                    'choices': [{'index': 0, 'message': {'role': 'assistant', 'content': 'OK'}, 'finish_reason': 'stop'}]}).encode())
    server = http.server.ThreadingHTTPServer(('127.0.0.1', 0), Model)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    spec = importlib.util.spec_from_file_location('managed_setup_proof', root/'scripts/setup-macos.py')
    managed = importlib.util.module_from_spec(spec); spec.loader.exec_module(managed)
    work = Path(tempfile.mkdtemp(prefix='amsetup-', dir='/tmp')).resolve()
    os.environ.update(XDG_CONFIG_HOME=str(work/'config'), XDG_DATA_HOME=str(work/'data'),
        XDG_STATE_HOME=str(work/'state'), XDG_RUNTIME_DIR=str(work/'run'),
        AUGMENTOR_SHARED_STATE=str(work/'shared-run'), AUGMENTOR_SHARED_DATA=str(work/'shared-data'),
        AUGMENTOR_SHARED_CONFIG=str(work/'shared-config'), AUGMENTOR_DSH_WORKSPACE_ROOT=str(work/'workspace'),
        PYTHONDONTWRITEBYTECODE='1')
    state = work/'managed'; label = 'com.augmentor.Agent.SetupProof.'+uuid.uuid4().hex
    agent = managed.LaunchAgent(root, state, label=label)
    request = {'url': f'http://127.0.0.1:{server.server_port}/v1', 'model': 'fixture',
               'apiKey': 'fixture-only-key', 'context': 32768}
    report = {'passed': False, 'scope': 'Real managed DSH/launchd with isolated state and a deterministic model; not notarized install acceptance.'}
    def wait_for(check, seconds=60):
        until = time.monotonic()+seconds
        while time.monotonic() < until:
            try:
                result = check()
                if result: return result
            except (OSError, RuntimeError, ValueError): pass
            time.sleep(.2)
        raise AssertionError('Managed setup proof timed out.')
    try:
        # Exercise the native host handshake before any engine is configured.
        version = json.loads((root/'release/product.json').read_bytes())['version']
        hello = json.dumps({'id': 1, 'method': 'augmentor/handshake',
                            'params': {'protocol': 'augmentor/1', 'version': version}}).encode()
        response = subprocess.run([root/'node/bin/node', root/'apps/browser/native-host.mjs'],
            input=struct.pack('<I', len(hello)) + hello, capture_output=True, timeout=15, check=True).stdout
        assert struct.unpack('<I', response[:4])[0] == len(response) - 4
        assert json.loads(response[4:])['result']['defaultHarness'] == 'dsh'
        report['freshBrowserDsh'] = True
        started = time.monotonic()
        install_request = {'action': 'install-runtime'} if args.engine_first else request
        result = managed.provision(root, state, install_request, agent=agent)
        report['provisionSeconds'] = round(time.monotonic()-started, 3)
        report['startupCheck'] = managed.private_json(state/'startup-check.json')
        assert result['saved'] and agent.loaded()
        sys.path[:0] = [str(root/'apps/native'), str(root/'services')]
        from augmentor_linux.adapters.dsh import DshAdapter
        adapter = DshAdapter(); adapter.call('host.describe')
        assert adapter.product
        from dsh.remote import client as remote_client
        remote = remote_client(result['endpoint'], result['home'])
        def check_browser_login():
            # Use a new cookie jar each time, like a browser without a DSH login.
            import http.cookiejar
            jar = http.cookiejar.CookieJar()
            opener = urllib.request.build_opener(urllib.request.ProxyHandler({}), urllib.request.HTTPCookieProcessor(jar))
            with opener.open(remote.browser_url(), timeout=15) as page:
                assert page.status == 200 and b'<html' in page.read(65536).lower()
                assert 'token=' not in page.url
            assert any(cookie.name.startswith('dsh-auth-') for cookie in jar)
        check_browser_login(); report['browserLoginWithoutManualKey'] = True
        if args.engine_first:
            assert not calls, 'Engine installation contacted a model'
            assert not remote.configured_providers()
            report['runtimeStartedWithoutModel'] = True
            if args.browser_checkpoint:
                managed.atomic_json(args.browser_checkpoint, {'endpoint':result['endpoint'], 'url':remote.browser_url()})
                print('Runtime is ready for the browser UI check.',flush=True)
                wait_for(lambda: Path(str(args.browser_checkpoint)+'.continue').exists(), 600)
            settings = managed.load_complete(root).model_settings(request['url'], request['model'], request['context'])
            settings['llm-pi-ai']['providers']['augmentor-model']['apiKeyEnv'] = 'FIXTURE_MODEL_API_KEY'
            remote.invoke('credentials/set', {'ref':'FIXTURE_MODEL_API_KEY', 'value':'fixture-only-key'})
            for ns, value in settings.items():
                section = adapter.setting(ns)
                adapter.call('settings.mutate', {'ns': ns, 'expectedRevision': section['revision'],
                    'ops': [{'op': 'set', 'path': [key], 'value': item} for key, item in value.items()]})
            wait_for(lambda: any(g.get('models') for g in adapter.model_catalog()['groups']))
        inventory = remote_client(result['endpoint'], result['home']).invoke('pluginInventory/list')['entries']
        active = {row['moduleName'] for row in inventory if row.get('enabled') and row.get('fiberPhase') == 'active'}
        required = set(managed.BUNDLES[2:])
        assert required <= active, {'missingPlugins': sorted(required-active)}
        report['requiredPluginsActive'] = sorted(required)
        catalog = adapter.model_catalog()
        assert any(m.get('id', m.get('model')) == 'fixture' for group in catalog['groups'] for m in group['models']), catalog
        session = 'managed-setup-'+uuid.uuid4().hex
        adapter.call('session.create', {'sessionId': session, 'agentPreset': 'augmentor-linux-product', 'cwd': str(work)})
        adapter.call('session.selectModel', {'sessionId': session, 'provider': 'augmentor-model', 'model': 'fixture'})
        before = len(calls)
        adapter.call('session.prompt', {'sessionId': session, 'mode': 'queue',
            'content': [{'type': 'text', 'text': 'Reply to the isolated managed setup fixture.'}]})
        wait_for(lambda: len(calls) > before and not next(r for r in adapter.call('session.list')['items'] if r['sessionId'] == session)['running'])
        history = adapter.call('session.history', {'sessionId': session})
        assert 'Managed setup verified.' in json.dumps(history)
        repeated = managed.provision(root, state, install_request, agent=agent)
        assert repeated == result
        # Stop/start the precise owned job: saved provider credentials and
        # conversation must survive, with no detached replacement process.
        agent.stop_failed_setup(); assert not agent.loaded()
        agent.start(); wait_for(lambda: adapter.call('host.describe'))
        check_browser_login(); report['browserLoginAfterRestart'] = True
        restored = adapter.call('session.history', {'sessionId': session})
        assert 'Managed setup verified.' in json.dumps(restored)
        if args.interfaces:
            spec = importlib.util.spec_from_file_location('preview_ui', Path(__file__).with_name('macos-preview-ui-proof.py'))
            ui = importlib.util.module_from_spec(spec); spec.loader.exec_module(ui)
            report['interfaces'] = ui.verify(root, work, args.out)
        report.update(passed=True, providerRequests=len(calls), modelAvailable=True,
                      chatCompleted=True, conversationRestored=True, repeatedSetupPreserved=True)
    except BaseException:
        # Only this isolated synthetic fixture is eligible for report excerpts.
        # Never copy runtime.json, auth stores or an installed user's logs.
        report['fixtureDiagnostics'] = {}
        for name in ('setup-dsh.log', 'runtime.log', 'startup-check.json'):
            file = state/name
            if file.is_file():
                excerpt = file.read_text(errors='replace')[-10000:]
                excerpt = re.sub(r'token=[A-Za-z0-9_-]+', 'token=[redacted]', excerpt)
                report['fixtureDiagnostics'][name] = excerpt.replace('fixture-only-key', '[redacted]')
        raise
    finally:
        try:
            agent.stop_failed_setup()
            if agent.owned(): agent.path.unlink()
            assert not agent.loaded()
            report['temporaryLaunchAgentRemoved'] = True
            # DSH may have contacted shared prompt/memory services. Those are
            # separate processes; the host's exit does not establish their exit.
            sys.path.insert(0, str(root/'services'))
            from platform_support import require_same_user
            for name in ('prompts.sock', 'dual-memory.sock'):
                path = work/'shared-run'/name
                with socket.socket(socket.AF_UNIX, socket.SOCK_STREAM) as peer:
                    peer.settimeout(2)
                    try: peer.connect(str(path))
                    except (FileNotFoundError, ConnectionRefusedError): continue
                    require_same_user(peer)
                    pid = struct.unpack('i', peer.getsockopt(0, 2, 4))[0]
                assert pid > 1 and pid != os.getpid()
                try: os.kill(pid, signal.SIGTERM)
                except ProcessLookupError: continue
                def stopped():
                    with socket.socket(socket.AF_UNIX, socket.SOCK_STREAM) as check:
                        check.settimeout(.2)
                        try: check.connect(str(path)); return False
                        except (FileNotFoundError, ConnectionRefusedError): return True
                wait_for(stopped, 10)
            report['fixtureSharedServicesStopped'] = True
        finally:
            server.shutdown(); server.server_close()
            # Retain private synthetic state/logs for diagnosis; no .app copy,
            # login job, credential from the owner or public artifact is created.
            report['privateFixtureDirectory'] = str(work)
            (args.out/'report.json').write_text(json.dumps(report, indent=2)+'\n')
            print(json.dumps(report), flush=True)


if __name__ == '__main__': main()
