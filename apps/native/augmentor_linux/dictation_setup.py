# Copyright © 2026 Manolo Remiddi · SPDX-License-Identifier: LicenseRef-Augmentor-MIT-Resale-1.0
"""Non-blocking first-run setup for the packaged desktop."""
import html
import threading
import time

from PySide6.QtCore import QObject, QTimer, Qt, Signal
from PySide6.QtWidgets import QMessageBox
from shiboken6 import isValid

from .dictation import request
from .dictation_shortcuts import shortcut_warning


class DictationSetup(QObject):
    finished = Signal(object, str)

    def __init__(self, window):
        super().__init__(window)
        self.window = window
        self.finished.connect(self.receive)
        self.timer = QTimer(self)
        self.timer.setSingleShot(True)
        self.timer.timeout.connect(self.poll)
        self.deadline = None

    def run(self, params, method='first_run'):
        def work():
            try:
                result, error = request(method, params, timeout=100), ''
                if result.get('enabled') or result.get('setup') == 'ready':
                    binding = result.get('shortcut') or result.get('settings', {}).get('shortcut')
                    result['shortcut_warning'] = shortcut_warning(binding)
            except Exception as exc:
                result, error = {}, str(exc)
            if isValid(self):
                self.finished.emit(result, error)
        threading.Thread(target=work, daemon=True).start()

    def poll(self):
        if time.monotonic() >= self.deadline:
            self.window.set_status('Check the model download in System dictation · Handy')
            return
        self.run({'waiting': True, 'id': self.model_id})

    def receive(self, result, error):
        if error:
            self.window.set_status('Handy setup needs attention')
            if 'Accessibility' in error:
                self.ask('Allow typing on this Mac',
                         'Turn on <b>Augmentor Agent Desktop</b> in System Settings → Privacy &amp; Security → Accessibility. If an update left an older approval, remove that entry and add the current app from Applications. '
                         'Then return here to finish. Allow microphone access when macOS asks.',
                         'Finish setup', {})
            else:
                QMessageBox.warning(self.window, 'System dictation · Handy', error)
            return
        if result.get('shortcut_warning'):
            self.window.set_status(result['shortcut_warning'])
            return
        step = result.get('setup')
        if step == 'ready':
            self.window.set_status('Handy configured · ' + result['shortcut'] + ' · Try it in System dictation')
        elif step == 'waiting':
            if self.deadline is None:
                self.deadline = time.monotonic() + 3600
                self.window.set_status('Preparing the local Handy speech model…')
            self.model_id = result['id']
            self.timer.start(2500)
        elif step == 'download':
            row = result['model']
            terms = ' · '.join('<a href="' + html.escape(row[key], quote=True) + '">' + label + '</a>'
                               for key, label in [('model_card', 'Model terms'), ('base_model_card', 'Original terms')]
                               if row.get(key, '').startswith('https://'))
            self.ask('Set up local dictation',
                     f"Download {html.escape(row['name'])} ({int(row['size_mb'])} MB) and enable the system shortcut? "
                     "Handy transcribes on this computer when you use the shortcut. You can turn it off in System dictation."
                     f"<br><br>Review {html.escape(row['license'])}<br>{terms}",
                     'Download and enable', {'id': row['id'], 'terms_reviewed': True})

    def ask(self, title, text, label, params):
        box = QMessageBox(self.window)
        box.setWindowTitle(title)
        box.setTextFormat(Qt.TextFormat.RichText)
        box.setTextInteractionFlags(Qt.TextInteractionFlag.TextBrowserInteraction)
        box.setText(text)
        accept = box.addButton(label, QMessageBox.ButtonRole.AcceptRole)
        skip = box.addButton('Keep off', QMessageBox.ButtonRole.RejectRole)
        box.setDefaultButton(skip)
        box.setEscapeButton(skip)
        box.exec()
        self.run(params if box.clickedButton() is accept else {'decline': True})
