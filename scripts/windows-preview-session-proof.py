# Copyright © 2026 Manolo Remiddi · SPDX-License-Identifier: LicenseRef-Augmentor-MIT-Resale-1.0
"""Exercise the installed supervisor and real sessions against a synthetic loopback model."""
import hashlib
import http.server
import json
import os
from pathlib import Path
import runpy
import socket
import subprocess
import sys
import threading
import time

if (sys.platform != 'win32' or not __debug__ or os.getenv('GITHUB_ACTIONS') != 'true'
        or os.getenv('RUNNER_ENVIRONMENT') != 'github-hosted'):
    raise SystemExit('Only for the disposable hosted Windows preview job.')
root=Path(sys.executable).parents[1]
phase=sys.argv[1]
sys.path[:0]=[str(root/'services'),str(root/'apps/native')]
launch=runpy.run_path(str(root/'scripts/launch-windows.py'))
release=launch['preflight'](root)
launch['load_launcher']().configure(windows_paths=None)
from platform_adapters.paths import private_directory
from dsh import managed
from lifecycle.windows_preparation import WindowsPreparation
import windows_supervisor as owner
work=Path(os.environ['LOCALAPPDATA'])/'Augmentor'
state=owner.managed_directory()
expected = {'clean':'0.2.18','initial':'0.2.17','upgrade':'0.2.18','rollback':'0.2.17'}
assert release['version']==expected[phase] and release['customerDistribution'] is True
if phase in ('clean','upgrade'):
    status = json.loads(subprocess.check_output([
        root/'node/node.exe', root/'apps/browser/shared/updates.mjs',
        json.dumps({'action':'status'})], timeout=25))
    assert status['running'] == json.loads((root/'release.json').read_text())['version']
    assert status['weekly'] is False
from augmentor_linux.preferences import Preferences
if phase=='clean':
    assert Preferences().values['harness']=='dsh'
    assert not (state/'setup.json').exists()
    print('Clean Windows installation defaults to DSH.')
    sys.exit(0)
assert root==work.parent/'Programs/Augmentor Agent/current'
reference=Path(os.environ['RUNNER_TEMP'])/'augmentor-pair-hashes.json'
if phase=='initial':
    assert not reference.exists() and not (state/'setup.json').exists()
def fingerprints():
    return {key:hashlib.sha256((state/key).read_bytes()).hexdigest() for key in
            ('runtime.json','home/settings.yaml','home/profiles/web/cordis.patch.yml',
             'home/profiles/web/augmentor-product/browser/dist/index.js')}
if phase!='initial':
    assert fingerprints()==json.loads(reference.read_bytes())
print(phase,release['version'],flush=True)
os.environ['AUGMENTOR_DSH_WORKSPACE_ROOT']=str(private_directory(work/'workspace'))
def main():
    if phase=='initial' and not (work/'config/resonant-voice/config.json').exists():
        voice_home=private_directory(work/'config/resonant-voice')
        with socket.socket() as vacant:
            vacant.bind(('127.0.0.1',0));voice_port=vacant.getsockname()[1]
        managed.atomic_json(voice_home/'config.json',{'port':voice_port})
    class Model(http.server.BaseHTTPRequestHandler):
        def log_message(self, *_): pass
        def do_POST(self):
            body = json.loads(self.rfile.read(int(self.headers['Content-Length'])))
            assert self.headers['Authorization'] == 'Bearer fixture-only-key'
            self.send_response(200)
            self.send_header('Content-Type', 'text/event-stream' if body.get('stream') else 'application/json')
            self.end_headers()
            if body.get('stream'):
                for delta, finish in [({'role': 'assistant', 'content': 'VERIFIED-'+phase}, None), ({}, 'stop')]:
                    event = {'id': 'fixture', 'object': 'chat.completion.chunk', 'created': 1, 'model': 'fixture',
                             'choices': [{'index': 0, 'delta': delta, 'finish_reason': finish}]}
                    self.wfile.write(('data: '+json.dumps(event)+'\n\n').encode()); self.wfile.flush()
                self.wfile.write(b'data: [DONE]\n\n')
            else:
                self.wfile.write(json.dumps({'id': 'fixture', 'object': 'chat.completion', 'created': 1, 'model': 'fixture',
                    'choices': [{'index': 0, 'message': {'role': 'assistant', 'content': 'OK'}, 'finish_reason': 'stop'}]}).encode())
    server = http.server.ThreadingHTTPServer(('127.0.0.1', 18496), Model)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    state = owner.managed_directory(); agent = owner.ManagedAgent(root, state)
    owner.ensure(root)
    try:
        if phase=='initial':
            managed.provision(root,state,dict(url='http://127.0.0.1:18496/v1',model='fixture',apiKey='fixture-only-key',context=32768),agent=agent,manager_type='windows-supervisor')
        else:agent.start()
        from augmentor_linux.adapters.dsh import DshAdapter
        adapter=DshAdapter()
        for i in range(90):
            try:adapter.call('host.describe');break
            except Exception:
                if i==89:raise
                time.sleep(.5)
        assert adapter.product
        from dsh.setup import current,http as get_json
        for name in ('augmentor','augmentor-product'):
            for attempt in range(40):
                try:
                    actual=get_json(current()['endpoint'],'/api/'+name)['version']
                    break
                except OSError:
                    if attempt==39:raise
                    time.sleep(.25)
            assert actual==expected[phase],(name,actual,expected[phase])
        sid='augmentor-linux-product-'+'4'*32
        if phase=='initial':
            adapter.call('session.create',dict(sessionId=sid,agentPreset='augmentor-linux-product',cwd=str(work/'workspace')))
            adapter.call('session.selectModel',dict(sessionId=sid,provider='augmentor-model',model='fixture'))
        def messages():
            ev=adapter.call('session.history',dict(sessionId=sid))['events']
            return [x['text'].strip() for r in ev if r['event']['type']=='assistant/message' for x in r['event']['data']['message']['content'] if x['type']=='text']
        previous=messages()
        assert previous=={'initial':[], 'upgrade':['VERIFIED-initial'],
                          'rollback':['VERIFIED-initial','VERIFIED-upgrade']}[phase]
        if phase!='initial':assert 'VERIFIED-initial' in previous
        assert 'VERIFIED-'+phase not in previous
        assert adapter.call('session.prompt',dict(sessionId=sid,mode='queue',content=[dict(type='text',text='Reply to migration check '+phase)]))['accepted']
        for i in range(120):
            time.sleep(.4)
            if messages()!=previous and not next(r for r in adapter.call('session.list')['items'] if r['sessionId']==sid)['running']:break
        assert messages()==previous+['VERIFIED-'+phase]
    finally:
        server.shutdown()
        with WindowsPreparation(root,work/'run',work/'run/shared',state) as prep:
            prep.drain(checkpoint=lambda *_:None)
    if phase=='initial':
        reference.write_text(json.dumps(fingerprints()))
    assert fingerprints()==json.loads(reference.read_bytes())
    print('PASS',phase)
main()
