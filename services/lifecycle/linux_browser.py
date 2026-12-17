# Copyright © 2026 Manolo Remiddi · SPDX-License-Identifier: LicenseRef-Augmentor-MIT-Resale-1.0
"""Bounded browser reconnect barrier for one user's Linux package maintenance."""
import json
import os
from pathlib import Path
import secrets
import stat
import tempfile
import time
from contextlib import contextmanager


def runtime():
    uid = os.getuid()
    supplied = os.environ.get('XDG_RUNTIME_DIR')
    path = Path(supplied or f'/run/user/{uid}')
    try:
        info = path.lstat()
    except FileNotFoundError:
        if supplied:
            raise
        # A non-login shell or minimal Debian container may have no logind.
        # Keep the native host and maintenance on the same per-user path.
        path = Path(f'/tmp/augmentor-browser-{uid}')
        path.mkdir(mode=0o700, exist_ok=True)
        info = path.lstat()
    if (path.resolve() != path or not stat.S_ISDIR(info.st_mode)
            or info.st_uid != uid or info.st_mode & 0o077):
        raise RuntimeError('Browser maintenance requires a private runtime directory.')
    return path


def browser_processes(root):
    scripts = {os.fsencode(root/'apps/browser'/name) for name in
               ('native-host.mjs', 'pi-bridge.mjs', 'codex-bridge.mjs', 'pipe.mjs')}
    result = []
    for path in Path('/proc').iterdir():
        if not path.name.isdigit():
            continue
        try:
            if path.stat().st_uid != os.getuid():
                continue
            args = (path/'cmdline').read_bytes().split(b'\0')
            if len(args) > 1 and args[1] in scripts:
                result.append(int(path.name))
        except (FileNotFoundError, ProcessLookupError):
            pass
    return result


def selected_release():
    """Only include a private staged release matching its deployment receipt."""
    data = Path(os.environ.get('XDG_DATA_HOME', Path.home()/'.local/share'))/'augmentor'
    pointer = data/'desktop.json'
    if not pointer.exists():
        return None
    selected = json.loads(pointer.read_text())
    root = Path(selected['root'])
    if root.parent != data/'releases' or root.resolve()!=root:
        return None
    for part in (pointer, root, root/'desktop-release.json'):
        if not part.exists():
            return None
        info = part.lstat()
        if info.st_uid!=os.getuid() or info.st_mode & 0o022 or part.resolve()!=part:
            raise RuntimeError('Untrusted staged Browser selection.')
    receipt = json.loads((root/'desktop-release.json').read_text())['deployment']
    if any(selected.get(k)!=receipt.get(k) for k in ('root','version','artifactSha256')):
        raise RuntimeError('Browser selection changed during maintenance.')
    return root


@contextmanager
def drain_browser(root, timeout=18):
    """Refuse on active work. A successful prepare fences reconnects for this release only."""
    import fcntl
    root = Path(root).resolve()
    directory = runtime()
    staged = selected_release()
    roots = [root] if staged is None or staged==root else [root, staged]
    releases = [dict(root=str(item), version=json.loads(
        (item/'release/product.json').read_text())['version']) for item in roots]
    marker = directory/'augmentor-browser-maintenance.json'
    with os.fdopen(os.open(
            directory/'augmentor-browser-maintenance.lock',
            os.O_CREAT | os.O_RDWR | os.O_NOFOLLOW, 0o600), 'r+b') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        token = secrets.token_hex(24)
        with tempfile.NamedTemporaryFile(dir=directory, mode='w', delete=False) as f:
            json.dump(dict(token=token, **releases[0], releases=releases,
                           expires=int(time.time()*1000)+300000), f)
        os.replace(f.name, marker)
        try:
            end = time.monotonic() + timeout
            while any(browser_processes(item) for item in roots):
                if time.monotonic() >= end:
                    raise RuntimeError('Browser is busy or predates automatic maintenance. '
                                       'Finish active work and disconnect Augmentor before retrying.')
                time.sleep(.1)
            yield
        except BaseException:
            marker.unlink(missing_ok=True)
            raise
