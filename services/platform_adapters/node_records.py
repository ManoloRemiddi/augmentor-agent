#!/usr/bin/env python3
# Copyright © 2026 Manolo Remiddi · SPDX-License-Identifier: LicenseRef-Augmentor-MIT-Resale-1.0
"""Isolated Windows private-record boundary for the authored Node Host."""
import json
import os
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))


LIMIT = 16*1024*1024


def perform(operation, path, raw):
    from platform_adapters.windows_identity import private_directory, private_file_descriptor
    from platform_adapters.private_files import atomic_json, read_json
    if operation == 'directory':
        private_directory(path)
    elif operation == 'create-directory':
        private_directory(path, exclusive=True)
    elif operation == 'verify':
        os.close(private_file_descriptor(path))
    elif operation == 'read':
        return json.dumps(read_json(path), ensure_ascii=True)
    elif operation == 'write':
        if len(raw) > LIMIT:
            raise ValueError('Private record exceeds its bound.')
        private_directory(Path(path).parent)
        atomic_json(path, json.loads(raw.decode('utf-8')))
    else:
        raise ValueError('Unknown private record operation.')
    return ''


def serve(source, sink):
    """Inherit only the owner's stdio pipes, with one request in flight."""
    expected = 1
    while True:
        header = source.readline(256*1024+1)
        if not header:
            return
        if not header.endswith(b'\n'):
            raise ValueError('Invalid header.')
        seq, operation, path = json.loads(header)
        body = source.readline(LIMIT+1)
        if (type(seq) is not int or seq != expected or not isinstance(path, str)
                or not body.endswith(b'\n') or (operation != 'write' and body != b'\n')):
            raise ValueError('Invalid frame.')
        try:
            result = perform(operation, path, body[:-1])
            if len(result) > 20*1024*1024:
                raise ValueError('Oversize result.')
            reply = f'{seq} ok {result}\n'
        except Exception:
            reply = f'{seq} error\n'
        sink.write(reply.encode('ascii'))
        sink.flush()
        expected += 1


def main():
    if sys.platform != 'win32':
        raise ValueError('Windows private record operation required.')
    if sys.argv[1:] == ['--serve']:
        return serve(sys.stdin.buffer, sys.stdout.buffer)
    operation, path = sys.argv[1:]
    raw = sys.stdin.buffer.read(LIMIT+1) if operation == 'write' else b''
    sys.stdout.write(perform(operation, path, raw))


if __name__ == '__main__':
    try:
        main()
    except Exception:
        print('Private Windows record operation was refused.', file=sys.stderr)
        raise SystemExit(1)
