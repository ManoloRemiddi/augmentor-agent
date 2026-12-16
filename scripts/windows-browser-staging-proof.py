# Copyright © 2026 Manolo Remiddi · SPDX-License-Identifier: LicenseRef-Augmentor-MIT-Resale-1.0
"""Exercise real plugin installation with Windows RedirectionGuard in this process only."""
import ctypes
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import time
from unittest.mock import patch


class IdleHost:
    """Supply only the two pre-install inventory reads, with no external account."""

    def call(self, method):
        assert method == 'session.list'
        return {'items': []}

    def invoke(self, method):
        assert method == 'pluginInventory/list'
        return {'entries': []}


def main(root):
    if sys.platform != 'win32':
        raise RuntimeError('Run in the Windows payload Python.')
    sys.path.insert(0, str(root/'services'))
    from dsh import setup

    # ProcessRedirectionTrustPolicy, EnforceRedirectionTrust.
    flags = ctypes.c_ulong(1)
    if not ctypes.windll.kernel32.SetProcessMitigationPolicy(16, ctypes.byref(flags), 4):
        raise ctypes.WinError()
    with tempfile.TemporaryDirectory(prefix='Augmentor café # ') as directory:
        home = Path(directory)
        profile = home/'profiles/web'
        profile.mkdir(parents=True)
        os.environ['AUGMENTOR_SHARED_CONFIG'] = str(home/'config')
        cli = root/'dsh/node_modules/@deepseek-ai/dsh/lib/bin.js'
        family = setup.cli_family(cli)
        modules, packages = setup.modules_directory(cli)
        assert modules == root/'dsh/node_modules'
        for operation in ('install', 'reinstall'):
            manager = setup.Setup()
            manager.pending = dict(token='fixture', expires=time.monotonic()+60, home=directory,
                                   endpoint='fixture', configurationHash=None,
                                   patchHash=setup.digest(profile/'cordis.patch.yml'),
                                   existingPromptPlugin=None, cli=str(cli), dshVersion=family,
                                   modules=str(modules), packages=packages)
            with patch.object(setup, 'remote_client', return_value=IdleHost()):
                result = manager.install('fixture')
            plugin = profile/'augmentor-product/browser'
            assert result['installed'] and not (plugin/'node_modules').exists()
            url = json.dumps((plugin/'dist/index.js').as_uri())
            script = f'import * as plugin from {url}; if(typeof plugin.apply!=="function")process.exit(2)'
            subprocess.run([root/'node/node.exe', '--input-type=module', '-e', script],
                           check=True, timeout=30)
            print(operation, 'and bundled Browser plugin import passed')


if __name__ == '__main__':
    main(Path(sys.argv[1]).resolve(strict=True))
