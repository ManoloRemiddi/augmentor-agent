#!/usr/bin/env python3
# Copyright © 2026 Manolo Remiddi · SPDX-License-Identifier: LicenseRef-Augmentor-MIT-Resale-1.0
"""Run the actual preview installer only on a disposable GitHub Windows runner."""
import hashlib
import json
import os
from pathlib import Path
import platform
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'outputs'
FLAGS = ['/VERYSILENT', '/SUPPRESSMSGBOXES', '/NORESTART', '/SP-']


def digest(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def run(installer, log):
    from platform_adapters.processes import OwnedProcess
    proc = OwnedProcess([str(installer), *FLAGS, '/LOG='+str(log)], stdin=subprocess.DEVNULL)
    try:
        return proc.wait_graceful(timeout=750)
    finally:
        if proc.job is not None:
            proc.kill()
            proc.wait(timeout=10)


def refusal(code, raw):
    text = raw.decode('utf-16') if raw.startswith(b'\xff\xfe') else raw.decode('utf-8-sig', 'replace')
    if code != 1 or 'This program does not support the version of Windows your computer is running.' not in text:
        raise RuntimeError(f'Unexpected unsupported OS result, exit {code}. Inspect the setup log.')


def main():
    if (sys.platform != 'win32' or os.getenv('GITHUB_ACTIONS') != 'true'
            or os.getenv('RUNNER_ENVIRONMENT') != 'github-hosted'
            or Path(sys.executable).resolve() != OUT/'payload/python/python.exe'):
        raise SystemExit('Requires a disposable hosted Windows packaging job.')
    sys.path.insert(0, str(ROOT/'services'))
    import winreg
    from platform_adapters.windows_identity import local_app_data
    from platform_adapters.windows_browsers import command_executable
    from lifecycle.payload_integrity import verify_payload
    from win32com.shell import shell, shellcon
    arch = {'amd64': 'x64', 'arm64': 'arm64'}[platform.machine().lower()]
    with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, r'SOFTWARE\Microsoft\Windows NT\CurrentVersion') as key:
        build = int(winreg.QueryValueEx(key, 'CurrentBuildNumber')[0])
    report = json.loads((OUT/'package/package.json').read_text(encoding='utf-8'))
    profile = json.loads((ROOT/'release/windows/public-preview-0.2.18.json').read_text(encoding='utf-8'))
    release = report['release']
    version = profile['previewVersion']
    installer = OUT/'package'/f'Augmentor-{version}-windows-{arch}-preview.exe'
    if (report['customerDistribution'] is not True or report['qualificationBase']
            or report['applicationId'] != 'com.augmentor.Agent'
            or release['target'] != 'windows-'+arch or release['version'] != version
            or any(release.get(k) != v for k,v in profile.items())
            or digest(installer) != report['sha256']):
        raise ValueError('Expected the exact public preview for this architecture.')
    install = local_app_data()/'Programs/Augmentor Agent'
    shortcut = Path(shell.SHGetFolderPath(0, shellcon.CSIDL_PROGRAMS, 0, 0))/'Augmentor Agent.lnk'
    uninstall = r'Software\Microsoft\Windows\CurrentVersion\Uninstall\com.augmentor.Agent_is1'
    def absent(*, after=False):
        if os.path.lexists(install/'current/Augmentor.exe') or os.path.lexists(shortcut):
            raise ValueError('Application or shortcut already present.')
        try:
            with winreg.OpenKey(winreg.HKEY_CURRENT_USER, report['startupKey']) as key:
                winreg.QueryValueEx(key, 'Augmentor Agent')
                raise ValueError('Startup registration already present.')
        except FileNotFoundError:
            pass
        for name in [uninstall, report['installationKey'], *report['browserKeys']]:
            try:
                with winreg.OpenKey(winreg.HKEY_CURRENT_USER, name, 0, winreg.KEY_READ | winreg.KEY_WOW64_64KEY) as key:
                    if after and name != uninstall and winreg.QueryInfoKey(key)[:2] == (0, 0):
                        continue
                    raise ValueError('Application registration already present.')
            except FileNotFoundError:
                pass
    absent()
    if os.path.lexists(install):
        raise ValueError('Expected an unused installation directory.')
    log = OUT/'installer/preview-install.log'
    print('Native preview', arch, build, report['sha256'], flush=True)
    code = run(installer, log)
    if build < profile['minimumWindowsBuild']:
        refusal(code, log.read_bytes())
        absent()
        print('Unsupported Windows version refused. Installation remains unverified on this architecture.')
        return
    if code or not shortcut.is_file():
        raise RuntimeError(f'Exact installation or shortcut failed, exit {code}.')
    current = install/'current'
    metadata = (OUT/'payload/release.json').read_bytes()
    if (current/'release.json').read_bytes() != metadata:
        raise ValueError('Installed release differs from the packaged release.')
    verify_payload(current, metadata)
    subprocess.run([sys.executable, '-I', '-B', str(ROOT/'scripts/windows-preview-health.py'),
                    '--root', str(current), '--out', str(OUT/'installer/installed-health.json')],
                   check=True, timeout=300)
    def session(phase):
        subprocess.run([current/'python/python.exe', '-I', '-Xutf8', '-B',
                        ROOT/'scripts/windows-preview-session-proof.py',phase],
                       check=True,timeout=300)
    def remove(phase):
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, uninstall, 0, winreg.KEY_READ | winreg.KEY_WOW64_64KEY) as key:
            removal = command_executable(winreg.QueryValueEx(key, 'UninstallString')[0])
        if not removal.resolve(strict=True).is_relative_to(install.resolve(strict=True)):
            raise ValueError('Unexpected removal path.')
        if run(removal, OUT/'installer'/('preview-remove-'+phase+'.log')):
            raise RuntimeError('Preview removal failed.')
        absent(after=True)
    session('clean')
    remove('clean')
    # Never install over an existing preview. The normal uninstaller retains user data.
    from urllib.request import urlretrieve
    prior=OUT/'installer'/f'Augmentor-0.2.17-windows-{arch}-preview.exe'
    urlretrieve('https://github.com/ManoloRemiddi/augmentor-agent/releases/download/'
                'v0.2.17-preview.1/'+prior.name, prior)
    pinned={'x64':'e721b7505b018b80d46109ca276bcc6f3171c8ef502b390b703c3bf4e9638836',
            'arm64':'488930e82e7f60b5932ea0b40d1df86457bba8e5ada63b4042e8912f0ecac6e6'}
    for phase,exe in [('initial',prior),('upgrade',installer),('rollback',prior)]:
        expected=pinned[arch] if exe==prior else report['sha256']
        if digest(exe)!=expected or run(exe,OUT/'installer'/('preview-'+phase+'.log')):
            raise RuntimeError('Preview pair verification or setup failed at '+phase)
        session(phase)
        remove(phase)
    print('Native preview installed, verified, rendered and removed.')


if __name__ == '__main__':
    main()
