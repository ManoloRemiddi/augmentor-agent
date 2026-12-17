# Copyright © 2026 Manolo Remiddi · SPDX-License-Identifier: LicenseRef-Augmentor-MIT-Resale-1.0
"""Shared private DSH bootstrap. No package installation or desktop integration."""
import re
import subprocess
import sys
import time
from urllib.parse import urlsplit


def model_settings(url, model, context):
    parsed=urlsplit(url)
    if parsed.scheme not in ('http','https') or not parsed.hostname or parsed.username or parsed.password or parsed.query or parsed.fragment:
        raise ValueError('Use a model API URL without credentials, query or fragment.')
    if parsed.scheme=='http' and parsed.hostname not in ('127.0.0.1','::1','localhost'):
        raise ValueError('Remote model APIs require HTTPS.')
    if not model.strip() or context<4096:raise ValueError('Supply the model ID and a context window of at least 4096 tokens.')
    return {'llm-pi-ai':{'providers':{'augmentor-model':{'api':'openai-completions','baseURL':url.rstrip('/'),
             'apiKeyEnv':'AUGMENTOR_MODEL_API_KEY','models':[{'id':model,'name':model,'contextWindow':context,
             'maxTokens':min(4096,context//4),'reasoning':False,'input':['text']}]}}},
             'agent-default-model':{'provider':'augmentor-model','model':model}}


def environment_value(value):
    if any(c in value for c in '\r\n\0'):raise ValueError('API key must be a single line.')
    return '"'+value.replace('\\','\\\\').replace('"','\\"')+'"'


def configure_product(app, cli, home, endpoint, env, state, *, save=True):
    """Compose the product against a temporary owned host; never touch another DSH."""
    sys.path.insert(0,str(app/'services'))
    from dsh.privacy import web
    from dsh.setup import Setup, product_token
    from dsh.remote import client
    from platform_adapters.processes import OwnedProcess
    # The voice bundle needs this fresh secret during its first boot. The
    # checked product installer subsequently validates and reuses it.
    secret=home/'augmentor-product-token'
    product_token(secret,create=not (secret.exists() or secret.is_symlink()))
    log_path=state/'setup-dsh.log';process=None
    def stop():
        nonlocal process
        if process and process.poll() is None:
            process.terminate()
            try:process.wait(timeout=15)
            except subprocess.TimeoutExpired:process.kill();process.wait()
        if process:process.close()
        process=None
    def start():
        nonlocal process
        # Truncate only this fresh install's temporary bootstrap log.
        with log_path.open('w') as log:
            command=([str(app/'node/node.exe'),str(cli)] if sys.platform=='win32' else [str(cli)])
            process=OwnedProcess([*command,*web(app,env),'--no-open','--host','127.0.0.1','--port',str(urlsplit(endpoint).port)],
                                 env=env,stdout=log,stderr=log)
        deadline=time.monotonic()+60
        while time.monotonic()<deadline:
            if process.poll() is not None:raise RuntimeError('The new DSH runtime stopped (exit '+str(process.poll())+'). Private diagnostic: '+str(log_path))
            matches=re.findall(r'token=([A-Za-z0-9_-]+)',log_path.read_text(errors='replace'))
            if matches:
                try:
                    remote=client(endpoint,home,matches[-1]);remote.call('host.describe');return matches[-1]
                except (OSError,ValueError):pass
            time.sleep(.25)
        raise RuntimeError('The new DSH runtime did not become ready. Private diagnostic: '+str(log_path))
    try:
        token=start();setup=Setup();checked=setup.check({'endpoint':endpoint+'/?token='+token,'home':str(home)})
        if not checked['installed']:
            setup.install(checked['token']);stop();token=start()
            checked=setup.check({'endpoint':endpoint+'/?token='+token,'home':str(home)})
        if save:setup.save(checked['token'])
    finally:stop()
