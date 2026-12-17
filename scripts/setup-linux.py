#!/usr/bin/env python3
# Copyright © 2026 Manolo Remiddi · SPDX-License-Identifier: LicenseRef-Augmentor-MIT-Resale-1.0
"""Launch only Augmentor's private DSH profile in a per-user systemd unit."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import secrets
import time
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/'services'))
from dsh import managed
from dsh.privacy import web
from platform_adapters.private_files import read_json, require_directory


def directory():
    data = Path(os.environ.get('XDG_DATA_HOME', Path.home()/'.local/share'))
    if not data.is_absolute() or data.resolve() != data:
        raise ValueError('The DSH data directory must be an absolute, canonical path.')
    return data/'augmentor/managed-dsh'


class Agent:
    def __init__(self, state):
        self.state = state
        self.label = 'augmentor-managed-dsh-'+hashlib.sha256(os.fsencode(state)).hexdigest()[:20]+'.service'
        self.started = False

    def status(self):
        result = subprocess.run(['systemctl','--user','show',self.label,
                                 '--property=LoadState,MainPID,ActiveState,Transient'],
                                capture_output=True, timeout=10, text=True)
        fields = dict(line.split('=',1) for line in result.stdout.splitlines() if '=' in line)
        if 'LoadState' not in fields:
            raise ValueError('A working systemd user session is required for bundled DSH.')
        return fields

    def loaded(self):
        return self.status()['LoadState'] != 'not-found'

    def owned(self):
        info = self.status()
        if info.get('Transient') != 'yes' or info.get('ActiveState') != 'active':
            return False
        pid = int(info['MainPID'])
        process = Path('/proc')/str(pid)
        try:
            args = (process/'cmdline').read_bytes().split(b'\0')
            return (process.stat().st_uid == os.getuid() and
                    (process/'cwd').resolve(strict=True) == self.state/'home' and
                    args[:2] == [os.fsencode(ROOT/'node/bin/node'),
                                 os.fsencode(ROOT/'dsh/node_modules/@deepseek-ai/dsh/lib/bin.js')])
        except OSError:
            return False

    def start(self):
        if self.loaded():
            if self.owned():
                return
            raise ValueError('A different or starting service owns this unit. Its state was preserved.')
        subprocess.run(['systemd-run','--user','--quiet','--collect','--unit='+self.label,
                        '--property=UMask=0077','--property=Type=exec',
                        '--property=StandardOutput=null','--property=StandardError=null',
                        '--setenv=HOME='+str(Path.home()), '/usr/bin/python3','-I','-B',
                        str(ROOT/'scripts/setup-linux.py'),'--run-service',str(self.state)],
                       check=True, timeout=20)
        self.started = True

    def stop_failed_setup(self):
        if self.started and self.owned():
            subprocess.run(['systemctl','--user','stop',self.label],check=True,timeout=30)


def run_service(state):
    from lifecycle.lease import hold
    from dsh.browser_release import browser_overlay
    require_directory(state)
    config = read_json(state/'runtime.json')
    home = state/'home'
    require_directory(home)
    if (config.get('schema') != managed.SCHEMA or config.get('appRoot') != str(ROOT)
            or config.get('home') != str(home) or type(config.get('port')) is not int
            or not 1024 <= config['port'] <= 65535):
        raise ValueError('The saved runtime does not match this installation.')
    env = dict(os.environ)
    env.update(config['environment'])
    for name in ('NODE_OPTIONS','NODE_PATH',managed.PROXY_ENV):
        env.pop(name,None)
    env.update(DSH_HOME=str(home), AUGMENTOR_MODEL_API_KEY=config['apiKey'],
               PYTHONDONTWRITEBYTECODE='1',
               PATH=os.pathsep.join([str(ROOT/'node/bin'),str(ROOT/'dsh/node_modules/.bin'),
                                     env.get('PATH',os.defpath)]))
    node = ROOT/'node/bin/node'
    cli = ROOT/'dsh/node_modules/@deepseek-ai/dsh/lib/bin.js'
    command = [str(node),str(cli),*web(ROOT,env),*browser_overlay(ROOT,state),'--no-open','--host','127.0.0.1',
               '--port',str(config['port'])]
    os.chdir(home)
    hold('runtime')
    os.execve(node,command,env)


def saved_owner(saved):
    state = directory()
    agent = Agent(state)
    manager = saved.get('managed',{})
    if (manager.get('type') != 'linux-systemd' or manager.get('label') != agent.label
            or manager.get('state') != str(state)):
        raise ValueError('Unrecognized managed DSH owner.')
    require_directory(state)
    record = read_json(state/'setup.json')
    if (record.get('schema') != managed.SCHEMA or record.get('status') != 'ready'
            or record.get('appRoot') != str(ROOT) or record.get('home') != saved.get('home')
            or record.get('endpoint') != saved.get('endpoint')):
        raise ValueError('This connection does not match the recorded DSH owner.')
    if saved.get('endpoint') != 'http://127.0.0.1:'+str(record['port']):
        raise ValueError('The DSH endpoint differs from the private service.')
    return agent


def start_saved(saved):
    saved_owner(saved).start()


def drain_saved(saved):
    """Use the authenticated gateway, never a process signal, to request shutdown."""
    from dsh.setup import http, product_token
    agent = saved_owner(saved)
    if not agent.loaded():
        return
    base = saved['endpoint']
    if not agent.owned():
        raise ValueError('The active service is not this installation’s DSH owner.')
    secret = product_token(agent.state/'home/augmentor-product-token')
    info = http(base,'/api/augmentor-product')
    if (info.get('protocol') != 'augmentor-dsh/1' or info.get('maintenanceAdmission') != 1
            or info.get('homeId') != hashlib.sha256(secret.encode()).hexdigest()):
        raise ValueError('The running DSH host does not match the saved profile.')
    token = secrets.token_hex(24)
    def control(action):
        return http(base,'/api/augmentor-product',
                    {'action':'maintenance','method':'host.maintenance.'+action,'params':{'token':token}},
                    {'x-augmentor-product-token':secret})
    try:
        prepared = control('prepare')
    except OSError as error:
        raise RuntimeError('DSH refused maintenance. Finish active work before updating.') from error
    if prepared.get('phase') != 'prepared' or prepared.get('active') != 0 or not agent.owned():
        control('cancel')
        raise RuntimeError('DSH did not confirm an idle reservation.')
    if control('commit').get('phase') != 'closing':
        raise RuntimeError('DSH shutdown was not confirmed. Wait before retrying.')
    deadline = time.monotonic()+25
    while agent.loaded():
        if time.monotonic() >= deadline:
            raise RuntimeError('DSH is still stopping. The package was left unchanged.')
        time.sleep(.2)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--progress', action='store_true')
    parser.add_argument('--run-service', type=Path)
    args = parser.parse_args()
    if sys.platform != 'linux' or os.getuid() == 0:
        parser.error('Use the Linux desktop account to set up DSH.')
    os.umask(0o077)
    if args.run_service:
        run_service(args.run_service)
        return
    try:
        raw = sys.stdin.buffer.read(16385)
        if len(raw) > 16384:
            raise ValueError('Setup request exceeds its size limit.')
        request = json.loads(raw)
        if not isinstance(request,dict):
            raise ValueError('Invalid setup request.')
        def progress(phase):
            if args.progress:
                print(json.dumps({'phase':phase}),flush=True)
        state = directory()
        result = managed.provision(ROOT,state,request,agent=Agent(state),
                                   manager_type='linux-systemd',progress=progress)
        print(json.dumps({'ok':True,**result}))
    except Exception as error:
        print(json.dumps({'ok':False,'error':str(error) if isinstance(error,ValueError)
                          else 'Setup could not finish. Its private data was preserved.'}))
        raise SystemExit(1)


if __name__ == '__main__':
    main()
