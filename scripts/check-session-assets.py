#!/usr/bin/env python3
# Copyright © 2026 Manolo Remiddi · SPDX-License-Identifier: LicenseRef-Augmentor-MIT-Resale-1.0
"""Reject an incomplete chat deployment before it is sealed or selected."""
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


if __name__ == '__main__':
    check_session_assets(sys.argv[1])
