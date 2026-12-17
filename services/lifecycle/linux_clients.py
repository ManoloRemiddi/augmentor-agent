# Copyright © 2026 Manolo Remiddi · SPDX-License-Identifier: LicenseRef-Augmentor-MIT-Resale-1.0
"""Cold, reversible alignment of installed Linux clients under the exclusive launch gate."""
import base64
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import stat
import subprocess
import tempfile

from dsh.product_binding import _binding, rebind_product, rebind_browser
from platform_adapters.private_files import replace_file

SCHEMA = 'augmentor-client-promotion/1'


def content(path):
    if not os.path.lexists(path):
        return None
    info = path.lstat()
    if (path.resolve()!=path or not stat.S_ISREG(info.st_mode) or info.st_uid!=os.getuid()
            or info.st_mode & 0o022 or info.st_nlink!=1):
        raise ValueError('Client file is linked or writable by another account. No replacement allowed.')
    return path.read_bytes()


def encode(raw):
    return None if raw is None else base64.b64encode(raw).decode('ascii')


def write(path, raw):
    if path.parent.resolve()!=path.parent:
        raise ValueError('Unexpected client destination.')
    if raw is None:
        path.unlink()
        return
    with tempfile.NamedTemporaryFile(dir=path.parent,delete=False) as f:
        f.write(raw)
        f.flush()
        os.fsync(f.fileno())
    replace_file(Path(f.name),path)


def edit(rows,path,new):
    old = content(path)
    if old!=new:
        rows.append(dict(path=str(path),before=encode(old),after=encode(new)))


def extension_files(root):
    directory = root/'apps/browser/extension'
    files = {p.relative_to(directory).as_posix():p.read_bytes() for p in directory.rglob('*') if p.is_file()}
    files['LICENSE.txt'] = (root/'LICENSE').read_bytes()
    files['vendor/LICENSE.marked.txt'] = (root/'licenses/upstream/marked-12.0.2.txt').read_bytes()
    return files


def extensions(rows,data,old,new):
    base = data/'browser'
    if not base.exists():
        return
    for target in base.iterdir():
        if not re.fullmatch(r'\d+\.\d+\.\d+',target.name) or not target.is_dir():
            continue
        if target.resolve()!=target:
            raise ValueError('Linked extension installation requires manual review.')
        if any(f.is_symlink() for f in target.rglob('*')):
            raise ValueError('A linked extension file was preserved.')
        actual = {f.relative_to(target).as_posix():content(f) for f in target.rglob('*') if f.is_file()}
        if 'manifest.json' not in actual:
            continue
        prior = extension_files(old)
        proposed = extension_files(new)
        if json.loads(actual['manifest.json']).get('key')!=json.loads(prior['manifest.json'])['key']:
            continue
        if actual==proposed:
            continue
        if actual!=prior:
            raise ValueError('The unpacked extension differs from the previous release. Custom files were preserved.')
        if not prior.keys() <= proposed.keys() or any(not (target/name).parent.is_dir() for name in proposed):
            raise ValueError('The browser file layout changed. Use the complete extension installer.')
        for name in sorted(proposed,key=lambda key:key=='manifest.json'):
            edit(rows,target/name,proposed[name])


def remote(rows,data,previous,root):
    config = Path(os.environ.get('XDG_CONFIG_HOME',Path.home()/'.config'))
    directory = config/'systemd/user/augmentor-mobile.service.d'
    pinned = directory/'16-release-remote.conf'
    override = directory/'90-augmentor-selected.conf'
    if not pinned.exists() and not override.exists():
        return False
    if not all((root/'apps/mobile'/f).is_file() for f in
               ('start.py','server.mjs','native_runner.py','build/app.js','build/third-party.txt')):
        raise ValueError('This selection has no matching Remote component.')
    if override.exists():
        raw = content(override).decode()
        expected = Path(previous['root'])/'apps/mobile/start.py'
    else:
        raw = content(pinned).decode()
        expected = data/'remote'/previous['sourceRef']/'selected.py'
    prefix = '[Service]\nExecStart=\nExecStart=/usr/bin/python3 -B '
    start = prefix+str(expected)
    if not raw.startswith(start) or not re.fullmatch(r'(?: "--origin" "https://[^"\s$%\\]+")+\n?',raw[len(start):]):
        raise ValueError('Custom Remote startup was preserved. Check the user service before updating.')
    replacement = str(root/'apps/mobile/start.py')
    if re.search(r'[\s"$%\\]',replacement):
        raise ValueError('Unsupported systemd release path.')
    edit(rows,override,(prefix+replacement+raw[len(start):]).encode())
    return True


def bindings(rows,data,previous,root):
    patch = Path(previous['dshHome'])/'profiles/web/cordis.patch.yml'
    raw = content(patch)
    if not raw:
        raise ValueError('No verified external DSH registration.')
    old = Path(previous['root'])
    product = 'adapters/dsh-product/index.mjs'
    prior = Path(_binding(raw.decode()).value)
    allowed = {old/product, Path('/usr/lib/augmentor')/product}
    if previous.get('releaseId'):
        allowed.add(data/'dsh-runtime'/previous['releaseId']/product)
    if prior not in allowed:
        raise ValueError('Custom DSH product binding was preserved.')
    result = rebind_product(raw,str(prior),str(root/product))
    plugin = Path(_binding(raw.decode(),'augmentor-product-browser').value)
    base = plugin.parents[1]
    managed = base==patch.parent/'augmentor-product/browser'
    if ((not managed and base.parent.parent not in (data/'dsh-compat', data/'client-upgrades/plugins')) or base.name!='browser' or
            plugin!=base/'dist/index.js' or base.resolve()!=base):
        raise ValueError('Custom browser binding was preserved.')
    for file in ('package.json','dist/index.js'):
        if content(base/file)!=(old/'apps/browser/plugin'/file).read_bytes():
            raise ValueError('Custom browser plugin files were preserved.')
    # Retain this external host’s SDK links rather than binding it to the bundled CLI.
    folder = data/'client-upgrades/plugins'
    folder.mkdir(mode=0o700,exist_ok=True)
    if folder.resolve()!=folder or folder.stat().st_uid!=os.getuid() or folder.stat().st_mode & 0o022:
        raise ValueError('Unsafe browser staging directory.')
    target = folder/root.name/'browser'
    if not target.exists():
        target.parent.mkdir(mode=0o700,exist_ok=True)
        if target.parent.resolve()!=target.parent:
            raise ValueError('Unexpected browser staging directory.')
        with tempfile.TemporaryDirectory(dir=target.parent) as temp:
            stage = Path(temp)/'browser'
            (stage/'dist').mkdir(parents=True,mode=0o700)
            for name in ('ws','@deepseek-ai/dsh-tools','@deepseek-ai/schemastery'):
                source = base/'node_modules'/name
                link = stage/'node_modules'/name
                link.parent.mkdir(parents=True,exist_ok=True)
                link.symlink_to(source.resolve(strict=True),target_is_directory=True)
            for name in ('package.json','dist/index.js'):
                shutil.copyfile(root/'apps/browser/plugin'/name,stage/name)
                (stage/name).chmod(0o600)
            stage.rename(target)
    if target.resolve()!=target:
        raise ValueError('Linked browser staging path.')
    for name in ('package.json','dist/index.js'):
        if content(target/name)!=(root/'apps/browser/plugin'/name).read_bytes():
            raise ValueError('Staged browser files changed.')
    for name in ('ws','@deepseek-ai/dsh-tools','@deepseek-ai/schemastery'):
        if (target/'node_modules'/name).resolve(strict=True)!=(base/'node_modules'/name).resolve(strict=True):
            raise ValueError('Staged browser dependencies changed.')
    edit(rows,patch,rebind_browser(result,str(plugin),str(target/'dist/index.js')))


def settle(record,forward):
    rows = record['rows']
    for row in rows:
        if encode(content(Path(row['path']))) not in (row['before'],row['after']):
            raise ValueError('A client file changed during maintenance. Its new contents were preserved.')
    for row in rows if forward else reversed(rows):
        path = Path(row['path'])
        target = row['after' if forward else 'before']
        current = encode(content(path))
        if current==target:
            continue
        if current!=row['before' if forward else 'after']:
            raise ValueError('Client changed before publication.')
        write(path,None if target is None else base64.b64decode(target,validate=True))
    if record['remote']:
        subprocess.run(['systemctl','--user','daemon-reload'],check=True,timeout=30)


def transition(data, previous, selected, *, rollback=False):
    """The caller holds the deployment and exclusive user launch leases."""
    root = Path(selected['root'])
    archive = data/'client-upgrades'
    archive.mkdir(mode=0o700,exist_ok=True)
    if archive.resolve()!=archive or archive.stat().st_mode & 0o077:
        raise ValueError('The client backup directory must be private.')
    # The earliest retained user deployments predate the inventory field.
    def identity(item):
        return item.get('artifactSha256') or 'legacy:'+hashlib.sha256(
            json.dumps(item, sort_keys=True).encode()).hexdigest()
    pair = [identity(previous), identity(selected)]
    if rollback:
        pair.reverse()
    key = hashlib.sha256(json.dumps(pair).encode()).hexdigest()
    receipt = archive/(key+'.json')
    if rollback:
        record = json.loads(content(receipt))
        if record['schema']!=SCHEMA or record['key']!=key:
            raise ValueError('Unrecognized rollback record.')
    else:
        rows = []
        extensions(rows,data,Path(previous['root']),root)
        reload = remote(rows,data,previous,root)
        if previous.get('dshService') and previous.get('dshHome'):
            bindings(rows,data,previous,root)
        edit(rows,data/'desktop.previous.json',content(data/'desktop.json'))
        edit(rows,data/'desktop.json',(json.dumps(selected,indent=2)+'\n').encode())
        record = dict(schema=SCHEMA,key=key,rows=rows,remote=reload)
        if receipt.exists() and json.loads(content(receipt))!=record:
            raise ValueError('A different backup exists for this release pair.')
        write(receipt,json.dumps(record).encode())
    fence = data/'dsh-preservation.json'
    if os.path.lexists(fence):
        raise ValueError('Unfinished maintenance needs recovery first.')
    write(fence,json.dumps(dict(schema=SCHEMA,key=key,rollback=rollback)).encode())
    try:
        settle(record,not rollback)
    except BaseException:
        settle(record,rollback)
        fence.unlink()
        raise
    fence.unlink()


def recover(data):
    fence = data/'dsh-preservation.json'
    pending = json.loads(content(fence))
    if (pending.get('schema')!=SCHEMA or not re.fullmatch('[a-f0-9]{64}',pending.get('key',''))
            or type(pending.get('rollback')) is not bool):
        raise ValueError('This maintenance record belongs to a different recovery process.')
    receipt = data/'client-upgrades'/(pending['key']+'.json')
    record = json.loads(content(receipt))
    if record.get('schema')!=SCHEMA or record.get('key')!=pending['key']:
        raise ValueError('Client recovery identity differs.')
    settle(record,pending['rollback'])
    fence.unlink()
