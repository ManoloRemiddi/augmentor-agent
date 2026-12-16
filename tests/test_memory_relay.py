# Copyright © 2026 Manolo Remiddi · SPDX-License-Identifier: LicenseRef-Augmentor-MIT-Resale-1.0
from io import BytesIO
from pathlib import Path
import runpy
import unittest

relay = runpy.run_path(str(Path(__file__).resolve().parents[1]/'services/platform_adapters/memory_relay.py'))


class Pipe:
    def __init__(self, chunks=(), fail=None):
        self.chunks = iter(chunks)
        self.fail = fail
        self.sent = []
        self.closed = False

    def settimeout(self, value):
        self.timeout = value

    def connect(self, endpoint):
        if self.fail:
            raise self.fail
        self.endpoint = endpoint

    def sendall(self, frame):
        self.sent.append(frame)

    def recv(self, size):
        return next(self.chunks, b'')

    def close(self):
        self.closed = True


class RelayTests(unittest.TestCase):
    def test_connections_are_private_and_not_reused(self):
        a = Pipe([b'{"id":', b'1}\n'])
        b = Pipe([b'{"id":2}\n'])
        pipes = iter([a, b])
        out = BytesIO()
        relay['serve']('fixture', BytesIO(b'one\ntwo\n'), out, lambda: next(pipes))
        self.assertEqual(out.getvalue(), b'{"id":1}\n{"id":2}\n')
        self.assertEqual((a.sent, b.sent), ([b'one\n'], [b'two\n']))
        self.assertTrue(a.closed and b.closed)

    def test_retry_signal_only_before_delivery(self):
        missing = Pipe(fail=FileNotFoundError())
        self.assertEqual(relay['exchange']('fixture', b'x\n', lambda: missing), b'!ENOENT\n')
        self.assertFalse(missing.sent)
        denied = Pipe(fail=PermissionError())
        with self.assertRaises(PermissionError):
            relay['exchange']('fixture', b'x\n', lambda: denied)
        self.assertFalse(denied.sent)
        for data in (b'', b'!ENOENT\n', b'{}\n{}\n', b'partial', b'{' + b'x'*1048576 + b'\n'):
            pipe = Pipe([data])
            with self.assertRaises(ValueError):
                relay['exchange']('fixture', b'once\n', lambda: pipe)
            self.assertEqual(pipe.sent, [b'once\n'])
            self.assertTrue(pipe.closed)
