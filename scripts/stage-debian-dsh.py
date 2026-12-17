#!/usr/bin/env python3
# Copyright © 2026 Manolo Remiddi · SPDX-License-Identifier: LicenseRef-Augmentor-MIT-Resale-1.0
"""Build a closed Debian DSH graph and verify the exact native payload."""
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]


def stage(app):
    node = app/'node/bin/node'
    target = app/'dsh'
    subprocess.run([sys.executable, ROOT/'scripts/stage-dsh.py', '--node', node,
                    '--out', target], check=True)
    modules = target/'node_modules'
    # Remove foreign prebuilds without removing any copyright notices.
    for pattern in ('node-pty/prebuilds/*/*.node', 'node-pty/prebuilds/*/spawn-helper',
                    'node-pty/**/OpenConsole.exe', 'node-pty/**/conpty.dll',
                    'pnpm/**/fastlist-*.exe', 'pnpm/**/reflink-*/*.node',
                    '@deepseek-ai/node-addon-system-linux-x64/bin/musl/system.node',
                    '@koromix/koffi-linux-x64/musl_x64/koffi.node'):
        for path in modules.glob(pattern):
            if path.relative_to(modules).as_posix() != 'node-pty/prebuilds/linux-x64/pty.node':
                path.unlink()
    shutil.copytree(target/'licenses',app/'licenses/dsh')
    subprocess.run([node,ROOT/'scripts/dsh-payload-proof.mjs',target],check=True,timeout=90)


def inventory(app):
    expected = json.loads((ROOT/'release/dsh/debian-amd64.json').read_bytes())
    dependencies = json.loads((app/'licenses/dsh/npm-components.json').read_bytes())['components']
    result = {}
    for path, entry in expected.items():
        binary = app/'dsh'/path
        if binary.is_symlink() or hashlib.sha256(binary.read_bytes()).hexdigest()!=entry['sha256']:
            raise ValueError('Unreviewed bundled DSH binary: '+path)
        if not any(d['name']==entry['component'] and d['version']==entry['version']
                   and path.startswith(d['path']+'/') and d['notices'] for d in dependencies):
            raise ValueError('Missing DSH binary provenance: '+path)
        relative = 'dsh/'+path
        result[relative] = dict(entry,path=relative,notices=['dsh/npm-components.json'])
    return result
