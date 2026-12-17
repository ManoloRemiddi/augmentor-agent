# Copyright © 2026 Manolo Remiddi · SPDX-License-Identifier: LicenseRef-Augmentor-MIT-Resale-1.0
from .instances import scoped_path, current_name
import json
import re
import os
from pathlib import Path
import tempfile
import stat
import sys

DEFAULTS = {'expand_thinking': True, 'ui_scale': 100, 'resonant_voice': True, 'voice_mode': 'manual', 'voice_pause_ms': 800, 'theme': 'dark', 'hue': 190, 'brightness': 0, 'accent_hue': 160,
            'accent_brightness': 0, 'saturation': 48, 'opacity': 85, 'animation': True, 'effect': 'plasma', 'background': 'none', 'background_image': '', 'skin_name': 'Custom', 'custom_skins': [], 'flares': True, 'pinned': True, 'placement': {}, 'harness':'ah','format_colours':{}}


def bundled_dsh_default(root, platform):
    # Source, workspace and unbundled installations retain their own setup.
    helper = {'linux': 'setup-linux.py', 'win32': 'setup-windows.py', 'darwin': 'setup-macos.py'}.get(platform)
    if not helper or os.environ.get('AUGMENTOR_AH_CONNECTION'):
        return False
    if not (root/'dsh/payload.json').is_file():
        return False
    return (root/'scripts'/helper).is_file()


def legacy_dsh_configured():
    """Recognize a saved connection from before Desktop defaulted to AH."""
    if os.environ.get('AUGMENTOR_AH_CONNECTION'):
        return False
    from . import platform_runtime  # Registers the packaged services path.
    from dsh.setup import configuration, endpoint
    from platform_adapters.private_files import read_json
    try:
        path = configuration()
        if not path.is_absolute() or not stat.S_ISREG(path.lstat().st_mode) or path.resolve() != path:
            return False
        record = read_json(path)
        dsh = record.get('dsh') if isinstance(record,dict) else None
        if not isinstance(dsh,dict) or not re.fullmatch(r'0[.]2[.](?:[0-9]|1[0-3])',str(dsh.get('version'))):
            return False
        home = dsh.get('home')
        url = dsh.get('endpoint')
        return (isinstance(home,str) and Path(home).is_absolute() and
                isinstance(url,str) and bool(endpoint(url)))
    except (OSError,ValueError,RuntimeError,RecursionError):
        return False


class Preferences:
    def __init__(self, persistent=True):
        self.path = Path(os.environ.get('AUGMENTOR_PI_CONFIG', Path(os.environ.get('XDG_CONFIG_HOME', Path.home() / '.config')) / 'augmentor-pi')) / 'appearance.json'
        base_path = self.path
        self.path = scoped_path(self.path)
        fresh_secondary = current_name() != "main" and not self.path.exists()
        self.persistent = persistent
        from copy import deepcopy
        self.values = deepcopy(DEFAULTS)
        if persistent:
            selected = False
            try:
                data = json.loads((base_path if fresh_secondary else self.path).read_text())
                if not isinstance(data,dict):raise ValueError('Invalid appearance settings')
                selected = data.get('harness') in ('ah','pi','dsh','codex','opencode')
                for key, default in DEFAULTS.items():
                    value = data.get(key, default)
                    if type(value) is type(default):
                        self.values[key] = value
            except (OSError, ValueError, TypeError):
                pass
            fresh = not os.path.lexists(base_path if fresh_secondary else self.path)
            if not selected and (legacy_dsh_configured() or
                    fresh and bundled_dsh_default(Path(__file__).resolve().parents[3], sys.platform)):
                self.values['harness']='dsh'
        if fresh_secondary:
            self.values["placement"] = {}
        from .ui_scale import normalize
        self.values['ui_scale'] = normalize(self.values['ui_scale'])
        for key, lo, hi in [('hue',0,359),('accent_hue',0,359),('brightness',-15,15),('accent_brightness',-15,15),('saturation',0,100),('opacity',35,100)]:
            self.values[key] = max(lo, min(hi, self.values[key]))
        self.values['format_colours']={k:v for k,v in self.values['format_colours'].items() if isinstance(v,str) and re.fullmatch(r'#[0-9a-fA-F]{6}',v)}
        from .skins import validate_skin
        skins=[]
        for entry in self.values['custom_skins'][:100]:
            try:skins.append(validate_skin(entry))
            except (ValueError, TypeError):pass
        self.values['custom_skins']=skins
        if self.values['effect'] not in ('plasma','butterflies','butterflies-large','none'):self.values['effect']='plasma'
        if self.values['background'] not in ('none','blossom-lake','uploaded'):self.values['background']='none'
        if self.values['background']=='uploaded':
            from .backgrounds import decode_background
            try:decode_background(self.values['background_image'])
            except ValueError:self.values['background']='none';self.values['background_image']=''
        else:self.values['background_image']=''
        if self.values['voice_mode'] not in ('manual','hands-free'):self.values['voice_mode']='manual'
        self.values['voice_pause_ms']=max(400,min(2000,self.values['voice_pause_ms']))
        self.retired_harness = self.values['harness'] == 'opencode'
        if self.values['harness'] not in ('pi','ah','dsh','codex'):self.values['harness']='ah'
        if self.values['theme'] not in ('light', 'dark'):
            self.values['theme'] = 'dark'
        # Persist the first clone now, even if the user never opens Settings.
        # Future primary changes must not become secondary defaults.
        if fresh_secondary and persistent:self.save()

        from .agent_entries import get
        if (get() or {}).get('preset'):self.values['harness']='dsh'

    def save(self):
        if not self.persistent:
            return
        self.path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
        with tempfile.NamedTemporaryFile(mode='w', dir=self.path.parent, delete=False) as f:
            json.dump(self.values, f)
            temp = f.name
        os.replace(temp, self.path)
