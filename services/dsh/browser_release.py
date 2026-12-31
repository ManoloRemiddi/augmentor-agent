# Copyright © 2026 Manolo Remiddi · SPDX-License-Identifier: LicenseRef-Augmentor-MIT-Resale-1.0
"""Select the bundled browser plugin on managed upgrades without editing the old profile."""
import hashlib
import json
from pathlib import Path
import tempfile

from platform_adapters.paths import private_directory
from platform_adapters.private_files import require_directory, atomic_json


def browser_overlay(root, state):
    """Call before launching an owned, stopped host. Downgrade needs no reverse write."""
    from dsh.setup import bind_windows_browser, digest
    root, state = Path(root), Path(state)
    require_directory(state)
    profile = state/'home/profiles/web'
    installed = profile/'augmentor-product'
    receipt = installed/'ownership.json'
    if not receipt.exists():
        return []  # bootstrap has not installed the integration yet
    if receipt.is_symlink() or installed.is_symlink():
        raise ValueError('Browser ownership must not be redirected.')
    old = json.loads(receipt.read_bytes())
    source = root/'apps/browser/plugin'
    package = (source/'package.json').read_bytes()
    version = json.loads((root/'release/product.json').read_bytes())['version']
    if json.loads(package)['version'] != version:
        raise ValueError('The browser plugin and application releases differ.')
    if old.get('version') == version:
        return []
    files = old.get('files',{})
    if set(files) != {'browser/dist/index.js','browser/package.json'}:
        raise ValueError('Unknown browser installation. Reconnect it before changing releases.')
    for name, checksum in files.items():
        path = installed/name
        if not path.is_file() or path.resolve()!=path or digest(path)!=checksum:
            raise ValueError('Browser integration files changed. Your edits have been preserved.')
    entry = old.get('patchEntry','')
    patch = (profile/'cordis.patch.yml').read_text(encoding='utf-8')
    if not entry.startswith('- insert: ') or patch.count(entry)!=1:
        raise ValueError('The browser connection changed. Review it before upgrading.')
    original = [row for row in json.loads(entry[len('- insert: '):])
                if row.get('id')=='augmentor-product-browser']
    if (len(original)!=1 or original[0].get('name')!=str(installed/'browser/dist/index.js')
            or patch.count('augmentor-product-browser')!=1):
        raise ValueError('A custom browser connection was preserved. Reconnect it explicitly.')
    # Bind the same reviewed ESM imports on both platforms. No symlink, junction,
    # package manager, or user profile edits are needed to follow a new release.
    releases = private_directory(state/'browser-releases')
    require_directory(releases)
    with tempfile.TemporaryDirectory(dir=releases) as work:
        staging = private_directory(Path(work)/'component')
        bundle = staging/'dist/index.js'
        bundle.parent.mkdir(mode=0o700)
        bundle.write_bytes((source/'dist/index.js').read_bytes())
        bind_windows_browser(bundle,root/'dsh/node_modules',root/'node_modules')
        binary = bundle.read_bytes()
        destination = releases/hashlib.sha256(package+b'\0'+binary).hexdigest()
        if not destination.exists():
            (staging/'package.json').write_bytes(package)
            staging.rename(destination)
        require_directory(destination)
        if (any((destination/name).resolve()!=destination/name for name in ('package.json','dist/index.js'))
                or (destination/'package.json').read_bytes()!=package
                or (destination/'dist/index.js').read_bytes()!=binary):
            raise ValueError('The staged browser component changed. Repair the installation.')
    overlay = destination/'launch.json'
    replacement = dict(original[0],id='augmentor-current-browser',name=str(destination/'dist/index.js'))
    patches = [{'id':'augmentor-product-browser','disabled':True},{'insert':[replacement]}]
    if 'agent-presets' not in patch:
        patches.extend(preset_overlay(state/'home', destination, old))
    atomic_json(overlay, patches)
    return ['--patch',str(overlay)]


def preset_overlay(home, destination, receipt):
    """Use current bundled defaults ahead of unchanged legacy presets, only for this launch."""
    from dsh.setup import PRESETS, VERSION, digest, personal_agent_entries
    owned = receipt.get('presets', {})
    roles = []
    for surface, name in PRESETS.items():
        folder = home/'.agent-presets'/name
        files = owned.get(name, {})
        if all((folder/f).is_file() and (folder/f).resolve() == folder/f
               and digest(folder/f) == files.get(f) for f in ('preset.yml', 'agent.cordis.yml')):
            roles.append((surface, name))
    if not roles:
        return []
    # Keep separate directories so a later customization cannot be shadowed
    # by an earlier launch. Never modify the saved files or ownership receipt.
    root = private_directory(destination/('defaults-'+'-'.join(surface for surface, _ in roles)))
    require_directory(root)
    if any(p.name not in dict(roles).values() for p in root.iterdir()):
        raise ValueError('Unexpected managed preset. Review the installation.')
    for surface, name in roles:
        folder = private_directory(root/name)
        require_directory(folder)
        atomic_json(folder/'preset.yml', {'name':'Augmentor '+surface.title(),
                    'description':'Augmentor product integration '+VERSION})
        atomic_json(folder/'agent.cordis.yml', personal_agent_entries())
    return [{'id':'agent-presets','config':{'default':'standard','roots':[{'path':str(root),'trust':'user'}]}}]
