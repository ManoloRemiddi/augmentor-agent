# Copyright © 2026 Manolo Remiddi · SPDX-License-Identifier: LicenseRef-Augmentor-MIT-Resale-1.0
"""Shared Desktop and Browser preview channel. No silent installer execution."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

from PySide6.QtCore import Qt, QTimer, QUrl
from PySide6.QtGui import QDesktopServices
from PySide6.QtWidgets import QCheckBox, QDialog, QLabel, QPushButton, QVBoxLayout
from . import __version__
from .ui_scale import px

ROOT = Path(__file__).resolve().parents[3]


def request(action, **fields):
    node = ROOT / ('node/node.exe' if os.name == 'nt' else 'node/bin/node')
    env = {k:v for k,v in os.environ.items() if k.upper() not in
           {'NODE_OPTIONS','NODE_PATH','NODE_TLS_REJECT_UNAUTHORIZED','NODE_EXTRA_CA_CERTS'}}
    try:
        if not node.is_file() and not (ROOT/'release.json').exists():
            node = shutil.which('node') or node
        result = subprocess.run([str(node), str(ROOT/'apps/browser/shared/updates.mjs'),
                                 json.dumps(dict(action=action, **fields))],
                                capture_output=True, timeout=5500 if action=='download' else 25,
                                env=env, check=True, creationflags=getattr(subprocess,'CREATE_NO_WINDOW',0))
        data = json.loads(result.stdout)
        if data.get('running') == __version__ or data.get('error'):
            return data
    except (OSError, ValueError, subprocess.SubprocessError):
        pass
    return {'error':'Update service unavailable. Check your installation and try again.'}


def start_schedule(window):
    def schedule():
        if not window.controller or window.controller.closed:
            return
        try:
            if (Path.home()/'.augmentor/updates/weekly').read_text()!='yes':
                return
        except OSError:
            return
        def notice(result):
            window.available_version = result.get('version') if result.get('available') else None
        window.call_in_background(lambda: request('schedule'), notice)
    timer = QTimer(window)
    timer.timeout.connect(schedule)
    timer.start(6 * 3600 * 1000)
    QTimer.singleShot(30000, window, schedule)


class UpdatesDialog(QDialog):
    def __init__(self,window):
        super().__init__(window)
        self.owner=window
        self.setWindowTitle('Versions & updates')
        self.resize(px(self,410),px(self,420))
        layout=QVBoxLayout(self)
        self.busy=False
        self.result={}
        def label(text):
            widget=QLabel(text)
            widget.setWordWrap(True)
            widget.setTextFormat(Qt.TextFormat.PlainText)
            widget.setTextInteractionFlags(Qt.TextInteractionFlag.TextSelectableByMouse)
            layout.addWidget(widget)
            return widget
        self.info=label(f'Augmentor Agent {__version__} · '+{'darwin':'macOS','win32':'Windows'}.get(sys.platform,'Linux'))
        self.components=label('Harness · '+str(getattr(window.controller,'harness','')).upper())
        if getattr(window.controller,'harness',None) in ('pi','ah'):
            def describe():
                try:return window.controller.client.call('host.describe')
                except Exception:return {}
            def details(host):
                if host:
                    self.components.setText(f"Pi {host.get('piVersion','unknown')} · Runtime {host.get('version','unknown')} · {host.get('protocol','unknown')}")
            window.call_in_background(describe,details)
        self.message=label('Reading saved update status…')
        self.check=QPushButton('Check for updates')
        self.weekly=QCheckBox('Check weekly while Augmentor is open')
        self.download=QPushButton('Download update')
        self.download.hide()
        for widget in (self.check,self.download,self.weekly):layout.addWidget(widget)
        label('Checks contact augmentoragent.com, which can see your IP address. No conversations or device identifiers are sent. Downloads come from GitHub. Installation requires your approval.')
        self.guide=QPushButton('Installation and backup guide')
        self.guide.clicked.connect(self.open_guide)
        layout.addWidget(self.guide)
        self.done_button=QPushButton('Done')
        self.done_button.clicked.connect(self.accept)
        layout.addWidget(self.done_button)
        self.check.clicked.connect(lambda:self.run('check'))
        self.weekly.clicked.connect(lambda enabled:self.run('weekly',enabled=enabled))
        self.download.clicked.connect(self.get_update)
        self.run('status')

    def open_guide(self):
        page={'darwin':'macos.html','win32':'windows.html'}.get(sys.platform,'docs.html#install')
        QDesktopServices.openUrl(QUrl('https://augmentoragent.com/'+page))

    def get_update(self):
        self.run('download',version=self.result['version'],issued=self.result['issued'])

    def run(self,action,**fields):
        if self.busy:return
        if not self.owner.controller:
            self.message.setText('Open Augmentor to check for updates.')
            return
        self.busy=True
        for button in (self.check,self.weekly,self.download,self.done_button):button.setEnabled(False)
        if action=='download':self.message.setText('Downloading and verifying the installer. Keep this window open.')
        elif action=='check':self.message.setText('Checking the preview channel…')
        self.owner.call_in_background(lambda:request(action,**fields),self.show_result)

    def show_result(self,data):
        self.busy=False
        for button in (self.check,self.weekly,self.download,self.done_button):button.setEnabled(True)
        if data.get('error'):
            self.message.setText(data['error'])
            self.weekly.setChecked(self.result.get('weekly',False))
            self.download.hide()
            return
        self.result=data
        self.weekly.setChecked(data['weekly'])
        self.message.setText(data['message'])
        self.download.setVisible(data['available'] and not data.get('folder'))
        if data['available']:
            self.download.setText(f"Download {data['version']} · {data['size']/1e6:.0f} MB")
        if data.get('folder'):
            directory=Path.home()/'Downloads'/data['folder']
            QDesktopServices.openUrl(QUrl.fromLocalFile(str(directory)))

    def reject(self):
        if not self.busy:super().reject()
