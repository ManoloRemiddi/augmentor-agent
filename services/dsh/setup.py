# Copyright © 2026 Manolo Remiddi · SPDX-License-Identifier: LicenseRef-Augmentor-MIT-Resale-1.0
"""Checked optional DSH integration; owns its presets, keeps existing files intact."""
import hashlib
import ipaddress
import json
import os
from pathlib import Path
import re
import secrets
import shutil
import tempfile
import threading
import time
import urllib.request
from urllib.parse import urlsplit, parse_qs, urlunsplit
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from remote import client as remote_client, CATALOG_CONTRACT
from platform_adapters.paths import link_directory
import uuid

ROOT=Path(__file__).resolve().parents[2]
VERSION=json.loads((ROOT/'release/product.json').read_text())['version']
PRESETS={'linux':'augmentor-linux-product','browser':'augmentor-browser-product'}
HEADER='# Copyright © 2026 Manolo Remiddi · SPDX-License-Identifier: LicenseRef-Augmentor-MIT-Resale-1.0\n'
LEGACY_DSH='0.1.5-rc.1'
MODERN_DSH='0.2.0-rc.2'

def personal_agent_entries(family=LEGACY_DSH):
    """Both legacy preset IDs are aliases for one maintained personal agent."""
    persona=(ROOT/'config/agent-persona.md').read_text()+'\n\n'+(ROOT/'config/browser-recovery.md').read_text()
    capabilities=json.loads((ROOT/'release/dsh/desktop-capabilities.json').read_text())
    if family==MODERN_DSH:
        delegation=next(row for row in capabilities if row['id']=='delegation')
        worker=next(row for row in delegation['config'] if row['id']=='workflow-worker-thread')
        worker.update(id='workflow-ptc',name='@deepseek-ai/dsh-workflow-ptc')
    elif family!=LEGACY_DSH:raise ValueError('Unqualified DSH preset family.')
    compaction=next(row for row in capabilities if row['id']=='compaction')
    compaction['config'].append({'id':'augmentor-context-budget','name':str(ROOT/'adapters/dsh-context-budget/index.mjs')})
    return [
        {'id':'persona','name':'@deepseek-ai/dsh-persona','config':{'prefix':persona,'complete':True,'includeRuntimeContext':False}},
        {'id':'augmentor-memory','name':str(ROOT/'adapters/dsh-memory/index.mjs')},
        {'id':'augmentor-home-client','name':str(ROOT/'adapters/dsh-home-client/index.mjs')},
        {'id':'augmentor-execution','name':str(ROOT/'adapters/dsh-execution/index.mjs')},
        *([{'id':'augmentor-discovery','name':str(ROOT/'adapters/dsh-execution/discovery.mjs')}] if family==MODERN_DSH else []),
        {'id':'augmentor-response-metrics','name':str(ROOT/'adapters/dsh-response-metrics/index.mjs')},
        {'id':'command-goal','name':'@deepseek-ai/dsh-command-goal'},
        {'id':'tool-pwsh' if sys.platform=='win32' else 'tool-bash',
         'name':'@deepseek-ai/dsh-tool-pwsh' if sys.platform=='win32' else '@deepseek-ai/dsh-tool-bash'},
        {'id':'tool-fs','name':'@deepseek-ai/dsh-tool-fs'},
        {'id':'tool-ask-user','name':'@deepseek-ai/dsh-tool-ask-user'},
        {'id':'augmentor-desktop','name':str(ROOT/'adapters/dsh-desktop/index.mjs')},
    ]+capabilities

def configuration():
    return Path(os.environ.get('AUGMENTOR_SHARED_CONFIG',Path(os.environ.get('XDG_CONFIG_HOME',Path.home()/'.config'))/'augmentor'))/'harnesses.json'
def current():
    path=configuration()
    return json.loads(path.read_text()).get('dsh',{}) if path.exists() else {}
def endpoint(value):
    p=urlsplit(value)
    try:local=ipaddress.ip_address(p.hostname or '').is_loopback;port=p.port
    except ValueError:local=False
    if p.scheme!='http' or not local or p.username or p.password or p.query or p.fragment or p.path not in ('','/'):raise ValueError('Use a numeric loopback DSH URL such as http://127.0.0.1:3080.')
    return value.rstrip('/')
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,*args,**kwargs):raise ValueError('DSH redirects are disabled.')
def http(base,path,payload=None,headers=None):
    opener=urllib.request.build_opener(urllib.request.ProxyHandler({}),NoRedirect())
    data=json.dumps(payload).encode() if payload is not None else None
    req=urllib.request.Request(base+path,data=data,headers={'Content-Type':'application/json',**(headers or {})})
    # DSH includes projections in session.list. Match the native adapter's
    # bounded history allowance; ordinary setup responses keep the smaller cap.
    limit=(128 if path=='/api/session.list' else 16)*1024*1024
    with opener.open(req,timeout=4) as response:raw=response.read(limit+1)
    if len(raw)>limit:raise ValueError('DSH response exceeds the preview limit.')
    return json.loads(raw)
def rpc(base,method,p=None):
    saved=current()
    return remote_client(base,saved.get('home')).call(method,p)
def digest(path):return hashlib.sha256(path.read_bytes()).hexdigest() if path.exists() else None
def atomic(path,value):
    path.parent.mkdir(parents=True,exist_ok=True,mode=0o700)
    temporary=None
    try:
        with tempfile.NamedTemporaryFile(dir=path.parent,mode='w',delete=False) as file:
            temporary=Path(file.name);file.write(value);file.flush();os.fsync(file.fileno())
        temporary.chmod(0o600);temporary.replace(path)
    finally:
        if temporary:temporary.unlink(missing_ok=True)

def product_token(path, *, create=False):
    """Protect the token itself, without changing an external DSH directory ACL.

    chmod(0600) does not establish Windows ownership or a protected DACL. The
    explicit kernel descriptor does, including when setup runs elevated. Existing
    files are validated before reading; creation never replaces another token.
    """
    from platform_adapters.private_files import descriptor
    if sys.platform == 'win32':
        from platform_adapters.windows_identity import private_file_descriptor
        fd = private_file_descriptor(path, writable=create, exclusive=create, private_parent=False)
    else:
        fd = descriptor(path, writable=create, exclusive=create)
    with os.fdopen(fd, 'w' if create else 'r', encoding='utf-8') as stream:
        if create:
            value = secrets.token_hex(32)
            stream.write(value+'\n'); stream.flush(); os.fsync(stream.fileno())
        else:
            value = stream.read(128).strip()
        if not re.fullmatch('[a-f0-9]{64}',value):
            raise ValueError('An existing integration token needs manual review.')
        return value
def describe():
    saved=current()
    supported=LEGACY_DSH+' / '+MODERN_DSH if sys.platform=='linux' else LEGACY_DSH
    return {'endpoint':saved.get('endpoint','http://127.0.0.1:3080'),'home':saved.get('home',os.environ.get('DSH_HOME',str(Path.home()/'.dsh'))),'configured':bool(saved),'supportedDsh':supported,'version':VERSION}


def cli_family(cli):
    """Read an installed CLI manifest without executing a shell shim."""
    cli=Path(cli).resolve(strict=True)
    for parent in (cli,*cli.parents):
        try:meta=json.loads((parent/'package.json').read_text())
        except (OSError,ValueError):continue
        if meta.get('name')!='@deepseek-ai/dsh':continue
        version=meta.get('version')
        if version==LEGACY_DSH or version==MODERN_DSH and sys.platform=='linux':return version
        break
    raise ValueError('Use the supported Node DSH CLI installation; modern setup is qualified only on Linux.')


def bind_windows_browser(bundle, modules, app_modules):
    """Reuse the pinned CLI modules without creating per-plugin NTFS junctions."""
    imports = {
        '@deepseek-ai/schemastery': (modules, '3.18.2', 'lib/index.mjs', 'z'),
        '@deepseek-ai/dsh-tools': (modules, '0.1.5-rc.1', 'lib/index.js', '{ defineTool }'),
        'ws': (app_modules, '8.21.3', 'wrapper.mjs', '{ WebSocketServer }'),
    }
    source = bundle.read_text(encoding='utf-8')
    expected = {f'import {spec} from "{name}";' for name, (_, _, _, spec) in imports.items()}
    external = [line for line in source.splitlines()
                if line.startswith('import ') and ' from "node:' not in line]
    if len(external) != len(expected) or set(external) != expected:
        raise ValueError('Browser imports changed. Check the packaged integration before installing.')
    for name, (directory, version, relative, spec) in imports.items():
        package = directory / name
        manifest = json.loads((package / 'package.json').read_text(encoding='utf-8'))
        exports = manifest.get('exports', {}).get('.', {})
        entry = package / relative
        if (manifest.get('name') != name or manifest.get('version') != version
                or exports.get('import', exports.get('default')) != './' + relative
                or not entry.is_file() or entry.resolve() != package.resolve() / relative):
            raise ValueError(f'Unexpected Browser dependency or entry point for {name}.')
        source = source.replace(f'import {spec} from "{name}";',
                                f'import {spec} from {json.dumps(entry.as_uri())};', 1)
    bundle.write_text(source, encoding='utf-8')


def modules_directory(cli):
    """Support both global CLI installs and npm's project-level hoisting."""
    family=cli_family(cli)
    required={'@deepseek-ai/dsh-base':family,'@deepseek-ai/dsh-tools':family,'@deepseek-ai/schemastery':'3.18.4' if family==MODERN_DSH else '3.18.2'}
    if family==MODERN_DSH:
        required.update({'@deepseek-ai/cordis':'4.0.4','@deepseek-ai/dsh-agent-preset':family,'@deepseek-ai/dsh-agent-preset-registry':family})
    for parent in (cli,*cli.parents):
        modules=parent/'node_modules'
        try:
            if all(json.loads((modules/name/'package.json').read_text()).get('version')==version for name,version in required.items()):
                return modules,required
        except (OSError,ValueError):pass
    raise ValueError('The selected DSH CLI needs its exact supported dependency family before connecting it.')


def cli_directory():
    selected = os.environ.get('AUGMENTOR_DSH_CLI')
    binary = selected or shutil.which('dsh')
    if not binary:
        raise ValueError('Make the installed DSH command available before connecting it.')
    path = Path(binary).resolve(strict=True)
    if selected and not Path(selected).is_absolute():
        raise ValueError('The selected DSH entrypoint must be an absolute installed path.')
    if sys.platform == 'win32' or selected:
        # npm's Windows .cmd shim is not executable JavaScript and is never
        # parsed or passed to a shell. Locate and validate its package manifest.
        candidates = []
        for parent in path.parents:
            candidates.extend((parent, parent/'node_modules/@deepseek-ai/dsh'))
    else:
        candidates = [path.parent.parent]
    for candidate in candidates:
        manifest = candidate/'package.json'
        try:
            meta = json.loads(manifest.read_text(encoding='utf-8'))
        except (OSError, ValueError):
            continue
        if meta.get('name') == '@deepseek-ai/dsh':
            cli_family(candidate)
            return candidate
    raise ValueError('Use a supported Node DSH CLI installation.')

def existing_prompt_plugin(remote,base):
    rows=remote.invoke('pluginInventory/list').get('entries',[])
    matches=[r for r in rows if r.get('enabled') and r.get('fiberPhase')=='active'
             and r.get('entryId')!='include:augmentor-product-prompts'
             and (r.get('moduleName')=='dsh-prompt-library' or str(r.get('moduleName','')).endswith('/adapters/dsh-prompt-library/lib/index.js'))]
    if len(matches)>1:raise ValueError('Multiple active prompt libraries need migration before installing Augmentor.')
    if not matches:return None
    response=http(base,'/api/augmentor-prompts',{'action':'list'})
    if response.get('ok') is not True or not isinstance(response.get('library'),dict) or not isinstance(response['library'].get('prompts'),list):
        raise ValueError('The existing DSH prompt library is not compatible with this integration.')
    return matches[0]['entryId']

class Setup:
    def __init__(self):self.pending=None;self.lock=threading.RLock()
    def check(self,p):
        self.pending=None;raw=urlsplit(p.get('endpoint',''));query=parse_qs(raw.query)
        if raw.query and (set(query)!={'token'} or len(query['token'])!=1):raise ValueError('Use the local DSH launch URL.')
        base=endpoint(urlunsplit(raw._replace(query='')));home=Path(p.get('home','')).expanduser()
        if not home.is_absolute() or home.is_symlink() or not home.is_dir():raise ValueError('Choose this user’s existing DSH data folder.')
        if sys.platform == 'win32':
            from platform_adapters.windows_identity import reject_reparse_ancestors, current_sid
            import win32security
            reject_reparse_ancestors(home)
            owner=win32security.GetFileSecurity(str(home),win32security.OWNER_SECURITY_INFORMATION).GetSecurityDescriptorOwner()
            if owner!=current_sid():raise ValueError('Choose this user’s existing DSH data folder.')
        elif home.stat().st_uid!=os.getuid():raise ValueError('Choose this user’s existing DSH data folder.')
        home=home.resolve();profile=home/'profiles/web'
        # DSH's first-party bundles belong to the CLI installation, not the
        # user's profile node_modules. Reuse that checked SDK; do not install
        # or copy a second DSH runtime into the profile.
        cli=cli_directory()
        family=cli_family(cli)
        modules,packages=modules_directory(cli)
        remote=remote_client(base,home,query.get('token',[None])[0]);remote.authorize()
        host=remote.call('host.describe')
        if host.get('catalogContract')!=CATALOG_CONTRACT:raise ValueError('This DSH catalogue API contract has not been verified for this preview.')
        prompt_plugin=existing_prompt_plugin(remote,base)
        installed=False
        try:
            product=http(base,'/api/augmentor-product');token=(home/'augmentor-product-token').read_text().strip()
            installed=product.get('protocol')=='augmentor-dsh/1' and product.get('version')==VERSION and product.get('homeId')==hashlib.sha256(token.encode()).hexdigest()
            available={r['id'] for r in remote.call('agentPresets.list')['presets'] if not r.get('broken')}
            installed=installed and all(v in available for v in PRESETS.values())
        except (OSError,ValueError,KeyError):pass
        path=configuration();token=uuid.uuid4().hex
        self.pending={'token':token,'expires':time.monotonic()+600,'endpoint':base,'home':str(home),'cli':str(cli),'dshVersion':family,'modules':str(modules),'packages':packages,'configurationHash':digest(path),'patchHash':digest(profile/'cordis.patch.yml'),'installed':installed,'existingPromptPlugin':prompt_plugin}
        return {'token':token,'installed':installed,'packages':packages,'message':'Integration checked. Save to use DSH.' if installed else 'Install the Augmentor integration, restart DSH, then check this connection again.'}
    def checked(self,token):
        p=self.pending
        if not p or token!=p['token'] or time.monotonic()>p['expires'] or digest(configuration())!=p['configurationHash']:raise ValueError('Check this DSH connection again before changing it.')
        return p
    def install(self,token):
        p=self.checked(token);base=p['endpoint'];home=Path(p['home']);profile=home/'profiles/web';patch=profile/'cordis.patch.yml'
        modules,packages=modules_directory(Path(p['cli']))
        if cli_family(p['cli'])!=p['dshVersion'] or str(modules)!=p['modules'] or packages!=p['packages']:
            raise ValueError('DSH dependency selection changed. Check the connection again before installing.')
        if digest(patch)!=p['patchHash']:raise ValueError('DSH composition changed. Check again before installing.')
        if any(row.get('running') for row in remote_client(base,home).call('session.list')['items']):raise ValueError('Finish DSH tasks before installing the integration. Nothing was cancelled.')
        if existing_prompt_plugin(remote_client(base,home),base)!=p.get('existingPromptPlugin'):
            raise ValueError('DSH prompt integration changed. Check the connection again before installing.')
        target=profile/'augmentor-product';presets=home/'.agent-presets'
        for path in (profile,patch,presets,configuration()):
            if path.is_symlink():raise ValueError('An integration path is a symbolic link. No files were changed.')
        # Preserve legacy or hand-edited integrations. They need a separately
        # reviewed migration rather than an implicit composition replacement.
        text=patch.read_text() if patch.exists() else ''
        previous=None;old_presets={};old_target=None
        if target.exists() and not target.is_symlink() and (target/'ownership.json').is_file():
            previous=json.loads((target/'ownership.json').read_text())
            if previous.get('schema')=='augmentor-dsh-preserved-ownership/1':raise ValueError('This preserved integration requires a reviewed migration before updating.')
            expected={'browser/dist/index.js','browser/package.json'}
            if set(previous.get('files',{}))!=expected or set(previous.get('presets',{}))!=set(PRESETS.values()):raise ValueError('Integration ownership is incomplete. No files were replaced.')
            for name,checksum in previous['files'].items():
                path=target/name
                if path.is_symlink() or digest(path)!=checksum:raise ValueError('Augmentor integration files were edited. Preserve or migrate those edits before updating.')
            for name,files in previous['presets'].items():
                directory=presets/name
                if directory.is_symlink() or set(files)!={'preset.yml','agent.cordis.yml'}:raise ValueError('Preset ownership changed. No files were replaced.')
                for filename,checksum in files.items():
                    path=directory/filename
                    if path.is_symlink() or digest(path)!=checksum:raise ValueError('An Augmentor preset was edited. Preserve or migrate those edits before updating.')
                    old_presets[path]=path.read_text()
            if not previous.get('patchEntry') or text.count(previous['patchEntry'])!=1:raise ValueError('The Augmentor composition entry was edited. No files were replaced.')
        else:
            conflicts=('augmentor-product','dsh-augmentor') if p.get('existingPromptPlugin') else ('augmentor-product','dsh-augmentor','prompt-library')
            if any(word in text for word in conflicts):raise ValueError('This DSH profile already has custom Augmentor integration entries. Review the integration migration first.')
            if target.exists() or target.is_symlink() or any((presets/name).exists() or (presets/name).is_symlink() for name in PRESETS.values()):raise ValueError('Augmentor integration files already exist. No files were replaced.')
        # Fresh DSH profiles include explanatory comments followed by []. Keep
        # those comments, but remove the empty flow list before appending rows.
        meaningful='\n'.join(line for line in text.splitlines() if not line.lstrip().startswith('#')).strip()
        empty_profile=meaningful in ('', '[]')
        if empty_profile:text='\n'.join(line for line in text.splitlines() if line.strip()!='[]')+'\n'
        if not empty_profile and not any(line.startswith('- ') for line in text.splitlines()):raise ValueError('This profile composition format needs manual migration.')
        stage=Path(tempfile.mkdtemp(prefix='.augmentor-stage-',dir=profile));made=[]
        try:
            plugin=stage/'browser';(plugin/'dist').mkdir(parents=True)
            shutil.copy2(ROOT/'apps/browser/plugin/dist/index.js',plugin/'dist/index.js')
            shutil.copy2(ROOT/'apps/browser/plugin/package.json',plugin/'package.json')
            # A source checkout may be group-writable. New private integration
            # assets must not inherit that permission from copy2.
            for asset in (plugin/'dist/index.js',plugin/'package.json'):asset.chmod(0o600)
            if sys.platform == 'win32':
                bind_windows_browser(plugin/'dist/index.js', Path(p['modules']), ROOT/'node_modules')
            else:
                dependency=plugin/'node_modules';(dependency/'@deepseek-ai').mkdir(parents=True)
                for name in ('dsh-tools','schemastery'):link_directory(dependency/'@deepseek-ai'/name,Path(p['modules'])/'@deepseek-ai'/name)
                link_directory(dependency/'ws',ROOT/'node_modules/ws')
            if previous:
                old_target=profile/('augmentor-product.before-'+uuid.uuid4().hex);target.rename(old_target)
                for old_path,value in old_presets.items():atomic(old_target/'presets'/old_path.parent.name/old_path.name,value)
            stage.rename(target);made.append(target)
            for surface,name in PRESETS.items():
                directory=presets/name;directory.mkdir(parents=True,mode=0o700,exist_ok=bool(previous))
                if not previous:made.append(directory)
                entries=personal_agent_entries(p['dshVersion'])
                # JSON is a YAML subset and preserves arbitrary paths without
                # shell expansion, YAML tags or manual quoting.
                atomic(directory/'preset.yml',HEADER+json.dumps({'name':'Augmentor '+surface.title(),'description':'Augmentor product integration '+VERSION})+'\n')
                atomic(directory/'agent.cordis.yml',HEADER+json.dumps(entries,indent=2)+'\n')
            secret=home/'augmentor-product-token'
            if secret.exists() or secret.is_symlink():product_token(secret)
            else:product_token(secret,create=True);made.append(secret)
            backup=profile/('cordis.patch.yml.before-augmentor-'+uuid.uuid4().hex)
            if patch.exists():shutil.copy2(patch,backup)
            additions=[{'id':'augmentor-product','name':str(ROOT/'adapters/dsh-product/index.mjs')},{'id':'augmentor-product-browser','name':str(target/'browser/dist/index.js'),'config':{'agentPreset':PRESETS['browser'],'chatDir':str(Path(os.environ.get('AUGMENTOR_DSH_WORKSPACE_ROOT',Path.home()))/'Augmentor Browser DSH'),'deleteAfterDays':0}},{'id':'augmentor-product-prompts','name':str(ROOT/'adapters/dsh-prompt-library/lib/index.js')}]
            if p['dshVersion']==MODERN_DSH:
                for surface,name in PRESETS.items():
                    additions.append({'id':'augmentor-preset-'+surface,'name':str(modules/'@deepseek-ai/dsh-agent-preset/lib/index.js'),
                                      'config':{'id':name,'name':'Augmentor '+surface.title(),'description':'Augmentor product integration '+VERSION,'plugins':personal_agent_entries(MODERN_DSH)}})
            if p.get('existingPromptPlugin'):additions=[row for row in additions if row['id']!='augmentor-product-prompts']
            # Append one top-level patch without rewriting existing expressions.
            if digest(patch)!=p['patchHash']:raise ValueError('DSH composition changed during installation. No existing configuration was replaced.')
            entry='- insert: '+json.dumps(additions)
            ownership={'version':VERSION,'files':{n:digest(target/n) for n in ('browser/dist/index.js','browser/package.json')},'presets':{n:{f:digest(presets/n/f) for f in ('preset.yml','agent.cordis.yml')} for n in PRESETS.values()},'patchEntry':entry}
            atomic(target/'ownership.json',json.dumps(ownership,indent=2)+'\n')
            atomic(patch,text.replace(previous['patchEntry'],entry) if previous else text.rstrip()+'\n'+HEADER+entry+'\n')
            self.pending=None
            return {'installed':True,'restartRequired':True,'message':'Integration installed. Restart DSH, then check the connection again.'}
        except Exception:
            for path in reversed(made):shutil.rmtree(path) if path.is_dir() else path.unlink(missing_ok=True)
            if old_target:
                old_target.rename(target)
                for path,value in old_presets.items():atomic(path,value)
            if stage.exists():shutil.rmtree(stage)
            raise
    def save(self,token,managed=None):
        p=self.checked(token)
        if not p['installed']:raise ValueError('Install the integration and check the running DSH host before saving.')
        saved=json.loads(configuration().read_text()) if configuration().exists() else {}
        previous=saved.get('dsh',{})
        if managed is None and all(previous.get(key)==p[key] for key in ('endpoint','home')):
            managed=previous.get('managed')
        saved['dsh']={k:p[k] for k in ('endpoint','home')};saved['dsh']['version']=VERSION
        if managed is not None:saved['dsh']['managed']=managed
        atomic(configuration(),json.dumps(saved,indent=2)+'\n');self.pending=None
        return {'saved':True,'reconnect':True}
    def call(self,method,p):
        with self.lock:return self.dispatch(method,p)
    def dispatch(self,method,p):
        if method=='dsh.describe':return describe()
        if method=='dsh.check':return self.check(p)
        if method=='dsh.install':return self.install(p.get('token'))
        if method=='dsh.save':return self.save(p.get('token'))
        raise ValueError('Unsupported DSH setup operation')
