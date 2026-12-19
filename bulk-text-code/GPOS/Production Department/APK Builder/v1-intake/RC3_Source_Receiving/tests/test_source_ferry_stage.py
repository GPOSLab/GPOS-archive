"""Donkey regression for RC3: original Source Ferry ZIP -> disposable PPF staging."""
import contextlib
import copy
import hashlib
import io
import json
import os
from pathlib import Path
import sys
import tempfile
import unittest
import zipfile

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import apk_intake
from source_ferry_handoff import _original_ferry
import source_ferry_stage as stage

FERRY_PATH=Path(os.environ.get("GPOS_SOURCE_FERRY_ORIGINAL","/missing/source_ferry.py"))
APP="""plugins { id 'com.android.application' }
android { namespace 'com.gpos.sacrificial'; compileSdk 34
 defaultConfig { applicationId 'com.gpos.sacrificial'; minSdk 26; targetSdk 34 }
 compileOptions { sourceCompatibility JavaVersion.VERSION_17; targetCompatibility JavaVersion.VERSION_17 }
}
"""
ROOT="plugins { id 'com.android.application' version '8.7.3' apply false }\n"
PPF={"schema":1,"name":"Disposable Android","actions":{"build":{
    "command":["gradle",":app:assembleDebug","--no-daemon"],
    "timeout_seconds":600,"artifacts":["app/build/outputs/apk/debug/app-debug.apk"]}}}

@unittest.skipUnless(FERRY_PATH.is_file(),"Original source required (PPF gate refuses skips)")
class StageOriginalSourceFerryTest(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(prefix="gpos_rc3_donkey_")
        self.addCleanup(self.tmp.cleanup)
        self.root=Path(self.tmp.name)
        self.input=self.root/"project"
        self.input.mkdir()
        self.out=self.root/"exports"
        self.out.mkdir()
        self.stage=self.root/"stage"
        self.stage.mkdir()
        self.evidence=self.root/"evidence"
        self.evidence.mkdir()
        srcs={
            "app/build.gradle":APP,
            "build.gradle":ROOT,
            "settings.gradle":"pluginManagement { repositories { google(); mavenCentral() } }\ninclude ':app'\n",
            "app/src/main/AndroidManifest.xml":"<manifest xmlns:android=\"http://schemas.android.com/apk/res/android\"><application><activity android:name=\".Main\" /></application></manifest>\n",
            "app/src/main/java/com/gpos/sacrificial/Main.java":"package com.gpos.sacrificial; public class Main {}\n",
            ".ppf.json":json.dumps(PPF,indent=2)+"\n",
        }
        for filename,source in srcs.items():
            p=self.input/filename;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(source,encoding="utf-8")
        pins={p:apk_intake.sha256(self.input/p) for p in srcs}
        self.order={"schema":apk_intake.SCHEMA,"project_id":"sacrificial",
            "source":{"kind":"gradle-groovy","root":"candidate","pins":pins},
            "expected":{"application_id":"com.gpos.sacrificial","compile_sdk":34,
                "min_sdk":26,"target_sdk":34,"java":17,"agp":"8.7.3","dependencies":[]},
            "request":{"road":"auto","variant":"Debug","build_authorized":False,
                "release_authorized":False},"ufo_inputs":[]}
        self.ferry=_original_ferry(FERRY_PATH)
        self.snapshot=self.export()

    def export(self):
        config={"schema":"gpos-source-ferry/0.1","project":"GPOS APK Builder intake: sacrificial",
            "source_root":str(self.input),"output_dir":str(self.out),
            "files":list(self.order["source"]["pins"])}
        cp=self.root/"sf-config.json";cp.write_text(json.dumps(config))
        return Path(self.ferry.export(cp)["zip_path"])

    def attempt(self,order=None,snapshot=None,parent=None,ferry=None):
        return stage.receive(snapshot or self.snapshot,
            self.order if order is None else order,
            FERRY_PATH if ferry is None else ferry,
            self.stage if parent is None else parent)

    def holds(self,code,**kw):
        before=set(self.stage.iterdir())
        with self.assertRaises(stage.StageHold) as e:
            self.attempt(**kw)
        self.assertEqual(e.exception.code,code)
        self.assertEqual(set(self.stage.iterdir()),before,"No orphaned stage should remain")

    def test_real_rehydration_ppf_no_build(self):
        result=self.attempt()
        self.assertEqual(result["decision"],"DISPOSABLE_PROJECT_STAGED_BUILD_NOT_EXECUTED")
        self.assertEqual(result["verified_files"],6)
        self.assertFalse(result["build_executed"])
        self.assertFalse(result["apk_generated"])
        self.assertFalse(result["release_authorized"])
        self.assertFalse(result["github_tree_completeness_independently_verified"])
        self.assertEqual(result["ppf_recipe_reviewed"]["command"],PPF["actions"]["build"]["command"])
        project=Path(result["project_dir"])
        for n,sha in self.order["source"]["pins"].items():
            self.assertEqual(apk_intake.sha256(project/n),sha)
        self.assertEqual(Path(result["stage_workspace"]).stat().st_mode&0o777,0o700)

    def test_previous_sources_are_untouched(self):
        before={x:apk_intake.sha256(self.input/x) for x in self.order["source"]["pins"]}
        self.attempt()
        self.assertEqual(before,{x:apk_intake.sha256(self.input/x) for x in before})

    def test_no_gradle_apk_or_signing_side_effect(self):
        receipt=self.attempt()
        staged=Path(receipt["stage_workspace"])
        self.assertEqual(list(staged.rglob("*.apk")),[])
        self.assertEqual(list(staged.rglob("*.gradle.lockfile")),[])
        self.assertFalse(receipt["signing_performed"])

    def test_mismatched_project_name_rejected(self):
        o=copy.deepcopy(self.order);o["project_id"]="wrongname"
        self.holds("PROJECT_ID_HOLD",order=o)

    def test_missing_java_source_refused(self):
        o=copy.deepcopy(self.order);o["source"]["pins"].pop("app/src/main/java/com/gpos/sacrificial/Main.java")
        self.holds("INCOMPLETE_PROJECT",order=o)

    def test_missing_manifest_refused(self):
        o=copy.deepcopy(self.order);o["source"]["pins"].pop("app/src/main/AndroidManifest.xml")
        self.holds("INCOMPLETE_PROJECT",order=o)

    def test_missing_ppf_manifest_refused(self):
        o=copy.deepcopy(self.order);o["source"]["pins"].pop(".ppf.json")
        self.holds("INCOMPLETE_PROJECT",order=o)

    def test_no_build_recipe_hold(self):
        p=copy.deepcopy(PPF);p["actions"].pop("build")
        self.mutate_manifest(p)
        self.holds("PPF_RECIPE_HOLD")

    def test_no_shell_execution_allowed(self):
        p=copy.deepcopy(PPF);p["actions"]["build"]["command"]=["bash","-c","echo yes"]
        self.mutate_manifest(p)
        self.holds("PPF_RECIPE_HOLD")

    def test_release_variant_refused(self):
        p=copy.deepcopy(PPF);p["actions"]["build"]["command"]=["gradle",":app:assembleRelease","--no-daemon"]
        self.mutate_manifest(p)
        self.holds("PPF_RECIPE_HOLD")

    def test_unexpected_ppf_debug_artifact_refused(self):
        p=copy.deepcopy(PPF);p["actions"]["build"]["artifacts"]=["../escape.apk"]
        self.mutate_manifest(p)
        self.holds("PPF_RECIPE_HOLD")

    def test_forged_release_artifact_for_debug_command_refused(self):
        p=copy.deepcopy(PPF)
        p["actions"]["build"]["artifacts"]=["app/build/outputs/apk/release/app-release.apk"]
        self.mutate_manifest(p)
        self.holds("PPF_RECIPE_HOLD")

    def test_ppf_timeout_too_large_refused(self):
        p=copy.deepcopy(PPF);p["actions"]["build"]["timeout_seconds"]=9999
        self.mutate_manifest(p)
        self.holds("PPF_RECIPE_HOLD")

    def mutate_manifest(self,new):
        (self.input/".ppf.json").write_text(json.dumps(new)+"\n")
        self.order["source"]["pins"][".ppf.json"]=apk_intake.sha256(self.input/".ppf.json")
        self.snapshot=self.export()

    def test_wrong_compile_requirement_cleans_stage(self):
        o=copy.deepcopy(self.order);o["expected"]["compile_sdk"]=99
        self.holds("REHYDRATED_PROJECT_HOLD",order=o)

    def test_changed_manifest_pin_refused(self):
        o=copy.deepcopy(self.order);o["source"]["pins"]["settings.gradle"]="a"*64
        self.holds("SNAPSHOT_PIN_HOLD",order=o)

    def test_tampered_zip_member_rejected(self):
        p=self.out/"altered.zip"
        with zipfile.ZipFile(self.snapshot) as src,zipfile.ZipFile(p,"w") as dest:
            for name in src.namelist():
                data=src.read(name)
                if name=="source/settings.gradle":data+=b"corrupted"
                dest.writestr(name,data)
        self.holds("ARCHIVE_HOLD",snapshot=p)

    def test_extra_unexpected_zip_member_rejected(self):
        p=self.out/"extra.zip"
        with zipfile.ZipFile(self.snapshot) as src,zipfile.ZipFile(p,"w") as dest:
            for name in src.namelist():dest.writestr(name,src.read(name))
            dest.writestr("source/forbidden.txt","why?")
        self.holds("ARCHIVE_HOLD",snapshot=p)

    def test_missing_original_ferry_is_not_pass(self):
        with self.assertRaises(stage.HandoffError):
            self.attempt(ferry=self.root/"missing_ferry.py")
        self.assertEqual(list(self.stage.iterdir()),[])

    def test_bad_ferry_source_cannot_execute(self):
        p=self.root/"ferry_inject.py";p.write_text("raise RuntimeError('should never be run')\n")
        with self.assertRaises(stage.HandoffError):self.attempt(ferry=p)
        self.assertEqual(list(self.stage.iterdir()),[])

    def test_legacy_099_must_hold(self):
        o=copy.deepcopy(self.order);o["request"]["road"]="legacy-v099"
        self.holds("LEGACY_ENGINE_HOLD",order=o)

    def test_build_authorized_true_rejected(self):
        o=copy.deepcopy(self.order);o["request"]["build_authorized"]=True
        self.holds("AUTHORITY_HOLD",order=o)

    def test_release_authorized_true_rejected(self):
        o=copy.deepcopy(self.order);o["request"]["release_authorized"]=True
        self.holds("AUTHORITY_HOLD",order=o)

    def test_symlink_stage_parent_refused(self):
        p=self.root/"symlink_stage";p.symlink_to(self.stage,target_is_directory=True)
        self.holds("UNSAFE_STAGE_PARENT",parent=p)

    def test_stage_parent_contains_snapshot_refused(self):
        self.holds("UNSAFE_STAGE_PARENT",parent=self.out)

    def test_cli_receipt_new_only(self):
        workorder=self.root/"workorder.json";workorder.write_text(json.dumps(self.order))
        receipt=self.evidence/"receipt.json"
        args=["--source-snapshot",str(self.snapshot),"--spec",str(workorder),
              "--original-source-ferry",str(FERRY_PATH),"--stage-parent",str(self.stage),
              "--receipt",str(receipt)]
        with contextlib.redirect_stdout(io.StringIO()):self.assertEqual(stage.main(args),0)
        self.assertTrue(receipt.exists());self.assertFalse(json.loads(receipt.read_text())["build_executed"])
        before=list(self.stage.iterdir())
        with contextlib.redirect_stderr(io.StringIO()):self.assertEqual(stage.main(args),2)
        self.assertEqual(list(self.stage.iterdir()),before)

    def test_cli_rejects_receipt_within_stage_parent(self):
        workorder=self.root/"workorder.json";workorder.write_text(json.dumps(self.order))
        args=["--source-snapshot",str(self.snapshot),"--spec",str(workorder),
              "--original-source-ferry",str(FERRY_PATH),"--stage-parent",str(self.stage),
              "--receipt",str(self.stage/"leak.json")]
        with contextlib.redirect_stderr(io.StringIO()):self.assertEqual(stage.main(args),2)
        self.assertEqual(list(self.stage.iterdir()),[])

    def test_duplicate_ufo_input_refused(self):
        o=copy.deepcopy(self.order);o["ufo_inputs"]=[{
            "port":"cha.artwork@1","path":"app/build.gradle",
            "sha256":o["source"]["pins"]["app/build.gradle"]}]
        self.holds("SOURCE_COLLISION",order=o)


if __name__=="__main__":unittest.main(verbosity=2)
