# Copyright © 2026 Manolo Remiddi · SPDX-License-Identifier: LicenseRef-Augmentor-MIT-Resale-1.0
import importlib.util,os,tempfile,unittest
from pathlib import Path
from unittest.mock import patch
from augmentor_linux.preferences import Preferences
spec=importlib.util.spec_from_file_location('surface',Path(__file__).resolve().parents[1]/'services/surface/browser.py');surface=importlib.util.module_from_spec(spec);spec.loader.exec_module(surface)
class SurfacePreferences(unittest.TestCase):
    def test_shared_thinking_choice_roundtrips_and_rejects_non_boolean_values(self):
        with tempfile.TemporaryDirectory() as temp,patch.dict(os.environ,{'AUGMENTOR_PI_CONFIG':temp,'AUGMENTOR_WINDOW_ID':'main'}),patch('augmentor_linux.dictation.request'):
            original=surface.appearance()['values']
            self.assertIs(original['expandThinking'],True)
            self.assertIs(surface.appearance({**original,'expandThinking':False})['values']['expandThinking'],False)
            self.assertIs(Preferences().values['expand_thinking'],False)
            preferences=Preferences();preferences.values['expand_thinking']=True;preferences.save()
            self.assertIs(surface.appearance()['values']['expandThinking'],True)
            for invalid in ('false',0,None):
                with self.subTest(invalid=invalid),self.assertRaises(ValueError):surface.appearance({**original,'expandThinking':invalid})
                self.assertIs(Preferences().values['expand_thinking'],True)
    def test_shared_colours_preserve_model_voice_and_placement(self):
        with tempfile.TemporaryDirectory() as temp,patch.dict(os.environ,{'AUGMENTOR_PI_CONFIG':temp,'AUGMENTOR_WINDOW_ID':'main','AUGMENTOR_DICTATION_STATE':temp+'/dictation'}):
            prefs=Preferences();prefs.values.update(harness='pi',voice_pause_ms=1100,placement={'sentinel':True});prefs.save()
            before=surface.appearance();values={**before['values'],'theme':'light','accentHue':32,'neutBright':-3}
            after=surface.appearance(values);self.assertEqual(after['values']['accentHue'],32);self.assertEqual(after['tokens']['--text'],'#152b2c')
            loaded=Preferences().values;self.assertEqual(loaded['harness'],'pi');self.assertEqual(loaded['voice_pause_ms'],1100);self.assertEqual(loaded['placement'],{'sentinel':True})
            with self.assertRaises(ValueError):surface.appearance({**values,'neutBright':999})
            self.assertEqual(Preferences().values,loaded)
            from augmentor_linux.dictation import request
            request('shutdown',start=False)
    def test_improvement_uses_native_adapter_and_shared_template_without_submission(self):
        with patch('augmentor_linux.adapters.dsh.DshAdapter') as adapter,patch('augmentor_linux.prompt_client.PromptClient') as prompts:
            prompts.return_value.call.return_value={'improvement':{'content':'Shared template'}}
            adapter.return_value.improve_prompt.return_value={'kind':'rewrite','text':'Better'}
            self.assertEqual(surface.request({'action':'improve','text':'Draft','selection':{'provider':'fixture','model':'model'}})['text'],'Better')
            adapter.return_value.improve_prompt.assert_called_once_with('Draft','Shared template',{'provider':'fixture','model':'model'})
            adapter.return_value.call.assert_not_called()

    def test_bundled_default_only_for_new_supported_profiles(self):
        from augmentor_linux import preferences
        import json
        with tempfile.TemporaryDirectory() as temp, patch.dict(os.environ, {
                'AUGMENTOR_PI_CONFIG':temp, 'AUGMENTOR_WINDOW_ID':'main',
                'AUGMENTOR_AH_CONNECTION':''}), patch.object(preferences,'legacy_dsh_configured',return_value=False):
            root=Path(temp)
            (root/'dsh').mkdir()
            (root/'scripts').mkdir()
            (root/'dsh/payload.json').write_text('{}')
            for platform,helper in [('linux','setup-linux.py'),('win32','setup-windows.py'),('darwin','setup-macos.py')]:
                self.assertFalse(preferences.bundled_dsh_default(root,platform))
                (root/'scripts'/helper).touch()
                self.assertTrue(preferences.bundled_dsh_default(root,platform))
            self.assertFalse(preferences.bundled_dsh_default(root,'unsupported'))
            with patch.object(preferences,'bundled_dsh_default',return_value=True):
                self.assertEqual(Preferences().values['harness'],'dsh')
                for engine in ('pi','ah','codex','dsh'):
                    (root/'appearance.json').write_text(json.dumps({'harness':engine}))
                    self.assertEqual(Preferences().values['harness'],engine)
