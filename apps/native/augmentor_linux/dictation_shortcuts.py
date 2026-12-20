# Copyright © 2026 Manolo Remiddi · SPDX-License-Identifier: LicenseRef-Augmentor-MIT-Resale-1.0
"""Read-only checks for common macOS dictation shortcut collisions."""
import json
import os
from pathlib import Path
import plistlib
import subprocess
import sys
import time
from functools import lru_cache


# CGEvent flags used by AppleSymbolicHotKeys. Qt portable Meta is Control on Mac.
_MODIFIERS = {'ctrl': 1 << 18, 'control': 1 << 18, 'shift': 1 << 17,
              'alt': 1 << 19, 'option': 1 << 19, 'cmd': 1 << 20, 'command': 1 << 20}


def space_mask(shortcut, *, qt=False):
    if not isinstance(shortcut, str):
        return None
    parts = shortcut.lower().split('+')
    if len(parts) < 2 or parts[-1] != 'space':
        return None
    mask = 0
    for part in parts[:-1]:
        if qt:
            part = {'meta': 'ctrl', 'ctrl': 'cmd'}.get(part, part)
        if part not in _MODIFIERS:
            return None
        mask |= _MODIFIERS[part]
    return mask


@lru_cache(maxsize=1)
def _system_keys(interval):
    # Settings polls every two seconds. Avoid spawning a process on every poll.
    try:
        raw = subprocess.check_output(
            ['/usr/bin/defaults', 'export', 'com.apple.symbolichotkeys', '-'],
            timeout=2, stderr=subprocess.DEVNULL)
        keys = plistlib.loads(raw).get('AppleSymbolicHotKeys')
        return keys if isinstance(keys, dict) else {}
    except (OSError, ValueError, AttributeError, plistlib.InvalidFileException, subprocess.SubprocessError):
        return {}


def shortcut_warning(shortcut):
    if sys.platform != 'darwin':
        return ''
    mask = space_mask(shortcut)
    if mask is None:
        return ''
    for key, entry in _system_keys(int(time.monotonic() // 15)).items():
        if not isinstance(entry, dict) or not entry.get('enabled'):
            continue
        value = entry.get('value')
        params = value.get('parameters') if isinstance(value, dict) else None
        if isinstance(params, list) and params[1:] == [49, mask]:
            pane = 'Keyboard → Keyboard Shortcuts'
            if key in ('60', '61'):
                pane += ' → Input Sources'
            return f'macOS also uses {shortcut}. Choose another shortcut or review System Settings → {pane}.'
    config = Path(os.environ.get('XDG_CONFIG_HOME') or Path.home()/'Library/Application Support/Augmentor/config')
    for file in ('shortcut.json', 'shortcut.secondary.json'):
        try:
            binding = json.loads((config/'augmentor'/file).read_bytes())['sequence']
        except (OSError, ValueError, KeyError, TypeError):
            continue
        if space_mask(binding, qt=True) == mask:
            return f'{shortcut} also opens an Augmentor window. Change one of the shortcuts.'
    return ''
