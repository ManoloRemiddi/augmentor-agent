# Copyright © 2026 Manolo Remiddi · SPDX-License-Identifier: LicenseRef-Augmentor-MIT-Resale-1.0
"""Compare durable writes on the two hosted runner volumes, without changing policy."""
import ctypes
import os
from pathlib import Path
import sqlite3
import tempfile
import time


def measure(parent, count=60):
    samples = []
    with tempfile.TemporaryDirectory(dir=parent) as scratch:
        root = Path(scratch)
        db = sqlite3.connect(root / 'leases.sqlite3')
        try:
            db.execute('PRAGMA synchronous=FULL')
            db.execute('CREATE TABLE leases (id INTEGER PRIMARY KEY, closed INTEGER)')
            for index in range(count):
                start = time.monotonic_ns()
                with db:
                    db.execute('INSERT INTO leases VALUES (?, 0)', (index,))
                with db:
                    db.execute('UPDATE leases SET closed=1 WHERE id=?', (index,))
                with (root / 'staging').open('wb') as stream:
                    stream.write(b'synthetic record')
                    stream.flush()
                    os.fsync(stream.fileno())
                os.replace(root / 'staging', root / 'record')
                samples.append((time.monotonic_ns() - start) / 1e6)
            if db.execute('SELECT sum(closed) FROM leases').fetchone() != (count,):
                raise RuntimeError('Missing durable updates')
        finally:
            db.close()
    samples.sort()
    return dict(count=count, median_ms=round(samples[count // 2], 2), max_ms=round(samples[-1], 2))


if __name__ == '__main__':
    for key in ('TEMP', 'RUNNER_TEMP'):
        parent = Path(os.environ[key]).resolve(strict=True)
        if ctypes.windll.kernel32.GetDriveTypeW(parent.anchor) != 3:
            raise RuntimeError('Expected fixed storage')
        print(key, parent.drive, measure(parent), flush=True)
