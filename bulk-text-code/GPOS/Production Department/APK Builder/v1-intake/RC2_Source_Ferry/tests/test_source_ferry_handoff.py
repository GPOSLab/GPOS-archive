"""Integration and adversarial checks for original GPOS Source Ferry handoff."""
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
import source_ferry_handoff as bridge

ORIGINAL = Path(os.environ.get("GPOS_SOURCE_FERRY_ORIGINAL", "/not-provided/source_ferry.py"))
ROOT_BUILD = "plugins { id 'com.android.application' version '8.7.3' apply false }\n"
APP_BUILD = """plugins { id 'com.android.application' }
android { namespace 'com.gpos.candidate'; compileSdk 35
 defaultConfig { applicationId 'com.gpos.candidate'; minSdk 28; targetSdk 35 }
 compileOptions { sourceCompatibility JavaVersion.VERSION_17; targetCompatibility JavaVersion.VERSION_17 }
}
dependencies { implementation 'androidx.core:core:1.13.1' }
"""

@unittest.skipUnless(ORIGINAL.is_file(), "Original GPOS Source Ferry source not supplied for integration tests")
class SourceFerryRealIntegration(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix="gpos-sf-intake-")
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.workspace = self.root / "owner_workspace"
        self.project = self.workspace / "candidate"
        (self.project / "app").mkdir(parents=True)
        self.out = self.root / "ferry_evidence"
        self.out.mkdir()
        for path, content in {
            "app/build.gradle": APP_BUILD,
            "build.gradle": ROOT_BUILD,
            "settings.gradle": "pluginManagement { repositories { google(); mavenCentral() } }\ninclude ':app'\n",
        }.items():
            (self.project / path).write_text(content, encoding="utf-8")
        self.work = {
            "schema": apk_intake.SCHEMA,
            "project_id": "sample-android",
            "source": {"kind": "gradle-groovy", "root": "candidate", "pins": self.pins()},
            "expected": {"application_id": "com.gpos.candidate", "compile_sdk": 35, "min_sdk": 28,
                         "target_sdk": 35, "java": 17, "agp": "8.7.3",
                         "dependencies": ["androidx.core:core:1.13.1"]},
            "request": {"road": "auto", "variant": "Debug",
                        "build_authorized": False, "release_authorized": False},
            "ufo_inputs": [],
        }
        self.spec_path = self.workspace / "request.json"
        self.save_work()
    def pins(self):
        return {p: apk_intake.sha256(self.project/p) for p in apk_intake.GRADLE_FILES}
    def save_work(self):
        self.spec_path.write_text(json.dumps(self.work), encoding="utf-8")
    def launch(self, **kwargs):
        return bridge.admit_and_export(kwargs.get("workspace", self.workspace),
            kwargs.get("work", self.work), kwargs.get("ferry", ORIGINAL),
            kwargs.get("output", self.out))
    def fails(self,code,**kwargs):
        with self.assertRaises(bridge.HandoffError) as e: self.launch(**kwargs)
        self.assertEqual(e.exception.code,code)

    def test_real_export_and_zip_verified(self):
        receipt=self.launch()
        self.assertEqual(receipt["decision"],"SOURCE_SNAPSHOT_VERIFIED_NOT_BUILT")
        self.assertEqual(receipt["source_files_verified"],3)
        self.assertFalse(receipt["build_executed"])
        self.assertFalse(receipt["apk_generated"])
        with zipfile.ZipFile(receipt["source_ferry_zip_path"]) as z:
            self.assertEqual(sorted(z.namelist()),sorted(["manifest.json"]+["source/"+p for p in apk_intake.GRADLE_FILES]))
            for n in apk_intake.GRADLE_FILES:
                self.assertEqual(z.read("source/"+n),(self.project/n).read_bytes())
    def test_origin_unchanged(self):
        initial=self.pins()
        self.launch()
        self.assertEqual(self.pins(),initial)
        self.assertEqual(len(list(self.workspace.rglob("*.zip"))),0)
    def test_legacy_builder_hold_no_export(self):
        self.work["request"]["road"]="legacy-v099"
        self.fails("STATIC_ADMISSION_HOLD")
        self.assertEqual(list(self.out.iterdir()),[])
    def test_unauthorized_build_denied(self):
        self.work["request"]["build_authorized"]=True
        with self.assertRaises(apk_intake.IntakeError) as e:self.launch()
        self.assertEqual(e.exception.code,"AUTHORITY_HOLD")
        self.assertEqual(list(self.out.iterdir()),[])
    def test_release_denied(self):
        self.work["request"]["release_authorized"]=True
        with self.assertRaises(apk_intake.IntakeError) as e:self.launch()
        self.assertEqual(e.exception.code,"AUTHORITY_HOLD")
    def test_changed_source_refused(self):
        (self.project/"settings.gradle").write_text("mutated", encoding="utf-8")
        with self.assertRaises(apk_intake.IntakeError) as e:self.launch()
        self.assertEqual(e.exception.code,"SOURCE_HASH_MISMATCH")
        self.assertEqual(list(self.out.iterdir()),[])
    def test_invalid_ferry_script_refused(self):
        fake=self.root/"fake.py";fake.write_text("print('harmless')\n")
        self.fails("FERRY_SOURCE_UNQUALIFIED",ferry=fake)
        self.assertEqual(list(self.out.iterdir()),[])
    def test_missing_ferry_script_refused(self):
        self.fails("FERRY_SOURCE_UNQUALIFIED",ferry=self.root/"nothing.py")
    def test_wrong_output_inside_project_refused(self):
        self.fails("UNSAFE_DESTINATION",output=self.project)
        self.assertFalse(list(self.out.iterdir()))
    def test_wrong_output_inside_workspace_refused(self):
        x=self.workspace/"evidence";x.mkdir()
        self.fails("UNSAFE_DESTINATION",output=x)
    def test_source_inside_output_refused(self):
        self.fails("UNSAFE_DESTINATION",output=self.root)
    def test_symlink_output_refused(self):
        fake=self.root/"link";fake.symlink_to(self.out,target_is_directory=True)
        self.fails("UNSAFE_DESTINATION",output=fake)
    def test_secret_extension_refused_via_original_ferry(self):
        (self.project/"private.key").write_text("NOT A REAL SECRET\n")
        self.work["source"]["pins"]["private.key"]=apk_intake.sha256(self.project/"private.key")
        self.fails("SOURCE_FERRY_HOLD")
        self.assertEqual(list(self.out.iterdir()),[])
    def test_symlink_extra_refused_at_intake(self):
        (self.project/"app"/"source.txt").symlink_to(self.project/"build.gradle")
        self.work["source"]["pins"]["app/source.txt"]=apk_intake.sha256(self.project/"build.gradle")
        with self.assertRaises(apk_intake.IntakeError) as e:self.launch()
        self.assertEqual(e.exception.code,"UNSAFE_PATH")
    def test_ufo_bytes_exported_with_original_ferry(self):
        p=self.project/"artwork"/"icon.png";p.parent.mkdir();p.write_bytes(b"\x89PNG\r\n\x1a\nFAKE_ONLY")
        self.work["ufo_inputs"]=[{"port":"blue-dragon.icon-pack@1","path":"artwork/icon.png","sha256":apk_intake.sha256(p)}]
        r=self.launch();self.assertEqual(r["ufo_inputs_verified"],1)
        with zipfile.ZipFile(r["source_ferry_zip_path"]) as z:
            self.assertEqual(z.read("source/artwork/icon.png"),p.read_bytes())
    def test_ufo_changed_byte_denied(self):
        p=self.project/"artwork"/"icon.png";p.parent.mkdir();p.write_bytes(b"A")
        self.work["ufo_inputs"]=[{"port":"cha.artwork@1","path":"artwork/icon.png","sha256":apk_intake.sha256(p)}]
        p.write_bytes(b"B")
        with self.assertRaises(apk_intake.IntakeError) as e:self.launch()
        self.assertEqual(e.exception.code,"SOURCE_HASH_MISMATCH")
    def test_cli_receipt_new_only(self):
        outfile=self.out/"handoff.json"
        with contextlib.redirect_stdout(io.StringIO()):
            rc=bridge.main(["--workspace",str(self.workspace),"--spec","request.json",
                "--original-source-ferry",str(ORIGINAL),"--output-dir",str(self.out),
                "--receipt",str(outfile)])
        self.assertEqual(rc,0)
        self.assertEqual(json.loads(outfile.read_text())["decision"],"SOURCE_SNAPSHOT_VERIFIED_NOT_BUILT")
        before=len(list(self.out.glob("*.zip")))
        with contextlib.redirect_stderr(io.StringIO()):
            rc=bridge.main(["--workspace",str(self.workspace),"--spec","request.json",
                "--original-source-ferry",str(ORIGINAL),"--output-dir",str(self.out),
                "--receipt",str(outfile)])
        self.assertEqual(rc,2)
        self.assertEqual(len(list(self.out.glob("*.zip"))),before)
    def test_cli_receipt_symlink_parent_denied(self):
        linked=self.root/"receipt-link";linked.symlink_to(self.workspace,target_is_directory=True)
        with contextlib.redirect_stderr(io.StringIO()):
            rc=bridge.main(["--workspace",str(self.workspace),"--spec","request.json",
                "--original-source-ferry",str(ORIGINAL),"--output-dir",str(self.out),
                "--receipt",str(linked/"receipt.json")])
        self.assertEqual(rc,2)
        self.assertFalse((self.workspace/"receipt.json").exists())
    def test_receipt_source_kind_cannot_claim_apk(self):
        r=self.launch()
        self.assertFalse(r["signing_performed"])
        self.assertFalse(r["release_authorized"])
        self.assertFalse(r["installed_on_device"])
    def test_export_again_does_not_overwrite_prior(self):
        first=self.launch();second=self.launch()
        self.assertNotEqual(first["source_ferry_zip_path"],second["source_ferry_zip_path"])
        self.assertEqual(first["source_ferry_zip_sha256"],apk_intake.sha256(Path(first["source_ferry_zip_path"])))

if __name__ == "__main__": unittest.main()
