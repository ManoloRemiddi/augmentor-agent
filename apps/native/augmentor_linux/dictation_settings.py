# Copyright © 2026 Manolo Remiddi · SPDX-License-Identifier: LicenseRef-Augmentor-MIT-Resale-1.0
"""Handy's familiar controls, hosted in Augmentor's appearance and lifecycle."""
import threading
from PySide6.QtCore import Signal, QTimer
from PySide6.QtWidgets import QDialog,QVBoxLayout,QHBoxLayout,QLabel,QPushButton,QCheckBox,QComboBox,QLineEdit,QSpinBox,QScrollArea,QWidget,QMessageBox
from . import dictation
from .dictation_settings_data import snapshot as settings_snapshot
from .voice_button import VoiceButton


class DictationSettingsDialog(QDialog):
    completed=Signal(object,object)
    def __init__(self,window):
        super().__init__(window);self.busy=False;self.snapshot={};self.closed=False;self.dirty=False;self.saved_revision=None;self.model_rows={}
        self.setWindowTitle('System dictation · Powered by Handy');self.resize(460,480)
        self.activation_error = ''
        self.completed.connect(self.receive);outer=QVBoxLayout(self);scroll=QScrollArea();scroll.setWidgetResizable(True);body=QWidget();layout=QVBoxLayout(body);scroll.setWidget(body);outer.addWidget(scroll)
        # QScrollArea otherwise paints the system's white viewport beneath a
        # dark inherited label palette. Keep the hosted form on the app surface.
        body.setObjectName('dictationBody')
        background=dictation.theme(window.preferences.values)['background']
        self.link_colour=dictation.theme(window.preferences.values)['accent']
        scroll.setStyleSheet(f'QScrollArea {{background:{background};border:0;}} QWidget#dictationBody {{background:{background};}}')
        identity=QHBoxLayout();orb=VoiceButton(self);orb.configure(window.accent,window.preferences.values['animation']);orb.setEnabled(False)
        identity.addWidget(orb);identity.addWidget(QLabel('Handy\nLocal speech-to-text, built into Augmentor'));layout.addLayout(identity)
        self.enabled=QCheckBox('Enable system dictation');layout.addWidget(self.enabled)
        self.note=QLabel('Loading…');self.note.setWordWrap(True);layout.addWidget(self.note)
        self.check_field=QLineEdit()
        self.check_field.setAccessibleName('Test dictation')
        self.check_field.setClearButtonEnabled(True)
        self.check_field.setEnabled(False)
        layout.addWidget(self.check_field)
        self.check_hint=QLabel()
        self.check_hint.setWordWrap(True)
        layout.addWidget(self.check_hint)
        layout.addWidget(QLabel('Activation shortcut'));self.shortcut=QLineEdit();layout.addWidget(self.shortcut)
        self.activation=QComboBox();self.activation.addItem('Hold to talk','push_to_talk');self.activation.addItem('Press to start / stop','toggle');layout.addWidget(self.activation)
        layout.addWidget(QLabel('Transcription model'));self.models=QComboBox();layout.addWidget(self.models)
        buttons=QHBoxLayout();self.download=QPushButton('Download');self.select=QPushButton('Use model');buttons.addWidget(self.download);buttons.addWidget(self.select);layout.addLayout(buttons)
        self.terms=QLabel();self.terms.setWordWrap(True);self.terms.setOpenExternalLinks(True);layout.addWidget(self.terms)
        layout.addWidget(QLabel('Microphone'));self.microphone=QComboBox();layout.addWidget(self.microphone)
        layout.addWidget(QLabel('Recognition language'));self.language=QComboBox();layout.addWidget(self.language)
        self.translate=QCheckBox('Translate to English (supported models)');layout.addWidget(self.translate)
        layout.addWidget(QLabel('Insert text'));self.paste=QComboBox()
        for label,value in [('Paste · Ctrl+V','ctrl_v'),('Terminal paste · Ctrl+Shift+V','ctrl_shift_v'),('Paste · Shift+Insert','shift_insert'),('Type directly','direct'),('Copy only','none')]:self.paste.addItem(label,value)
        layout.addWidget(self.paste)
        self.clipboard=QCheckBox('Leave transcription on the clipboard');layout.addWidget(self.clipboard)
        layout.addWidget(QLabel('Recordings to keep'));self.history=QSpinBox();self.history.setRange(0,100);layout.addWidget(self.history)
        self.save=QPushButton('Save dictation settings');layout.addWidget(self.save)
        details=QLabel('Use the saved shortcut in any text field. Hold and release to dictate, or press twice in toggle mode. Escape or × cancels.\n\nThe recording pill uses your Augmentor colours and animated circle. Model files are downloaded separately and remain on this computer.');details.setWordWrap(True);layout.addWidget(details)
        self.cancel=QPushButton('Cancel dictation');layout.addWidget(self.cancel)
        self.cancel_download=QPushButton('Cancel download');layout.addWidget(self.cancel_download)
        self.reload=QPushButton('Reload saved settings');layout.addWidget(self.reload)
        done=QPushButton('Done');done.clicked.connect(self.accept);outer.addWidget(done)
        self.enabled.clicked.connect(lambda value:self.run('enable',{'enabled':value}))
        self.save.clicked.connect(lambda:self.run('settings',{'revision':self.saved_revision,'values':{'shortcut':self.shortcut.text(),'activation':self.activation.currentData(),'microphone':self.microphone.currentData(),'language':self.language.currentData() or 'auto','translate':self.translate.isChecked(),'paste_method':self.paste.currentData(),'clipboard':'copy_to_clipboard' if self.clipboard.isChecked() else 'dont_modify','history_limit':self.history.value(),'retention':'preserve_limit'}}))
        self.download.clicked.connect(self.download_model)
        self.select.clicked.connect(lambda:self.run('model.select',{'id':self.models.currentData()}))
        self.cancel.clicked.connect(lambda:self.run('cancel'))
        self.cancel_download.clicked.connect(lambda:self.run('model.cancel',{'id':self.models.currentData()}))
        self.reload.clicked.connect(self.reload_settings)
        self.shortcut.textEdited.connect(self.mark_dirty)
        for control in (self.activation,self.microphone,self.language,self.paste):control.activated.connect(self.mark_dirty)
        for control in (self.translate,self.clipboard):control.clicked.connect(self.mark_dirty)
        self.history.valueChanged.connect(self.mark_dirty)
        self.models.currentIndexChanged.connect(self.show_terms)
        self.timer=QTimer(self);self.timer.setInterval(2000);self.timer.timeout.connect(self.refresh);self.timer.start()
        self.finished.connect(self.finish);self.refresh()

    def finish(self,_):
        self.closed=True
        self.timer.stop()
        self.check_field.clear()

    def mark_dirty(self,*_):self.dirty=True

    def reload_settings(self):
        if self.busy:return
        self.dirty=False;self.models.setCurrentIndex(-1);self.refresh()

    def show_terms(self,*_):
        import html
        row=self.model_rows.get(self.models.currentData(),{})
        url=row.get('model_card','https://handy.computer')
        link_style=' style="color:'+self.link_colour+'"'
        self.terms.setText(html.escape(row.get('license','Publisher terms'))+' · <a'+link_style+' href="'+html.escape(url,quote=True)+'">Model card and terms</a>'+('<br><a'+link_style+' href="'+html.escape(row['base_model_card'],quote=True)+'">Original model terms</a>' if row.get('base_model_card') else ''))

    def download_model(self):
        row=self.model_rows.get(self.models.currentData(),{})
        answer=QMessageBox.question(self,'Download model',f"Download {row.get('name','this model')} ({row.get('size_mb','?')} MB)?\n\nReview the linked model card and original model terms first. Model licenses are separate from Handy's software license.",QMessageBox.StandardButton.Yes|QMessageBox.StandardButton.No,QMessageBox.StandardButton.No)
        if answer==QMessageBox.StandardButton.Yes:self.run('model.download',{'id':self.models.currentData(),'terms_reviewed':True})

    def run(self,method,params=None):
        if self.busy or self.closed:return
        self.busy=True
        self.operation=method
        for item in (self.enabled,self.save,self.download,self.select,self.cancel,self.cancel_download,self.reload):item.setEnabled(False)
        if method!='status':
            for item in (self.shortcut,self.activation,self.microphone,self.language,self.translate,self.paste,self.clipboard,self.history,self.models):item.setEnabled(False)
        def work():
            try:
                value=settings_snapshot(method,params);error=None
            except Exception as problem:value=None;error=str(problem)
            if not self.closed:self.completed.emit(value,error)
        threading.Thread(target=work,daemon=True).start()

    def refresh(self):self.run('status')

    def receive(self,value,error):
        self.busy=False
        for item in (self.enabled,self.save,self.download,self.select,self.cancel,self.cancel_download,self.reload,self.shortcut,self.activation,self.microphone,self.language,self.translate,self.paste,self.clipboard,self.history,self.models):item.setEnabled(True)
        if error:
            self.check_field.setEnabled(False)
            if self.operation=='enable':
                self.activation_error=error
                self.enabled.setChecked(bool(self.snapshot.get('enabled')))
            self.note.setText(error)
            return
        if self.operation=='settings':self.dirty=False
        self.snapshot=value['status'];s=self.snapshot.get('settings',{})
        enabled=self.snapshot['enabled']
        self.enabled.setChecked(enabled)
        phase=self.snapshot['phase']
        shortcut=self.snapshot.get('shortcut_description') or s.get('shortcut','')
        state='Configured' if phase=='ready' else phase.replace('-',' ').capitalize()
        self.note.setText(self.snapshot.get('error') or self.snapshot.get('shortcut_warning')
                          or state+(' · '+shortcut if shortcut else ''))
        # Keep focus while Handy records and pastes, including during status polls.
        testable=enabled and phase in ('ready','recording','transcribing')
        self.check_field.setEnabled(testable)
        self.check_field.setPlaceholderText('Test dictation here')
        if testable:
            instruction=(f'Press {shortcut} to start and again to stop.' if s.get('activation')=='toggle'
                         else f'Hold {shortcut} while speaking, then release.')
            self.check_hint.setText(f'Click the test field. {instruction} Check that your words appear. '
                                    'This field sends nothing to chat. Handy history settings still apply.')
        else:
            self.check_hint.setText('Select an installed model to test dictation.' if enabled
                                    else 'Enable system dictation to try the shortcut.')
        if self.snapshot['enabled'] or self.operation=='enable':
            self.activation_error=''
        elif self.activation_error:
            self.note.setText(self.activation_error)
        if not self.dirty:
            self.shortcut.setText(s.get('shortcut') or self.snapshot.get('saved_shortcut',''))
            index=self.activation.findData(s.get('activation','push_to_talk'));self.activation.setCurrentIndex(max(0,index))
            self.saved_revision=self.snapshot.get('revision')
        selected=self.models.currentData() or s.get('model');self.models.clear()
        self.model_rows={row['id']:row for row in value['models']}
        for model in value['models']:
            detail='Installed' if model['installed'] else ('Downloading' if model['downloading'] else str(model['size_mb'])+' MB')
            self.models.addItem(model['name']+' · '+detail,model['id'])
        self.models.setCurrentIndex(max(0,self.models.findData(selected)))
        if not self.dirty and value['models']:
            self.microphone.clear();self.language.clear()
            self.microphone.addItem('System default',None)
            for device in value['devices']:self.microphone.addItem(device['name'],device['name'])
            self.microphone.setCurrentIndex(max(0,self.microphone.findData(s.get('microphone'))))
            self.language.addItem('Automatic','auto')
            languages=sorted({language for model in value['models'] for language in model['languages']})
            for language in languages:self.language.addItem(language,language)
            self.language.setCurrentIndex(max(0,self.language.findData(s.get('language','auto'))))
            self.translate.setChecked(s.get('translate',False));self.paste.setCurrentIndex(max(0,self.paste.findData(s.get('paste_method','ctrl_v'))))
            self.clipboard.setChecked(s.get('clipboard','copy_to_clipboard')=='copy_to_clipboard');self.history.setValue(s.get('history_limit',5))
            self.dirty=False
        self.show_terms()
        for item in (self.save,self.download,self.select,self.cancel,self.cancel_download,self.shortcut,self.activation,self.microphone,self.language,self.translate,self.paste,self.clipboard,self.history,self.models):item.setEnabled(self.snapshot['enabled'])
