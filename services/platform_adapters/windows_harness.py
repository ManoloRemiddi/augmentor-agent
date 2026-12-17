# Copyright © 2026 Manolo Remiddi · SPDX-License-Identifier: LicenseRef-Augmentor-MIT-Resale-1.0
"""Fixed per-user Harness paths for the Windows package."""
import json
import os
from pathlib import Path
import subprocess
import sys
import time

from .paths import private_directory
from .private_files import require_directory


def supervised_release(release):
    if release.get('windowsHarness') != 'supervisor/1':
        return False
    if release.get('qualificationStatus') == 'development-candidate':
        return release.get('customerDistribution') is False
    return (release.get('schema') == 'augmentor-windows-preview/1'
            and release.get('qualificationStatus') == 'public-preview'
            and release.get('customerDistribution') is True
            and release.get('supportedHarness') == 'dsh'
            and release.get('version') == release.get('previewVersion') == '0.2.17'
            and release.get('spokenReplies') is False)


def installed_profile(root):
    release = json.loads((root/'release.json').read_text(encoding='utf-8'))
    if (sys.platform != 'win32' or not supervised_release(release)
            or release.get('target') not in ('windows-x64','windows-arm64')):
        raise ValueError('This installation has no registered Windows Harness.')
    for file in ('node/node.exe','python/python.exe','dist/runtime/src/main.js',
                 'apps/harness/index.html','dist/harness-web/dsh-gui.js'):
        if not (root/file).is_file():
            raise ValueError('The installed Windows Harness is incomplete.')
    paths = {name:require_directory(Path(os.environ['XDG_'+name+'_HOME']))
             for name in ('STATE','CONFIG','DATA')}
    state = private_directory(paths['STATE']/'augmentor-harness')
    profile = dict(state=state, config=private_directory(paths['CONFIG']/'augmentor-harness'),
        workspace=private_directory(paths['DATA']/'augmentor-harness/workspace'),
        sharedState=private_directory(Path(os.environ['AUGMENTOR_SHARED_STATE'])),
        sharedData=private_directory(Path(os.environ.get('AUGMENTOR_SHARED_DATA',paths['DATA']/'augmentor'))),
        socket=state/'runtime.sock')
    return {key:str(path) for key,path in profile.items()}, release['version']


def launch(root):
    from .processes import OwnedProcess
    from .transport import LocalSocket
    p, _ = installed_profile(root)
    with LocalSocket() as probe:
        probe.settimeout(1)
        try:probe.connect(p['socket'])
        except FileNotFoundError:pass
        else:raise ValueError('An unowned Harness is using this profile. Close it before starting.')
    env = {k:v for k,v in os.environ.items() if k not in ('NODE_OPTIONS','NODE_PATH')
           and not k.startswith(('AUGMENTOR_PI_', 'AUGMENTOR_HARNESS'))}
    env.update(AUGMENTOR_PI_CONFIG=p['config'], AUGMENTOR_PI_STATE=p['state'],
        AUGMENTOR_PI_SOCKET=p['socket'], AUGMENTOR_PI_WORKSPACE=p['workspace'],
        AUGMENTOR_SHARED_STATE=p['sharedState'], AUGMENTOR_SHARED_DATA=p['sharedData'],
        AUGMENTOR_PYTHON=str(root/'python/python.exe'), AUGMENTOR_PI_NODE=str(root/'node/node.exe'),
        AUGMENTOR_HARNESS='1', AUGMENTOR_PI_LINUX_TOOLS='0', PI_TELEMETRY='0',
        PI_SKIP_VERSION_CHECK='1', DSH_TELEMETRY_DISABLED='1', DSH_TELEMETRY_MODE='DISABLED')
    # The owner's startup output can contain a private browser access URL.
    return OwnedProcess([env['AUGMENTOR_PI_NODE'],str(root/'dist/runtime/src/main.js')],
        cwd=p['workspace'],env=env,stdin=subprocess.DEVNULL,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)


def start(expected):
    from windows_supervisor import ensure, request
    from augmentor_linux.pi_client import Connection
    from augmentor_linux.ah_connection import check_description
    root = Path(expected['root'])
    ensure(root)
    request('start-ah',root=root)
    deadline = time.monotonic()+60
    while True:
        try:
            client = Connection(expected['profile']['socket'])
        except FileNotFoundError:
            if time.monotonic() >= deadline:
                raise TimeoutError('Timed out waiting for the registered Windows Harness.')
            if not request('status',root=root)['companions']['ah']['running']:
                raise ValueError('The Windows Harness exited before startup completed.')
            time.sleep(.2)
            continue
        try:check_description(expected,client.call('host.describe'))
        finally:client.close()
        return


class HarnessParticipant:
    def __init__(self, pid):
        self.pid = pid


def drain(root, owner, checkpoint, check):
    # The maintenance coordinator has already fenced launches. Recheck the
    # actual Node process in the retained supervisor Job before any shutdown.
    sys.path.insert(0,str(root/'apps/native'))
    from augmentor_linux.pi_client import Connection
    from augmentor_linux.ah_connection import check_description
    profile, version = installed_profile(root)
    client = Connection(profile['socket'])
    try:
        info = client.call('host.describe')
        check_description(dict(profile=profile,version=version),info)
        owner.observe_child('ah',info['pid'])
        from lifecycle.admission import MaintenanceBusy
        if info.get('unsentHarnessDrafts') != 0:
            raise MaintenanceBusy('Send or clear unsent Harness drafts before maintenance.')
        if any(value for name,value in info.items() if name.startswith('active')):
            raise MaintenanceBusy('Wait for active Harness work before maintenance.')
        participant = HarnessParticipant(info['pid'])
        check()
        checkpoint('commit-intent', participant)
        try:
            if client.call('host.shutdown').get('accepted') is not True:
                raise ValueError('The Windows Harness refused shutdown.')
        except Exception:
            checkpoint('commit-unknown', participant)
            raise
        checkpoint('commit-acknowledged', participant)
    finally:client.close()
    # The supervisor retains the Job until the Node owner and all helpers exit.
    deadline = time.monotonic()+20
    while True:
        check()
        status = owner.exchange(json.dumps({'action':'status'}))
        if status['companions']['ah']['running'] is False:
            checkpoint('exited', participant)
            return
        if time.monotonic() >= deadline:
            raise TimeoutError('The Windows Harness is still draining.')
        time.sleep(.1)
