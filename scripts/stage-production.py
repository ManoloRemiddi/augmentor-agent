#!/usr/bin/env python3
# Copyright © 2026 Manolo Remiddi · SPDX-License-Identifier: LicenseRef-Augmentor-MIT-Resale-1.0
"""Install a locked production tree and assemble its npm license inventory."""
import argparse
import json
import hashlib
from pathlib import Path
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/'scripts'))
sys.path.insert(0, str(ROOT/'services'))
from build_support import npm_command
import quickjs_engine
import office_engine


def stage_workspace_manifests(target, root=ROOT):
    """Let npm install locked workspace dependencies without copying source."""
    workspaces = json.loads((root / 'package.json').read_text()).get('workspaces', [])
    if not isinstance(workspaces, list):
        raise ValueError('Production workspaces must be explicit relative paths.')
    for workspace in workspaces:
        if not isinstance(workspace, str) or not workspace or any(c in workspace for c in '*?[]'):
            raise ValueError('Production workspaces must be explicit relative paths.')
        relative = Path(workspace)
        if relative.is_absolute() or '..' in relative.parts or not relative.parts:
            raise ValueError('Production workspace escapes the source tree.')
        source = (root / relative / 'package.json').resolve()
        if not source.is_relative_to(root.resolve()):
            raise ValueError('Production workspace escapes the source tree.')
        destination = target / relative / 'package.json'
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, destination)


def codex_prerequisite(target, root=ROOT):
    """Keep the reviewed production tree separate from supplier CLI payloads."""
    record = json.loads((root / 'release/codex/runtime-prerequisite.json').read_text())
    package = json.loads((target / 'package.json').read_text())
    lock = json.loads((target / 'package-lock.json').read_text())
    if (record.get('schema') != 'augmentor-runtime-prerequisite/1' or
            record.get('name') != '@openai/codex' or record.get('bundled') is not False or
            package.get('devDependencies', {}).get('@openai/codex') != record.get('version') or
            '@openai/codex' in package.get('dependencies', {}) or
            lock.get('packages', {}).get('node_modules/@openai/codex', {}).get('dev') is not True):
        raise ValueError('Codex prerequisite and development dependency differ; review packaging.')
    for metadata in (target / 'node_modules').rglob('package.json'):
        name = json.loads(metadata.read_text()).get('name', '')
        if name == '@openai/codex' or name.startswith('@openai/codex-'):
            raise ValueError('Codex supplier package must not be bundled: ' + name)
    (target / 'distribution-prerequisites.json').write_text(json.dumps([record], indent=2) + '\n')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--debian-system-office', action='store_true')
    args = parser.parse_args()
    target = args.out.resolve()
    if target.exists() and any(target.iterdir()):
        parser.error('Choose an empty staging directory.')
    target.mkdir(parents=True, exist_ok=True)
    node_target = json.loads(subprocess.check_output(['node','-p',
        'JSON.stringify({os:process.platform,cpu:process.arch})'],text=True))
    for name in ('package.json', 'package-lock.json'):
        shutil.copy2(ROOT / name, target / name)
    stage_workspace_manifests(target)
    subprocess.run([*npm_command(), 'ci', '--ignore-scripts', '--omit=dev', '--no-audit', '--no-fund'], cwd=target, check=True)
    codex_prerequisite(target)
    subprocess.run(['node', str(ROOT / 'scripts/prepare-ws.mjs'), str(target)], check=True)
    sdk = target / 'node_modules/@earendil-works/pi-coding-agent'
    metadata = json.loads((sdk / 'package.json').read_text(encoding="utf-8"))
    if metadata['version'] == '0.85.1':
        if metadata.get('optionalDependencies', {}).get('@mariozechner/clipboard') != '0.3.9':
            raise SystemExit('Pi optional clipboard dependency changed; review the distribution exclusion.')
    elif metadata['version'] == '1.1.0':
        if metadata.get('optionalDependencies', {}):
            raise SystemExit('Pi optional dependencies changed; review the distribution exclusion.')
    else:
        raise SystemExit('Unreviewed Pi distribution version.')
    # Pi's public loader handles absence. Augmentor uses its own Qt/browser
    # clipboard bindings; do not ship unused native terminal clipboard binaries.
    excluded = [{'name': 'ws', 'version': '8.21.0',
                 'path': 'node_modules/@earendil-works/pi-coding-agent/node_modules/ws',
                 'reason': 'CVE-2026-62389; Pi resolves the locked root ws 8.21.3 instead'},
                ] if metadata['version'] == '0.85.1' else []
    excluded.append({'name': metadata['name'], 'version': metadata['version'],
                     'path': 'dist/bundle',
                     'reason': 'unused standalone CLI/RPC bundles; Augmentor uses the locked unbundled SDK'})
    if node_target == {'os':'darwin','cpu':'arm64'}:
        # Some npm versions also install a different image engine on ARM Macs.
        fallback = target/'node_modules/@img/sharp-wasm32'
        if fallback.exists():
            meta = json.loads((fallback/'package.json').read_text(encoding='utf-8'))
            if meta['name'] != '@img/sharp-wasm32' or meta['version'] != '0.35.5':
                raise ValueError('Recheck the optional Mac image engine before staging.')
            if not (target/'node_modules/@img/sharp-darwin-arm64/package.json').is_file():
                raise ValueError('Missing native Mac image engine.')
            shutil.rmtree(fallback)
            excluded.append({'name':meta['name'],'version':meta['version'],
                             'reason':'ARM Mac uses the native sharp image engine'})
        subprocess.run(['node','--input-type=module','-e',
            "import sharp from 'sharp'; const b=await sharp({create:{width:3,height:2,channels:3,background:'#315add'}}).png().toBuffer();"
            "const m=await sharp(b).metadata(); if(m.width!==3||m.height!==2||m.format!=='png')process.exit(1)"],
            cwd=target,check=True)
    # msgpackr's optional string accelerator is not required: its public Node
    # loader catches absence and retains the JavaScript implementation. Ship
    # that portable path instead of ABI-specific prebuilt native addons.
    msgpackr = target / 'node_modules/msgpackr'
    if msgpackr.exists():
        meta = json.loads((msgpackr / 'package.json').read_text(encoding="utf-8"))
        if meta['version'] != '2.1.0' or meta.get('optionalDependencies', {}).get('msgpackr-extract') != '^3.0.4':
            raise SystemExit('msgpackr optional accelerator changed; review the distribution exclusion.')
        paths = [target / 'node_modules/msgpackr-extract']
        paths.extend((target / 'node_modules/@msgpackr-extract').glob('*'))
        for item in paths:
            if not item.exists(): continue
            accelerator = json.loads((item / 'package.json').read_text(encoding="utf-8"))
            if accelerator['version'] != '3.0.4':
                raise SystemExit('Unexpected msgpackr accelerator version.')
            excluded.append({'name': accelerator['name'], 'version': accelerator['version'],
                             'reason': 'optional native accelerator; public JavaScript fallback is used'})
            shutil.rmtree(item)
        subprocess.run(['node', '--input-type=module', '-e',
                        "import {pack,unpack,isNativeAccelerationEnabled} from 'msgpackr'; "
                        "const v={text:'Augmentor ©',items:[1,true,null]}; "
                        "if(isNativeAccelerationEnabled || JSON.stringify(unpack(pack(v)))!==JSON.stringify(v)) process.exit(1)"],
                       cwd=target, check=True)
    # The SDK ships sample applications, including a compiled Doom WASM demo.
    # They are not SDK runtime code and have separate licensing obligations.
    examples = sdk / 'examples'
    if examples.exists():
        excluded.append({'name': metadata['name'], 'version': metadata['version'], 'path': 'examples',
                         'reason': 'sample applications are not part of Augmentor; separate licenses'})
        shutil.rmtree(examples)
    # The same reviewed engine and complete source/notice records serve all
    # platform packagers. Resolve from codemode, rather than guessing root layout.
    quickjs_override = None
    if metadata['version'] == '1.1.0':
        quickjs_override = quickjs_engine.stage_engine(target, excluded)
    for modules in (target / 'node_modules', sdk / 'node_modules'):
        tui = modules / '@earendil-works/pi-tui'
        if tui.exists() and metadata['version'] == '1.1.0':
            if json.loads((tui / 'package.json').read_text())['version'] != '1.1.0':
                raise SystemExit('Pi terminal helper version changed; review its SDK fallback.')
            native = tui / 'native'
            if native.exists():
                excluded.append({'name': '@earendil-works/pi-tui', 'version': '1.1.0',
                    'path': native.relative_to(target).as_posix(),
                    'files': {path.relative_to(native).as_posix(): hashlib.sha256(path.read_bytes()).hexdigest()
                              for path in sorted(native.rglob('*.node'))},
                    'reason': 'unused native terminal keyboard/clipboard helpers; supported loader catches absence; Augmentor owns Qt/browser input'})
                shutil.rmtree(native)
            continue
        for platform in ('darwin', 'win32'):
            if platform == node_target['os']:
                continue
            helper = tui / 'native' / platform
            if helper.exists():
                excluded.append({'name': '@earendil-works/pi-tui', 'version': metadata['version'],
                                 'path': 'native/' + platform, 'reason': 'foreign platform keyboard helper'})
                shutil.rmtree(helper)
    for modules in (target / 'node_modules', sdk / 'node_modules'):
        scope = modules / '@mariozechner'
        if not scope.exists():
            continue
        for item in sorted(scope.glob('clipboard*')):
            meta = json.loads((item / 'package.json').read_text(encoding="utf-8"))
            if meta['version'] != '0.3.9' or not (meta['name'] == '@mariozechner/clipboard' or meta['name'].startswith('@mariozechner/clipboard-')):
                raise SystemExit('Unexpected clipboard package; review exclusion: ' + str(item))
            excluded.append({'name': meta['name'], 'version': meta['version']})
            shutil.rmtree(item)
    # The published Pi tarball also includes esbuild binaries for foreign
    # operating systems. Keep only the build host's OS/architecture binary.
    for modules in (target / 'node_modules', sdk / 'node_modules'):
        scope = modules / '@esbuild'
        if not scope.exists():
            continue
        owner = json.loads((modules / 'esbuild/package.json').read_text(encoding="utf-8"))
        for item in sorted(scope.iterdir()):
            meta = json.loads((item / 'package.json').read_text(encoding="utf-8"))
            if owner.get('optionalDependencies', {}).get(meta['name']) != meta['version']:
                raise SystemExit('Unexpected esbuild platform dependency: ' + str(item))
            if meta.get('os') == [node_target['os']] and meta.get('cpu') == [node_target['cpu']]:
                continue
            excluded.append({'name': meta['name'], 'version': meta['version'], 'reason': 'foreign platform'})
            shutil.rmtree(item)
    vendor = ROOT / 'vendor/photon-node'
    if not (vendor / 'BUILD.json').exists():
        raise SystemExit('The reviewed Photon image module is missing. Run scripts/build-photon.py.')
    record = json.loads((vendor / 'BUILD.json').read_text(encoding="utf-8"))
    config = json.loads((ROOT / 'release/photon/build.json').read_text(encoding="utf-8"))
    if any(record.get(key) != value for key, value in config.items()):
        raise SystemExit('Photon source/toolchain configuration changed. Rebuild and review its notices.')
    if hashlib.sha256((ROOT / 'release/photon/Cargo.lock').read_bytes()).hexdigest() != record['cargoLockSha256']:
        raise SystemExit('Photon dependency lock changed. Rebuild and review its notices.')
    for name, expected in record['files'].items():
        if hashlib.sha256((vendor / name).read_bytes()).hexdigest() != expected:
            raise SystemExit('Photon artifact differs from its build record: ' + name)
    photon = Path(subprocess.check_output(['node', '--input-type=module', '-e',
        'import {createRequire} from "node:module"; import {dirname} from "node:path"; '
        'console.log(dirname(createRequire(process.argv[1]).resolve("@silvia-odwyer/photon-node/package.json")))',
        str(sdk / 'package.json')], text=True).strip())
    if json.loads((photon / 'package.json').read_text(encoding="utf-8"))['version'] != record['npmVersion']:
        raise SystemExit('Pi Photon version changed; review compatibility before packaging.')
    shutil.rmtree(photon); shutil.copytree(vendor, photon)
    shutil.copytree(vendor / 'third-party', target / 'licenses/photon')
    shutil.copyfile(vendor / 'BUILD.json', target / 'licenses/photon/BUILD.json')
    overrides = {'photon': {
        'npmVersion': record['npmVersion'], 'source': record['source'], 'changes': record['changes'],
        'wasmSha256': record['files']['photon_rs_bg.wasm']}}
    if quickjs_override is not None:
        overrides['quickjs'] = quickjs_override
    (target / 'distribution-overrides.json').write_text(json.dumps(overrides, indent=2) + '\n')
    if args.debian_system_office and node_target != {'os':'linux','cpu':'x64'}:
        raise ValueError('Debian system Office requires Linux x64.')
    if node_target['os'] == 'linux':
        office_engine.stage_entry(target)
        if args.debian_system_office:
            excluded.append(office_engine.exclude_debian_engine(target))
        else:
            office_engine.stage_engine(target)
    (target / 'distribution-exclusions.json').write_text(json.dumps(excluded, indent=2) + '\n')
    subprocess.run([sys.executable, str(ROOT / 'scripts/third-party-notices.py'), '--tree', str(target),
                    '--out', str(target / 'licenses/npm')], check=True)
    print(target)


if __name__ == '__main__':
    main()
