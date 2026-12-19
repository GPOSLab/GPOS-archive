"""Disposable tests for the proposed GPOS Universal APK Builder source-intake socket."""
import contextlib
import copy
import hashlib
import io
import json
from pathlib import Path
import tempfile
import unittest
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import apk_intake as ab

APP='''plugins { id 'com.android.application' }
android {
  namespace 'com.gpos.sample'
  compileSdk 35
  defaultConfig { applicationId 'com.gpos.sample'; minSdk 28; targetSdk 35 }
  productFlavors { lab01 { dimension 'generation' } lab02 { dimension 'generation' } }
  compileOptions { sourceCompatibility JavaVersion.VERSION_17; targetCompatibility JavaVersion.VERSION_17 }
}
dependencies { implementation 'androidx.core:core:1.13.1' }
'''
ROOT="plugins { id 'com.android.application' version '8.7.3' apply false }\n"
SETTINGS="pluginManagement { repositories { google(); mavenCentral() } }\ninclude ':app'\n"

class AdmissionTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory(prefix='gpos-apk-intake-')
        self.addCleanup(self.temp.cleanup)
        self.root=Path(self.temp.name)
        self.project=self.root/'project';(self.project/'app').mkdir(parents=True)
        for name,content in {'app/build.gradle':APP,'build.gradle':ROOT,'settings.gradle':SETTINGS}.items():
            (self.project/name).write_text(content)
        self.spec={
          'schema':ab.SCHEMA,'project_id':'gpos-sample','source':{
             'kind':'gradle-groovy','root':'project',
             'pins':self._pins()
          },
          'expected':{'application_id':'com.gpos.sample','compile_sdk':35,'min_sdk':28,'target_sdk':35,'java':17,'agp':'8.7.3','dependencies':['androidx.core:core:1.13.1']},
          'request':{'road':'auto','variant':'lab01Debug','build_authorized':False,'release_authorized':False},
          'ufo_inputs':[]
        }
    def _pins(self):return {p:ab.sha256(self.project/p) for p in ab.GRADLE_FILES}
    def run_ok(self,spec=None):
        result,code=ab.inspect(self.root,spec if spec is not None else self.spec)
        self.assertEqual(code,0,result)
        self.assertEqual(result['decision'],'STATIC_ADMISSION_PASS_ONLY')
        return result
    def fails(self,fn,code):
        with self.assertRaises(ab.IntakeError) as e:fn()
        self.assertEqual(e.exception.code,code)

    def test_standard_admission(self):
        r=self.run_ok(); self.assertFalse(r['build_executed']);self.assertFalse(r['release_authorized']);self.assertFalse(r['apk_generated'])
    def test_requirements_are_explicit(self):
        r=self.run_ok();self.assertEqual(r['parsed']['compile_sdk'],35);self.assertEqual(r['parsed']['dependencies'],['androidx.core:core:1.13.1'])
    def test_no_implicit_sdk(self):
        s=copy.deepcopy(self.spec);s['expected']['compile_sdk']=34
        r,code=ab.inspect(self.root,s);self.assertEqual(code,3);self.assertFalse(r['checks']['compile_sdk'])
    def test_no_implicit_java_target(self):
        (self.project/'app/build.gradle').write_text(APP.replace('targetCompatibility JavaVersion.VERSION_17',''))
        self.spec['source']['pins']=self._pins()
        r,code=ab.inspect(self.root,self.spec);self.assertEqual(code,3);self.assertFalse(r['checks']['java_target'])
    def test_target_sdk_mismatch(self):
        s=copy.deepcopy(self.spec);s['expected']['target_sdk']=34
        r,code=ab.inspect(self.root,s);self.assertEqual(code,3);self.assertFalse(r['checks']['target_sdk'])
    def test_missing_android_app_plugin(self):
        (self.project/'app/build.gradle').write_text(APP.replace("id 'com.android.application'", "id 'com.android.library'"))
        self.spec['source']['pins']=self._pins()
        r,code=ab.inspect(self.root,self.spec);self.assertEqual(code,3);self.assertFalse(r['checks']['android_app_plugin'])
    def test_lists_as_port_rejected_not_crash(self):
        s=copy.deepcopy(self.spec);s['ufo_inputs']=[{'port':['x'],'path':'app/build.gradle','sha256':'0'*64}]
        self.fails(lambda:ab.inspect(self.root,s),'BAD_UFO_PORT')
    def test_missing_project_root_type(self):
        s=copy.deepcopy(self.spec);s['source']['root']=['project']
        self.fails(lambda:ab.inspect(self.root,s),'BAD_SCHEMA')
    def test_agp_mismatch(self):
        s=copy.deepcopy(self.spec);s['expected']['agp']='8.8.1';r,code=ab.inspect(self.root,s);self.assertEqual(code,3);self.assertFalse(r['checks']['agp'])
    def test_dependency_mismatch(self):
        s=copy.deepcopy(self.spec);s['expected']['dependencies'].append('org.bouncycastle:bcpkix-jdk18on:1.80')
        r,code=ab.inspect(self.root,s);self.assertEqual(code,3);self.assertFalse(r['checks']['dependencies'])
    def test_variant_mismatch(self):
        s=copy.deepcopy(self.spec);s['request']['variant']='lab03Debug'
        r,code=ab.inspect(self.root,s);self.assertEqual(code,3);self.assertFalse(r['checks']['variant'])
    def test_production_release_denied(self):
        s=copy.deepcopy(self.spec);s['request']['release_authorized']=True
        self.fails(lambda:ab.inspect(self.root,s),'AUTHORITY_HOLD')
    def test_real_build_denied(self):
        s=copy.deepcopy(self.spec);s['request']['build_authorized']=True
        self.fails(lambda:ab.inspect(self.root,s),'AUTHORITY_HOLD')
    def test_modified_source_fails_closed(self):
        (self.project/'settings.gradle').write_text(SETTINGS+'\n// mutated')
        self.fails(lambda:ab.inspect(self.root,self.spec),'SOURCE_HASH_MISMATCH')
    def test_missing_source_fails_closed(self):
        (self.project/'app/build.gradle').unlink()
        self.fails(lambda:ab.inspect(self.root,self.spec),'MISSING_SOURCE')
    def test_wrong_pin_length(self):
        s=copy.deepcopy(self.spec);s['source']['pins']['build.gradle']='A'*64
        self.fails(lambda:ab.inspect(self.root,s),'BAD_SCHEMA')
    def test_path_traversal(self):
        s=copy.deepcopy(self.spec);s['source']['root']='../project'
        self.fails(lambda:ab.inspect(self.root,s),'UNSAFE_PATH')
    def test_absolute_path(self):
        s=copy.deepcopy(self.spec);s['source']['root']='/etc'
        self.fails(lambda:ab.inspect(self.root,s),'UNSAFE_PATH')
    def test_symlink_directory(self):
        (self.root/'linked').symlink_to(self.project,target_is_directory=True)
        s=copy.deepcopy(self.spec);s['source']['root']='linked'
        self.fails(lambda:ab.inspect(self.root,s),'UNSAFE_PATH')
    def test_symlink_source_file(self):
        (self.project/'settings.gradle').unlink()
        (self.project/'settings.gradle').symlink_to(self.project/'build.gradle')
        self.fails(lambda:ab.inspect(self.root,self.spec),'UNSAFE_PATH')
    def test_legacy_engine_unavailable_hold(self):
        s=copy.deepcopy(self.spec);s['request']['road']='legacy-v099'
        r,code=ab.inspect(self.root,s);self.assertEqual(code,3);self.assertEqual(r['decision'],'HOLD_ORIGINAL_V099_SOURCE')
    def test_legacy_source_mode_hold(self):
        s=copy.deepcopy(self.spec);s['source']['kind']='legacy-v099';s['source']['pins']={}
        r,code=ab.inspect(self.root,s);self.assertEqual(code,3);self.assertEqual(r['code'],'LEGACY_ENGINE_UNVERIFIED')
    def test_port_unknown_rejected(self):
        s=copy.deepcopy(self.spec);s['ufo_inputs']=[{'port':'hacker.shell@1','path':'app/build.gradle','sha256':self.spec['source']['pins']['app/build.gradle']}]
        self.fails(lambda:ab.inspect(self.root,s),'BAD_UFO_PORT')
    def test_port_duplicate_rejected(self):
        a={'port':'cha.artwork@1','path':'app/build.gradle','sha256':self.spec['source']['pins']['app/build.gradle']}
        s=copy.deepcopy(self.spec);s['ufo_inputs']=[a,a]
        self.fails(lambda:ab.inspect(self.root,s),'BAD_UFO_PORT')
    def test_ufo_asset_hash_must_match(self):
        s=copy.deepcopy(self.spec);s['ufo_inputs']=[{'port':'cha.artwork@1','path':'app/build.gradle','sha256':'0'*64}]
        self.fails(lambda:ab.inspect(self.root,s),'SOURCE_HASH_MISMATCH')
    def test_ufo_verified_bytes_included(self):
        s=copy.deepcopy(self.spec);s['ufo_inputs']=[{'port':'cha.artwork@1','path':'app/build.gradle','sha256':self.spec['source']['pins']['app/build.gradle']}]
        r=self.run_ok(s);self.assertEqual(len(r['ufo_verified_inputs']),1)
    def test_stable_fingerprint_independent_of_pin_order(self):
        p=copy.deepcopy(self.spec);p['source']['pins']=dict(reversed(list(p['source']['pins'].items())))
        self.assertEqual(self.run_ok(p)['source_fingerprint'],self.run_ok()['source_fingerprint'])
    def test_unknown_fields_rejected(self):
        s=copy.deepcopy(self.spec);s['execute_shell']='rm -rf /'
        self.fails(lambda:ab.inspect(self.root,s),'BAD_SCHEMA')
    def test_unknown_source_kind_rejected(self):
        s=copy.deepcopy(self.spec);s['source']['kind']='windows-exe'
        self.fails(lambda:ab.inspect(self.root,s),'BAD_SCHEMA')
    def test_never_write_inside_workspace(self):
        spec=self.root/'case.json';spec.write_text(json.dumps(self.spec))
        with contextlib.redirect_stderr(io.StringIO()):
            c=ab.main(['--workspace',str(self.root),'--spec','case.json','--receipt',str(self.root/'out.json')])
        self.assertEqual(c,2);self.assertFalse((self.root/'out.json').exists())
    def test_external_receipt_new_only(self):
        spec=self.root/'case.json';spec.write_text(json.dumps(self.spec))
        dest=self.root.parent/(self.root.name+'-external-receipt.json')
        self.addCleanup(lambda:dest.unlink(missing_ok=True))
        with contextlib.redirect_stdout(io.StringIO()):
            code=ab.main(['--workspace',str(self.root),'--spec','case.json','--receipt',str(dest)])
        self.assertEqual(code,0);self.assertFalse(json.loads(dest.read_text())['apk_generated'])
        with contextlib.redirect_stderr(io.StringIO()):
            c=ab.main(['--workspace',str(self.root),'--spec','case.json','--receipt',str(dest)])
        # 'never overwrite' is true in OS but FileExistsError should be surfaced safely
        self.assertEqual(c,2)

if __name__ == '__main__':unittest.main()
