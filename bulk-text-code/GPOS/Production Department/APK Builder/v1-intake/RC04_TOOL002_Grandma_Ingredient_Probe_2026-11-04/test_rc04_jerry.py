import importlib.util
import io
from contextlib import redirect_stdout
from pathlib import Path
import tempfile
import unittest
import zipfile

SPEC = importlib.util.spec_from_file_location("probe_lastcall", Path(__file__).resolve().parents[1] / "GPOS_TOOL002_Grandma_Media_Ingredients_RC04.py")
probe = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(probe)

class JerryLastCallTests(unittest.TestCase):
    def test_symlinked_aar_is_refused_before_zip_open(self):
        with tempfile.TemporaryDirectory() as d:
            source = Path(d)/"source.zip"
            link = Path(d)/"link.aar"
            with zipfile.ZipFile(source, "w") as z:
                for name in ["classes.jar", "jni/arm64-v8a/libvlc.so", "jni/arm64-v8a/libvlcjni.so", "jni/arm64-v8a/libc++_shared.so"]:
                    z.writestr(name, "fixture")
            link.symlink_to(source)
            r = probe.inspect_aar(link,probe.sha256(source))
            self.assertEqual(r.get("reason"),"SYMLINK_REFUSED")
            self.assertFalse(r["arm64_components_present"])
            self.assertNotIn("missing_zip_entries",r)

    def test_symlinked_manifest_is_refused_before_xml_parse(self):
        with tempfile.TemporaryDirectory() as d:
            source = Path(d)/"manifest_real.xml"
            link = Path(d)/"AndroidManifest.xml"
            source.write_text('<manifest package="com.gpos.mediaplayer" />')
            link.symlink_to(source)
            r = probe.inspect_manifest(link)
            self.assertFalse(r["observed"])
            self.assertEqual(r["reason"],"SYMLINK_REFUSED")

    def test_brief_summarizes_without_claiming_build(self):
        with tempfile.TemporaryDirectory() as d:
            buf = io.StringIO()
            with redirect_stdout(buf):
                exit_code=probe.main(["--gpos-root", d, "--brief"])
            output=buf.getvalue()
            self.assertEqual(exit_code,3)
            self.assertIn("HOLD_FOR_QUALIFICATION",output)
            self.assertIn("PRODUCT: MISSING code MISSING / IDENTITY_HOLD",output)
            self.assertIn("NO build, key use, install, or release",output)
            self.assertNotIn("\"historical_write_pins\"", output)

if __name__=="__main__":unittest.main()
