#!/usr/bin/env python3
# Copyright © 2026 Manolo Remiddi · SPDX-License-Identifier: LicenseRef-Augmentor-MIT-Resale-1.0
"""One private Pi owner. Reuse the interpreter, never the authenticated pipe."""
import os
from pathlib import Path
import sys

LIMIT = 1024 * 1024


def exchange(endpoint, frame, factory):
    connection = factory()
    try:
        connection.settimeout(5)
        try:
            connection.connect(endpoint)
        except FileNotFoundError:
            # Only the relay itself may emit this pre-delivery marker.
            return b'!ENOENT\n'
        connection.sendall(frame)
        response = bytearray()
        while len(response) <= LIMIT:
            chunk = connection.recv(65536)
            if not chunk:
                break
            response.extend(chunk)
            if b'\n' in chunk:
                if (len(response) <= LIMIT and response.startswith(b'{')
                        and response.find(b'\n') == len(response) - 1):
                    return bytes(response)
                break
        raise ValueError('Invalid memory response.')
    finally:
        connection.close()


def serve(endpoint, source, sink, factory):
    while True:
        frame = source.readline(LIMIT + 1)
        if not frame:
            return
        if len(frame) > LIMIT or not frame.endswith(b'\n'):
            raise ValueError('Invalid memory request.')
        sink.write(exchange(endpoint, frame, factory))
        sink.flush()
        del frame


if __name__ == '__main__':
    if sys.platform != 'win32' or len(sys.argv) != 2 or Path(sys.argv[1]).name != 'dual-memory.sock':
        raise SystemExit(2)
    import msvcrt
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    from platform_adapters.windows_pipe import PipeSocket
    for stream in (sys.stdin, sys.stdout):
        msvcrt.setmode(stream.fileno(), os.O_BINARY)
    try:
        serve(sys.argv[1], sys.stdin.buffer, sys.stdout.buffer, PipeSocket)
    except Exception:
        # Never disclose a payload, endpoint, or exception over the protocol.
        raise SystemExit(1)
