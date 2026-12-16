# Copyright © 2026 Manolo Remiddi · SPDX-License-Identifier: LicenseRef-Augmentor-MIT-Resale-1.0
"""Start the package's own AH only for a new, unregistered Unix profile."""
from contextlib import contextmanager
import fcntl
import json
import os
from pathlib import Path
import stat
import subprocess
import sys
import time

from . import __version__
from .ah_connection import absolute, private_record

ROOT = Path(__file__).resolve().parents[3]


def directory(path):
    path = absolute(str(path))
    path.mkdir(mode=0o700, parents=True, exist_ok=True)
    info = path.lstat()
    if not stat.S_ISDIR(info.st_mode) or info.st_uid != os.getuid() or info.st_mode & 0o077:
        raise ValueError('The packaged Harness needs a private, owned directory.')
    return path


@contextmanager
def exclusive(path):
    fd = os.open(directory(path), os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
    try:
        fcntl.flock(fd, fcntl.LOCK_EX)
        yield
    finally:
        os.close(fd)


def present(path):
    try:
        path.lstat()
        return True
    except FileNotFoundError:
        return False


def installed(*, existing_only=False):
    manifest = ROOT/'release.json'
    if not present(manifest):
        return None
    release = json.loads(manifest.read_text(encoding='utf-8'))
    if release.get('unixHarness') != 'embedded/1':
        return None
    mac = sys.platform == 'darwin'
    if (release.get('target') != ('macos-arm64' if mac else 'debian13-amd64')
            or release.get('version') != __version__):
        raise ValueError('The packaged Harness and client versions differ.')
    home = Path.home()
    base = home/'Library/Application Support/Augmentor' if mac else None
    data = Path(os.environ.get('XDG_DATA_HOME', base/'data' if mac else home/'.local/share'))
    state = Path(os.environ.get('XDG_STATE_HOME', base/'state' if mac else home/'.local/state'))
    config = Path(os.environ.get('XDG_CONFIG_HOME', base/'config' if mac else home/'.config'))
    registration = (home/'Library/LaunchAgents/com.augmentor.Harness.plist' if mac
                    else data/'augmentor-harness/startup/current.json')
    owner = state/'augmentor-packaged-ah'
    if existing_only and (not present(owner/"owner.json") or present(registration)):
        return None
    with exclusive(owner):
        marker = owner/'owner.json'
        external = present(registration)
        kind = 'registered' if external else 'embedded'
        record = {'schema':'augmentor-unix-owner/1','owner':kind}
        if present(marker):
            if private_record(marker) != record:
                raise ValueError('Harness ownership changed. Restore the selected registration before connecting.')
        else:
            previous = home/'Library/Application Support/Augmentor Harness' if mac else registration.parent
            if not external and (present(previous) or any(owner.iterdir())):
                raise ValueError('An existing Harness needs repair. Restore its registration before connecting.')
            with os.fdopen(os.open(marker, os.O_CREAT | os.O_EXCL | os.O_WRONLY | os.O_NOFOLLOW, 0o600),'w') as stream:
                json.dump(record, stream)
                stream.flush()
                os.fsync(stream.fileno())
        if external:
            return None
        for name in ('node/bin/node','dist/runtime/src/main.js','scripts/run-component.py',
                     'apps/harness/index.html','dist/harness-web/dsh-gui.js',
                     'config/agent-persona.md','config/browser-recovery.md'):
            if not (ROOT/name).is_file():
                raise ValueError('Incomplete packaged Harness. Reinstall the application.')
        runtime = owner
        if mac:
            runtime = directory(Path(os.environ.get('XDG_RUNTIME_DIR',f'/tmp/augmentor-{os.getuid()}')).resolve())
        endpoint = runtime/'ah.sock'
        if len(os.fsencode(endpoint)) >= (104 if mac else 108):
            raise ValueError('The Harness socket path is too long.')
        shared = Path(os.environ.get('AUGMENTOR_SHARED_STATE', runtime/'shared' if mac else state/'augmentor'))
        if mac and str(shared).startswith('/tmp/'):
            shared = Path('/private')/shared.relative_to('/')
        profile = dict(state=owner, config=directory(config/'augmentor-packaged-ah'),
                       workspace=directory(data/'augmentor-packaged-ah/workspace'), socket=endpoint,
                       sharedState=directory(shared),
                       sharedData=directory(os.environ.get('AUGMENTOR_SHARED_DATA',data/'augmentor')))
        return {key:str(path) for key,path in profile.items()}, str(ROOT), __version__


def start(value):
    from .pi_client import Connection
    from .ah_connection import check_description
    p = value['profile']
    def ready():
        try:
            client = Connection(p['socket'])
        except (FileNotFoundError, ConnectionRefusedError):
            return False
        try:
            check_description(value, client.call('host.describe'))
            return True
        finally:
            client.close()

    with exclusive(Path(p['state'])/'launch'):
        if installed() != (p, value['root'], value['version']):
            raise ValueError('Harness ownership changed before startup.')
        if ready():
            return
        env = {k:v for k,v in os.environ.items() if k not in ('NODE_OPTIONS','NODE_PATH')
               and not k.startswith(('AUGMENTOR_PI_', 'AUGMENTOR_HARNESS'))}
        node = str(ROOT/'node/bin/node')
        env.update(AUGMENTOR_PI_CONFIG=p['config'], AUGMENTOR_PI_STATE=p['state'],
                   AUGMENTOR_PI_SOCKET=p['socket'], AUGMENTOR_PI_WORKSPACE=p['workspace'],
                   AUGMENTOR_SHARED_STATE=p['sharedState'], AUGMENTOR_SHARED_DATA=p['sharedData'],
                   AUGMENTOR_PYTHON=sys.executable, AUGMENTOR_PI_NODE=node,
                   AUGMENTOR_HARNESS='1', PI_TELEMETRY='0', PI_SKIP_VERSION_CHECK='1',
                   DSH_TELEMETRY_DISABLED='1', DSH_TELEMETRY_MODE='DISABLED')
        child = subprocess.Popen([sys.executable,'-I','-B',str(ROOT/'scripts/run-component.py'),
            'runtime',node,str(ROOT/'dist/runtime/src/main.js')], cwd=p['workspace'], env=env,
            stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
            start_new_session=True, umask=0o077)
        deadline = time.monotonic()+60
        while time.monotonic() < deadline:
            if ready():
                return
            if child.poll() is not None:
                raise RuntimeError('Packaged Harness exited before startup. Check installation maintenance.')
            time.sleep(.1)
        raise TimeoutError('Timed out waiting for the packaged Harness.')


def executable(pid):
    if sys.platform == 'darwin':
        import ctypes
        library = ctypes.CDLL('/usr/lib/libproc.dylib', use_errno=True)
        path = ctypes.create_string_buffer(4096)
        if library.proc_pidpath(pid, path, len(path)) <= 0:
            return None
        return Path(os.fsdecode(path.value))
    try:
        return Path(os.readlink(f'/proc/{pid}/exe'))
    except (FileNotFoundError, ProcessLookupError):
        return None


def verify_owner(client, value):
    import socket
    import struct
    from .ah_connection import check_description
    # LocalSocket already verifies peer UID before the protocol handshake.
    if sys.platform == 'darwin':
        pid = struct.unpack('i', client.socket.getsockopt(0, 2, 4))[0]  # LOCAL_PEERPID
    else:
        pid = struct.unpack('3i', client.socket.getsockopt(socket.SOL_SOCKET, socket.SO_PEERCRED, 12))[0]
    info = client.call('host.describe')
    check_description(value, info)
    if pid <= 1 or info['pid'] != pid or executable(pid) != ROOT/'node/bin/node':
        raise ValueError('Close the running Harness from its own installation before updating.')
    return pid


def stop():
    """Never start a missing owner, signal a PID, or touch a separate registration."""
    from .pi_client import Connection
    from .ah_connection import selection
    if os.environ.get('AUGMENTOR_AH_CONNECTION') or not installed(existing_only=True):
        return False
    value = selection()
    if value['start'] != 'packaged-unix':
        return False
    p = value['profile']
    with exclusive(Path(p['state'])/'launch'):
        if selection() != value:
            raise ValueError('Harness ownership changed during maintenance.')
        try:
            client = Connection(p['socket'])
        except (FileNotFoundError, ConnectionRefusedError):
            return False
        try:
            pid = verify_owner(client, value)
            if not client.call('host.shutdown').get('accepted'):
                raise RuntimeError('The packaged Harness refused shutdown.')
        finally:
            client.close()
        deadline = time.monotonic()+20
        while present(Path(p['socket'])) or executable(pid) == ROOT/'node/bin/node':
            if time.monotonic() >= deadline:
                raise TimeoutError('The Harness is still shutting down. Retry maintenance later.')
            time.sleep(.1)
        return True
