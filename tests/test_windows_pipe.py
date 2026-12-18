# Copyright © 2026 Manolo Remiddi · SPDX-License-Identifier: LicenseRef-Augmentor-MIT-Resale-1.0
"""Real Windows pipe transport; no API mocks stand in for kernel behavior."""
import json
import os
from pathlib import Path
import socketserver
import subprocess
import sys
import tempfile
import threading
import time
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'services'))


@unittest.skipUnless(sys.platform == 'win32', 'requires native Windows named pipes')
class WindowsPipeTests(unittest.TestCase):
    def test_separate_process_peer_identity_and_close_wakes_reader(self):
        from platform_adapters.windows_pipe import PipeSocket, PipeListener
        with tempfile.TemporaryDirectory() as temporary:
            endpoint = Path(temporary)/'companion.sock'
            listener = PipeListener(endpoint)
            child = subprocess.Popen([sys.executable, '-Xutf8', '-c',
                'import sys;sys.path.insert(0,sys.argv[1]);'
                'from platform_adapters.windows_pipe import PipeSocket;'
                'c=PipeSocket();c.settimeout(10);c.connect(sys.argv[2]);'
                'c.sendall(b"child");assert c.recv(16)==b"parent";c.close()',
                str(Path(__file__).resolve().parents[1]/'services'), str(endpoint)])
            try:
                server, _ = listener.accept(10)
                with server:
                    server.settimeout(10)
                    self.assertEqual(server.verify_peer(), child.pid)
                    self.assertEqual(server.recv(16), b'child')
                    server.sendall(b'parent')
                self.assertEqual(child.wait(timeout=10), 0)
                with PipeSocket() as client:
                    client.settimeout(5); client.connect(endpoint)
                    self.assertEqual(client.verify_peer(), os.getpid())
                    server, _ = listener.accept(5)
                    result = []
                    reader = threading.Thread(target=lambda: result.append(server.recv(16)))
                    reader.start()
                    time.sleep(.1)
                    server.close()
                    reader.join(timeout=3)
                    self.assertFalse(reader.is_alive())
                    self.assertEqual(result, [b''])
            finally:
                if child.poll() is None:
                    child.kill(); child.wait(timeout=5)
                listener.close()

    def test_framing_large_unicode_response_and_repeated_connections(self):
        from platform_adapters.windows_pipe import PipeSocket, ThreadingPipeServer
        class Handler(socketserver.StreamRequestHandler):
            def handle(self):
                self.connection.settimeout(3)
                self.connection.verify_peer()
                line = self.rfile.readline(1024*1024)
                if not line:
                    return
                request = json.loads(line)
                self.wfile.write((json.dumps({'id': request['id'], 'result': 'café 日本語 '*20000})+'\n').encode())
        with tempfile.TemporaryDirectory() as temporary:
            endpoint = Path(temporary)/'companion.sock'
            with ThreadingPipeServer(endpoint, Handler) as server:
                worker = threading.Thread(target=server.serve_forever)
                worker.start()
                try:
                    for _ in range(5):
                        with PipeSocket() as probe:
                            probe.settimeout(1); probe.connect(endpoint)
                    for index in range(3):
                        with PipeSocket() as connection:
                            connection.settimeout(5); connection.connect(endpoint)
                            connection.sendall(json.dumps({'id': index}).encode()+b'\n')
                            with connection.makefile('rb') as reader:
                                result = json.loads(reader.readline(1024*1024))
                            self.assertEqual(result, {'id': index, 'result': 'café 日本語 '*20000})
                finally:
                    server.shutdown(); worker.join(timeout=5)
                    self.assertFalse(worker.is_alive())

    def test_probe_closes_before_connect_without_losing_either_neighbor(self):
        from unittest.mock import patch
        from platform_adapters import windows_pipe as pipe
        import pywintypes
        connect = pipe.win32pipe.ConnectNamedPipe
        with tempfile.TemporaryDirectory() as temporary:
            endpoint = Path(temporary)/'companion.sock'
            listener = pipe.PipeListener(endpoint)
            def close_before_connect(handle, pending):
                # Only control ordering. The client, disconnect, and server
                # completion all use the real kernel, including ERROR_NO_DATA.
                with pipe.PipeSocket() as probe:
                    probe.settimeout(2)
                    probe.connect(endpoint)
                return connect(handle, pending)
            try:
                with pipe.PipeSocket() as first:
                    first.settimeout(2)
                    first.connect(endpoint)
                    with patch.object(pipe.win32pipe, 'ConnectNamedPipe', close_before_connect):
                        server, _ = listener.accept(2)
                    with server:
                        self.assertEqual(listener.status, pipe.ERROR_NO_DATA)
                        server.settimeout(2)
                        first.sendall(b'first')
                        self.assertEqual(server.recv(5), b'first')
                        server.sendall(b'ok')
                        self.assertEqual(first.recv(2), b'ok')
                with self.assertRaises(pywintypes.error):
                    pipe.PipeListener(endpoint)
                with self.assertRaises(ConnectionAbortedError):
                    listener.accept(2)
                with pipe.PipeSocket() as last:
                    last.settimeout(2)
                    last.connect(endpoint)
                    server, _ = listener.accept(2)
                    with server:
                        self.assertEqual(server.verify_peer(), os.getpid())
                        server.sendall(b'next')
                        self.assertEqual(last.recv(4), b'next')
            finally:
                listener.close()

    def test_simulated_broken_pipe_at_pending_completion_rearms_listener(self):
        from unittest.mock import patch
        from platform_adapters import windows_pipe as pipe
        import pywintypes
        complete = pipe.win32file.GetOverlappedResult
        def broken(*args):
            complete(*args)  # Drain the real operation before injecting the error.
            raise pywintypes.error(pipe.ERROR_BROKEN_PIPE, 'GetOverlappedResult', 'disconnected')
        with tempfile.TemporaryDirectory() as temporary:
            endpoint = Path(temporary)/'companion.sock'
            listener = pipe.PipeListener(endpoint)
            try:
                with pipe.PipeSocket() as client:
                    client.settimeout(2)
                    client.connect(endpoint)
                    with patch.object(pipe.win32file, 'GetOverlappedResult', broken):
                        with self.assertRaises(ConnectionAbortedError):
                            listener.accept(2)
                with pipe.PipeSocket() as client:
                    client.settimeout(2)
                    client.connect(endpoint)
                    server, _ = listener.accept(2)
                    server.close()
            finally:
                listener.close()

    def test_existing_pipe_name_is_not_taken_over(self):
        from platform_adapters.windows_pipe import PipeListener
        import pywintypes
        with tempfile.TemporaryDirectory() as temporary:
            endpoint = Path(temporary)/'companion.sock'
            owner = PipeListener(endpoint)
            try:
                with self.assertRaises(pywintypes.error):
                    PipeListener(endpoint)
            finally:
                owner.close()
            replacement = PipeListener(endpoint)
            replacement.close()

    def test_read_timeout_cancels_io_and_server_can_continue(self):
        from platform_adapters.windows_pipe import PipeSocket, PipeListener
        with tempfile.TemporaryDirectory() as temporary:
            endpoint = Path(temporary)/'companion.sock'
            listener = PipeListener(endpoint)
            with PipeSocket() as client:
                try:
                    client.settimeout(.05); client.connect(endpoint)
                    server, _ = listener.accept(1)
                    try:
                        with self.assertRaises(TimeoutError):
                            client.recv(100)
                        server.sendall(b'after-timeout\n')
                        self.assertEqual(client.recv(100), b'after-timeout\n')
                    finally:
                        server.close()
                finally:
                    listener.close()


if __name__ == '__main__':
    unittest.main()
