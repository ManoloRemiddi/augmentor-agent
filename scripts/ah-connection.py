#!/usr/bin/env python3
# Copyright © 2026 Manolo Remiddi · SPDX-License-Identifier: LicenseRef-Augmentor-MIT-Resale-1.0
"""Non-secret installed Harness connection metadata for the Browser bridge."""
import json
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'apps/native'))
from augmentor_linux.ah_connection import selection, ensure_running

try:
    if sys.argv[1:]==['--stop-packaged'] and sys.platform in ('linux','darwin'):
        from augmentor_linux.packaged_ah import stop
        try:print(json.dumps({'stopped':stop()}))
        except Exception as error:
            print('Could not close the packaged Harness. '+str(error),file=sys.stderr)
            raise SystemExit(1)
        raise SystemExit(0)
    value = selection()
    if '--start' in sys.argv:
        ensure_running(value)
    value.pop('start', None)
    print(json.dumps(value))
except Exception:
    print('Connect Augmentor Harness by installing/opening its normal launcher, then reconnect. No alternate Pi profile was created.', file=sys.stderr)
    raise SystemExit(1)
