# Copyright © 2026 Manolo Remiddi · SPDX-License-Identifier: LicenseRef-Augmentor-MIT-Resale-1.0
"""Load the actual Remote entry point without changing the test process's Qt classes."""
import os
from pathlib import Path
import subprocess
import sys
import unittest


class RemoteStartupTests(unittest.TestCase):
    def test_adapter_can_import_desktop_helpers(self):
        root = Path(__file__).resolve().parents[1]
        subprocess.run(
            [sys.executable, "-B", "-c", """
import runpy
runner = runpy.run_path('apps/mobile/native_runner.py')
assert runner['desktop'].Window is runner['TouchWindow']
assert runner['touch'].TouchLayout
"""],
            cwd=root,
            env={**os.environ, "AUGMENTOR_REMOTE_DESKTOP_ROOT": str(root)},
            check=True,
            timeout=30,
        )
