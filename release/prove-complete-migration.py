# Copyright © 2026 Manolo Remiddi · SPDX-License-Identifier: LicenseRef-Augmentor-MIT-Resale-1.0
"""Only run inside the disposable full installer proof, as its synthetic user."""
import json
import os
from pathlib import Path
import socket
import subprocess
import sys
import time

app = Path('/usr/lib/augmentor')
home = Path.home()
if home != Path('/home/reviewer') or not Path('/bundle/bundle.json').is_file():
    raise SystemExit('Run the disposable migration container.')
data = home/'.local/share/augmentor'
cli = data/'dsh-runtime/node_modules/.bin/dsh'
node = app/'node/bin/node'
config = home/'.config/augmentor/harnesses.json'
pointer = data/'desktop.json'
saved = home/'saved-pointer'
original = home/'saved-dsh'
phase = sys.argv[1]
assert json.loads(config.read_text())['dsh']['version'] == '0.2.13'
if phase == 'initial':
    original.write_bytes(config.read_bytes())
assert config.read_bytes() == original.read_bytes()
os.environ.update(DSH_HOME=str(data/'dsh-home'), DSH_TELEMETRY_MODE='DISABLED',
                  DSH_TELEMETRY_DISABLED='1', AUGMENTOR_MODEL_API_KEY='fixture',
                  PATH=os.pathsep.join([str(node.parent),str(cli.parent),os.environ['PATH']]))
deploy = [sys.executable,'-B',app/'scripts/desktop-deployment.py']


def exercise():
    before = json.loads(pointer.read_text())
    if phase == 'rollback':
        assert before['version'] == '0.2.18'
        subprocess.run([sys.executable,'-B',Path(before['root'])/'scripts/desktop-deployment.py','rollback'],check=True)
        assert json.loads(pointer.read_text()) == json.loads(saved.read_text())
        print('Old login pointer and DSH configuration restored',flush=True)
        return
    if phase == 'upgrade':
        assert before['version'] == '0.2.13' and Path(before['root']) != app
        saved.write_bytes(pointer.read_bytes())
    revision = json.loads((app/'release.json').read_text())['source']['commit']
    release = Path(subprocess.check_output([*deploy,'stage',app,'--source-ref',revision,
                   '--python',data/'python/bin/python','--node',node],text=True).strip())
    subprocess.run([*deploy,'activate',release],check=True)
    now = json.loads(pointer.read_text())
    if phase == 'upgrade':
        status = json.loads(subprocess.check_output([
            release/'node/bin/node', release/'apps/browser/shared/updates.mjs',
            json.dumps({'action':'status'})], timeout=25))
        assert status['running'] == json.loads((release/'release.json').read_text())['version']
        assert status['weekly'] is False
    assert Path(now['root']) == release and now['sourceRef'] == revision
    assert now['version'] == ('0.2.18' if phase == 'upgrade' else '0.2.13')
    if phase == 'upgrade':
        sys.path.insert(0,str(release/'apps/native'))
        from augmentor_linux.preferences import Preferences
        assert Preferences().values['harness'] == 'dsh'
        result = subprocess.run([*deploy,'rollback'],capture_output=True,text=True)
        assert result.returncode and 'Desktop and runtime package versions differ' in result.stderr, result
        assert json.loads(pointer.read_text()) == now
        print('Mismatched downgrade refused safely',flush=True)


if phase in ('upgrade','rollback'):
    exercise()
    assert config.read_bytes() == original.read_bytes()
    sys.exit(0)

proc = subprocess.Popen([node,cli.resolve(),'web','--no-open','--host','127.0.0.1','--port','3080'],
                        stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
try:
    for _ in range(120):
        if proc.poll() is not None:
            raise RuntimeError('Fixture runtime exited')
        try:
            with socket.create_connection(('127.0.0.1',3080),timeout=.5):
                break
        except OSError:
            time.sleep(.4)
    else:
        raise RuntimeError('DSH not ready')
    exercise()
    assert config.read_bytes() == original.read_bytes()
finally:
    proc.terminate()
    proc.wait(timeout=15)
