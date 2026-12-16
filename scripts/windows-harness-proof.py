#!/usr/bin/env python3
# Copyright © 2026 Manolo Remiddi · SPDX-License-Identifier: LicenseRef-Augmentor-MIT-Resale-1.0
"""Race both installed AH clients, drain the verified Job and repeat on the same state."""
import json
import os
from pathlib import Path
import runpy
import subprocess
import sys
import tempfile
import time

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT/'apps/native'),str(ROOT/'services')]
BROWSER = """
import {PiConnection} from './dist/client/src/socket.js';
const c = await PiConnection.open(undefined,undefined,'ah');
try { console.log((await c.call('host.describe')).pid); }
finally { c.close(); }
"""


def exercise(base):
    from augmentor_linux.adapters.ah import AhAdapter
    from lifecycle.windows_preparation import WindowsPreparation
    import windows_supervisor as supervisor
    launch = runpy.run_path(str(ROOT/'scripts/launch-windows.py'))
    release = json.loads((ROOT/'release.json').read_text(encoding='utf-8'))
    if base is None:
        from platform_adapters.windows_identity import local_app_data
        from platform_adapters.windows_harness import supervised_release
        base = local_app_data()/'Augmentor'
        if (os.getenv('GITHUB_ACTIONS') != 'true' or os.getenv('RUNNER_ENVIRONMENT') != 'github-hosted'
                or os.path.lexists(base) or release.get('customerDistribution') is not True
                or not supervised_release(release)):
            raise ValueError('Public proof requires a clean hosted runner and an explicit preview.')
        try:
            launch['configure_qualification'](base,release)
        except ValueError:
            pass
        else:
            raise AssertionError('Public preview accepted development paths.')
        launch['load_launcher']().configure(windows_paths=None)
        paths = os.environ
    else:
        paths = launch['configure_qualification'](base,release)
        launch['load_launcher']().configure(windows_paths=paths)
    runtime = Path(paths['XDG_RUNTIME_DIR'])
    from platform_adapters.private_files import atomic_json
    from platform_adapters.paths import private_directory
    from lifecycle.admission import MaintenanceBusy
    config=private_directory(Path(paths['XDG_CONFIG_HOME'])/'augmentor-harness/agent')
    model=dict(id='proof',name='Offline proof',reasoning=False,input=['text'],contextWindow=24576,maxTokens=8192)
    atomic_json(config/'models.json',dict(providers=dict(local=dict(api='openai-completions',
        baseUrl='http://127.0.0.1:1/v1',apiKey='fixture-only',models=[model]))))
    for cycle in range(2):
        supervisor.ensure(ROOT)
        start = time.monotonic()
        with subprocess.Popen([str(ROOT/'node/node.exe'),'--input-type=module','-e',BROWSER],
                              cwd=ROOT,stdout=subprocess.PIPE,text=True) as browser:
            desktop = AhAdapter()
            info = desktop.call('host.describe')
            output = browser.communicate(timeout=110)[0]
            assert browser.returncode == 0 and int(output.strip()) == info['pid']
        assert desktop.workspace() == base.resolve(strict=True)/'data/augmentor-harness/workspace'
        print('Same verified owner',cycle+1,round(time.monotonic()-start,2),flush=True)
        recorded=[]
        def checkpoint(stage,participant):
            if type(participant).__name__=='HarnessParticipant':
                assert participant.pid==info['pid']
                recorded.append(stage)
            with (base/'proof.log').open('a') as log:
                print(stage,type(participant).__name__,file=log,flush=True)
                os.fsync(log.fileno())
        def drain():
            with WindowsPreparation(ROOT,runtime,Path(paths['AUGMENTOR_SHARED_STATE']),
                                    supervisor.managed_directory()) as prep:
                prep.drain(checkpoint=checkpoint)
        sid='qualification'
        if cycle==0:
            desktop.call('session.create',dict(sessionId=sid,cwd=str(desktop.workspace()),
                                               selection=dict(provider='local',model='proof')))
            draft=desktop.call('draft.describe',dict(sessionId=sid))
            saved=desktop.call('draft.text',dict(sessionId=sid,text='Keep this draft.',
                                                expectedTextRevision=draft['textRevision']))
            try:drain()
            except MaintenanceBusy as error:
                if 'unsent Harness drafts' not in str(error):raise
            else:raise AssertionError('Maintenance accepted unsent work.')
            assert recorded==[]
            assert desktop.call('host.describe')['pid']==info['pid']
            assert desktop.call('draft.describe',dict(sessionId=sid))['text']=='Keep this draft.'
            desktop.call('draft.text',dict(sessionId=sid,text='',expectedTextRevision=saved['textRevision']))
            print('Draft preserved across refused shutdown',flush=True)
        else:
            assert desktop.call('draft.describe',dict(sessionId=sid))['text']==''
        drain()
        assert recorded==['commit-intent','commit-acknowledged','exited']
        print('Maintenance drained',cycle+1,flush=True)


if __name__ == '__main__':
    if sys.platform != 'win32' or Path(sys.executable).resolve() != ROOT/'python/python.exe':
        raise SystemExit('Run with the staged Windows interpreter.')
    if sys.argv[1:] == ['--hosted-preview']:
        exercise(None)
        sys.exit(0)
    temporary = Path(tempfile.mkdtemp(prefix='aug-ah-proof-')).resolve(strict=True)
    print('Disposable fixture',temporary.name,flush=True)
    exercise(temporary/'private')
    import shutil
    shutil.rmtree(temporary)
