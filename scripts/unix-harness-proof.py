#!/usr/bin/env python3
# Copyright © 2026 Manolo Remiddi · SPDX-License-Identifier: LicenseRef-Augmentor-MIT-Resale-1.0
"""Exercise the installed Unix clients with a disposable HOME and no model request."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import time

BROWSER = """
import { PiConnection } from './dist/client/src/socket.js';
const c = await PiConnection.open(undefined,undefined,'ah');
try { console.log((await c.call('host.describe')).pid); }
finally { c.close(); }
"""


def exercise(root, home):
    sys.path[:0] = [str(root/'apps/native'), str(root/'services')]
    node = root/'node/bin/node'
    os.environ.clear()
    os.environ.update(HOME=str(home), PATH=str(node.parent)+':/usr/bin:/bin',
                      AUGMENTOR_PYTHON=sys.executable, AUGMENTOR_PI_NODE=str(node),
                      XDG_RUNTIME_DIR=str(home/'run'), XDG_STATE_HOME=str(home/'state'),
                      XDG_DATA_HOME=str(home/'data'), XDG_CONFIG_HOME=str(home/'config'),
                      AUGMENTOR_PI_STATE=str(home/'legacy'), PYTHONDONTWRITEBYTECODE='1')
    os.umask(0o077)
    from augmentor_linux.adapters.ah import AhAdapter
    from augmentor_linux.ah_connection import selection
    from augmentor_linux.packaged_ah import stop
    assert not stop()
    binding = selection()
    assert binding['start']=='packaged-unix' and Path(binding['root'])==root
    assert all(Path(path).is_relative_to(home) for path in binding['profile'].values())
    endpoint = Path(binding['profile']['socket'])
    from augmentor_linux.pi_client import ContractError
    agent = Path(binding['profile']['config'])/'agent'
    agent.mkdir(mode=0o700)
    model = dict(id='proof',name='Offline proof',reasoning=False,input=['text'],contextWindow=24576,maxTokens=8192)
    (agent/'models.json').write_text(json.dumps(dict(providers=dict(local=dict(api='openai-completions',
        baseUrl='http://127.0.0.1:1/v1',apiKey='fixture-only',models=[model])))))
    for cycle in range(2):
        before = time.monotonic()
        client = AhAdapter()
        with subprocess.Popen([str(node),'--input-type=module','-e',BROWSER],
                              cwd=root,stdout=subprocess.PIPE,text=True) as browser:
            try:
                info = client.call('host.describe')
                output = browser.communicate(timeout=110)[0]
                assert browser.returncode==0 and int(output.strip())==info['pid']
                assert not (home/'legacy').exists()
                assert client.workspace().is_relative_to(home)
                assert (Path(info['stateDir'])/'harness.json').is_file()
                print('One verified owner',cycle+1,round(time.monotonic()-before,2),flush=True)
                sid = 'qualification'
                if cycle == 0:
                    client.call('session.create',dict(sessionId=sid,cwd=str(client.workspace()),
                                                       selection=dict(provider='local',model='proof')))
                    draft = client.call('draft.describe',dict(sessionId=sid))
                    saved = client.call('draft.text',dict(sessionId=sid,text='Keep this draft.',
                                                          expectedTextRevision=draft['textRevision']))
                    try:
                        stop()
                    except ContractError as error:
                        if 'unsent Harness drafts' not in str(error):
                            raise
                    else:
                        raise AssertionError('Maintenance accepted unsent work.')
                    assert client.call('host.describe')['pid']==info['pid']
                    assert client.call('draft.describe',dict(sessionId=sid))['text']=='Keep this draft.'
                    client.call('draft.text',dict(sessionId=sid,text='',expectedTextRevision=saved['textRevision']))
                    print('Draft preserved across refused shutdown',flush=True)
                else:
                    assert client.call('draft.describe',dict(sessionId=sid))['text']==''
            finally:
                if browser.poll() is None:
                    browser.communicate(timeout=110)
                if endpoint.exists():
                    assert stop() and not stop()
        until = time.monotonic()+15
        while endpoint.exists() and time.monotonic()<until:
            time.sleep(.1)
        assert not endpoint.exists()


if __name__ == '__main__':
    with tempfile.TemporaryDirectory(prefix='ah-',dir='/tmp') as tmp:
        exercise(Path(sys.argv[1]).resolve(strict=True), Path(tmp).resolve())
