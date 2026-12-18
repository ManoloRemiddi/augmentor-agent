#!/usr/bin/env python3
# Copyright © 2026 Manolo Remiddi · SPDX-License-Identifier: LicenseRef-Augmentor-MIT-Resale-1.0
"""Assemble shared application sources into an isolated native runtime candidate.

Defaults to a development candidate. Public preview requires explicit opt-in.
"""
import argparse
import json
import runpy
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]


def remove_build_alias(production):
    """Drop only npm's verified private GUI alias before moving node_modules."""
    root = production.resolve(strict=True)
    name = 'augmentor-harness-dsh-gui'
    link = root/'node_modules'/name
    workspace = root/'apps/harness'
    if (link.parent.resolve(strict=True) != link.parent
            or workspace.resolve(strict=True) != workspace):
        raise ValueError('Redirected Windows staging directory.')
    try:
        link.lstat()
    except FileNotFoundError:
        return
    metadata = json.loads((workspace/'package.json').read_text(encoding='utf-8'))
    lock = json.loads((root/'package-lock.json').read_text(encoding='utf-8'))
    entry = lock['packages']['node_modules/'+name]
    junction = getattr(link,'is_junction',lambda: False)()
    if (not (junction or link.is_symlink()) or link.resolve(strict=True) != workspace
            or metadata.get('name') != name or metadata.get('private') is not True
            or entry.get('link') is not True or entry.get('resolved') != 'apps/harness'):
        raise ValueError('Unexpected Windows GUI workspace alias.')
    if junction:
        link.rmdir()
    else:
        link.unlink()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, required=True)
    parser.add_argument('--arch', choices=['x64', 'arm64'], required=True)
    parser.add_argument('--public-preview', action='store_true')
    args = parser.parse_args()
    if sys.platform != 'win32': parser.error('Stage Windows dependencies on their native Windows target.')
    target = args.root.resolve()
    for path in ('python/python.exe', 'node/node.exe', 'powershell/pwsh.exe', 'dsh/payload.json'):
        if not (target/path).is_file(): raise ValueError('Stage the pinned Windows runtimes first: '+path)
    if (target/'services').exists(): raise ValueError('Choose a runtime tree without a previous application overlay.')
    # Keep staging on the destination volume: the large, disjoint node_modules
    # directory can then be moved once instead of copying every dependency file
    # again. Existing runtime/license directories still merge as before.
    with tempfile.TemporaryDirectory(prefix='augmentor-production-', dir=target.parent) as temporary:
        production = Path(temporary)/'app'
        subprocess.run([sys.executable, '-Xutf8', '-B', str(ROOT/'scripts/stage-production.py'),
                        '--out', str(production)], check=True, timeout=900)
        remove_build_alias(production)
        for source in production.iterdir():
            destination = target/source.name
            if not destination.exists(): shutil.move(str(source), str(destination))
            elif source.is_dir(): shutil.copytree(source, destination, dirs_exist_ok=True)
            else: shutil.copy2(source, destination)
    for name in ('dist', 'apps/native', 'apps/browser', 'apps/harness', 'scripts', 'services', 'adapters', 'config',
                 'docs', 'licenses', 'LICENSE', 'README.md', 'release/product.json', 'release/windows', 'release/dsh'):
        source, destination = ROOT/name, target/name
        destination.parent.mkdir(parents=True, exist_ok=True)
        if source.is_dir():
            shutil.copytree(source, destination, dirs_exist_ok=True,
                ignore=shutil.ignore_patterns('__pycache__', '*.pyc', '.git', 'node_modules', 'test', 'tests'))
        else: shutil.copy2(source, destination)
    runpy.run_path(str(Path(__file__).with_name('check-session-assets.py')))['check_session_assets'](target)
    import importlib.util
    spec=importlib.util.spec_from_file_location('handy_stage',ROOT/'scripts/stage-handy.py')
    handy=importlib.util.module_from_spec(spec);spec.loader.exec_module(handy)
    handy.stage(target)
    # Installer acceptance covers the independently licensed Microsoft runtime;
    # preserve its original terms and notices rather than applying our code
    # license to vendor binaries.
    terms=(ROOT/'LICENSE').read_text(encoding='utf-8')
    terms+='\n\nHandy dictation code\n\n'+(ROOT/'components/handy/LICENSE.upstream').read_text(encoding='utf-8')
    terms+='\n\nBundled Microsoft browser runtime\n\n'+(ROOT/'components/handy/licenses/WebView2-fixed.txt').read_text(encoding='utf-8')
    terms+='\n\nBundled Microsoft Visual C++ runtime\n\n'+(ROOT/'components/handy/licenses/Visual-C-runtime.txt').read_text(encoding='utf-8')
    (target/'licenses/Windows-installation-terms.txt').write_text(terms,encoding='utf-8-sig')
    product = json.loads((ROOT/'release/product.json').read_text(encoding='utf-8'))
    revision = subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=ROOT, text=True).strip()
    profile = json.loads((ROOT/'release/windows/public-preview-0.2.18.json').read_text(encoding='utf-8')) if args.public_preview else {
        'qualificationStatus': 'development-candidate', 'customerDistribution': False, 'windowsHarness': 'supervisor/1'}
    if args.public_preview and (product['version'] != profile['previewVersion'] or product.get('spokenReplies') is not False):
        raise ValueError('Public preview and product settings disagree.')
    (target/'release.json').write_text(json.dumps({**product, **profile, 'sourceCommit': revision,
        'target': 'windows-'+args.arch}, indent=2)+'\n', encoding='utf-8')
    subprocess.run([sys.executable, '-Xutf8', '-B', str(ROOT/'scripts/build-windows-launcher.py'),
                    '--root', str(target), '--arch', args.arch], check=True)
    sys.path.insert(0,str(ROOT/'services'))
    from lifecycle.payload_integrity import seal_payload
    seal_payload(target)
    print(json.dumps({'candidate': str(target), 'sourceCommit': revision, 'arch': args.arch}))


if __name__ == '__main__': main()
