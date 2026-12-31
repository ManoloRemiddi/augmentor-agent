#!/usr/bin/env python3
# Copyright © 2026 Manolo Remiddi · SPDX-License-Identifier: LicenseRef-Augmentor-MIT-Resale-1.0
"""Reject an incomplete chat deployment before it is sealed or selected."""
import hashlib
import json
from pathlib import Path
import stat
import sys


def check_session_assets(root):
    root = Path(root).resolve(strict=True)
    for name in ('config/agent-persona.md', 'config/browser-recovery.md', 'release/product.json'):
        path = root/name
        try:
            info = path.lstat()
            if (not stat.S_ISREG(info.st_mode) or info.st_nlink != 1
                    or path.resolve(strict=True) != path or info.st_size > 32768):
                raise ValueError('Unsafe or oversized asset.')
            text = path.read_text(encoding='utf-8')
            if not text.strip():
                raise ValueError('Empty session asset.')
            if name.endswith('.json'):
                metadata = json.loads(text)
                if not isinstance(metadata, dict) or not isinstance(metadata.get('version'), str) or not metadata['version'].strip():
                    raise ValueError('Missing product version.')
        except (OSError, ValueError) as error:
            raise ValueError(f'Cannot stage chat. Repair the missing or invalid {name} before publishing.') from error


# Update only after reviewing the public defaults. Never ship a local profile.
PUBLIC_CONFIG = {
    'agent-persona.md': '16e152338e024ed86c0ccff5e46fd9cc66fb64031166d8da25e2bf6d95e6870c',
    'browser-recovery.md': 'ff828e796c0760b9dff450c58e0f57280171e4cbb3195790a4b6d670224ef533',
    'models.local.example.json': '60afba5f4b4f59ffd492a8e9e94595c7fe4021716555c10e4ff3558086cc2981',
    'resources.example.json': 'aa0c8113cbdd219f70e69e1586f2ec2ea2c37554370ba1d4e08da93465207d7e',
}


def check_public_assets(root):
    root = Path(root)
    check_session_assets(root)
    config = root/'config'
    plugin = json.loads((root/'apps/browser/plugin/package.json').read_bytes())
    if plugin.get('author') != {'name': 'Manolo Remiddi'}:
        raise ValueError('Check the browser plugin author metadata for private contact details.')
    if config.is_symlink() or {p.name for p in config.iterdir()} != set(PUBLIC_CONFIG):
        raise ValueError('Unexpected public configuration contents.')
    for name, digest in PUBLIC_CONFIG.items():
        path = config/name
        if path.is_symlink() or not path.is_file() or hashlib.sha256(path.read_bytes()).hexdigest() != digest:
            raise ValueError(f'Unreviewed public configuration file {name}.')
    for name in ('adapters/dsh-execution/discovery.mjs', 'dist/contracts/src/tool-catalogue.js',
                 'dist/runtime/src/discovery.js'):
        path = root/name
        if path.is_symlink() or not path.is_file() or not path.stat().st_size:
            raise ValueError(f'Missing tool discovery module {name}.')


if __name__ == '__main__':
    check_session_assets(sys.argv[1])
