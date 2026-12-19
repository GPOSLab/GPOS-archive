import contextlib
import importlib.util
import io
from pathlib import Path
import tempfile
import unittest
import sys
from unittest import mock

spec = importlib.util.spec_from_file_location('gpos_files_v1', Path(__file__).with_name('gpos_files_v1_1.py'))
g = importlib.util.module_from_spec(spec)
spec.loader.exec_module(g)

class LocalToolTests(unittest.TestCase):
    def setUp(self):
        self.ctx = tempfile.TemporaryDirectory()
        self.addCleanup(self.ctx.cleanup)
        self.h = Path(self.ctx.name)
        self.root = self.h/'storage'/'shared'/'GPOS'
        self.root.mkdir(parents=True)
        self.tools = self.h/'GPOS'/'LocalTools'
        self.stdout = io.StringIO()
        self.stderr = io.StringIO()
        with contextlib.redirect_stdout(self.stdout), contextlib.redirect_stderr(self.stderr):
            self.assertEqual(g.main(['folders'], self.root, self.tools),0)
        self.stdout.seek(0); self.stdout.truncate(0); self.stderr.seek(0); self.stderr.truncate(0)

    def call(self,*args):
        with contextlib.redirect_stdout(self.stdout),contextlib.redirect_stderr(self.stderr):
            return g.main(list(args),self.root,self.tools)

    def test_folders_idempotent(self):
        self.assertEqual(self.call('folders'),0)
        self.assertIn('created=0',self.stdout.getvalue())
        self.assertTrue((self.root/'APKs/INSTALLED').is_dir())

    def test_folders_protect_existing_legacy(self):
        (self.root/'APK').mkdir()
        (self.root/'APK'/'Projects').mkdir()
        self.assertEqual(self.call('folders'),0)
        self.assertTrue((self.root/'APK/Projects').exists())

    def test_folder_symlink_refusal(self):
        (self.root/'APKs/INSTALLED').rmdir()
        (self.root/'APKs/INSTALLED').symlink_to(self.root/'Downloads', target_is_directory=True)
        self.assertEqual(self.call('folders'),40)
        self.assertIn('HOLD',self.stderr.getvalue())

    def test_scan_has_no_file_mutations(self):
        p=self.root/'Downloads'/'abc.apk';p.write_bytes(b'APK!')
        self.assertEqual(self.call('scan'),0)
        self.assertEqual(p.read_bytes(),b'APK!')
        self.assertIn('Downloads: 1',self.stdout.getvalue())
        receipts=list((self.tools/'receipts').glob('FILES-*.json'))
        self.assertGreaterEqual(len(receipts),2)
        self.assertTrue(any('\"operation\": \"scan\"' in r.read_text() and 'abc.apk' in r.read_text() for r in receipts))

    def test_copy_hash_original_preserved(self):
        p=self.root/'Downloads'/'demo.apk';p.write_bytes(b'abc123'*1000)
        self.assertEqual(self.call('copy','Downloads/demo.apk','Test/demo.apk'),0)
        self.assertEqual((self.root/'Test/demo.apk').read_bytes(),p.read_bytes())
        self.assertTrue(p.exists())
        self.assertIn('COPY_PASS',self.stdout.getvalue())

    def test_move_explicit_and_verified(self):
        p=self.root/'Downloads'/'demo.txt';p.write_bytes(b'abc123')
        self.assertEqual(self.call('move','Downloads/demo.txt','Applications/demo.txt'),0)
        self.assertFalse(p.exists())
        self.assertEqual((self.root/'Applications/demo.txt').read_bytes(),b'abc123')

    def test_collision_no_overwrite(self):
        (self.root/'Downloads'/'demo.txt').write_text('original')
        dest=self.root/'Test'/'demo.txt';dest.write_text('protected')
        self.assertEqual(self.call('move','Downloads/demo.txt','Test/demo.txt'),40)
        self.assertEqual(dest.read_text(),'protected')
        self.assertTrue((self.root/'Downloads/demo.txt').exists())

    def test_protect_released(self):
        (self.root/'Downloads'/'demo.apk').write_text('demo')
        self.assertEqual(self.call('copy','Downloads/demo.apk','APKs/RELEASED/demo.apk'),40)
        self.assertFalse((self.root/'APKs/RELEASED/demo.apk').exists())

    def test_protect_backups_as_source(self):
        (self.root/'BACKUPS').mkdir()
        (self.root/'BACKUPS'/'key.p12').write_text('very private')
        self.assertEqual(self.call('copy','BACKUPS/key.p12','Test/key.p12'),40)

    def test_protect_private_assistant(self):
        (self.root/'_ASSISTANT'/'secret.txt').write_text('private')
        self.assertEqual(self.call('move','_ASSISTANT/secret.txt','Downloads/secret.txt'),40)

    def test_symlink_source(self):
        (self.root/'BACKUPS').mkdir()
        (self.root/'BACKUPS'/'secret').write_text('secret')
        (self.root/'Downloads'/'secret').symlink_to(self.root/'BACKUPS/secret')
        self.assertEqual(self.call('copy','Downloads/secret','Test/secret'),40)

    def test_symlink_dest_parent(self):
        (self.root/'Downloads'/'abc').write_text('payload')
        (self.root/'Test'/'X').symlink_to(self.root/'Downloads',target_is_directory=True)
        self.assertEqual(self.call('copy','Downloads/abc','Test/X/abc'),40)
        self.assertFalse((self.root/'Downloads'/'abc'/'abc').exists())

    def test_missing_destination_parent_holds(self):
        (self.root/'Downloads'/'a').write_bytes(b'a')
        self.assertEqual(self.call('copy','Downloads/a','Test/NeverExisted/a'),40)

    def test_no_root_holds(self):
        self.assertEqual(g.main(['scan'],self.h/'missing',self.tools),40)

    def test_path_traversal_holds(self):
        (self.root/'Downloads'/'a').write_bytes(b'a')
        self.assertEqual(self.call('copy','Downloads/a','Test/../BACKUPS/a'),40)

    def test_extra_shelf_no_delete(self):
        (self.root/'APK').mkdir()
        (self.root/'APK'/'one').write_bytes(b'one')
        self.assertEqual(self.call('scan'),0)
        self.assertEqual((self.root/'APK/one').read_bytes(),b'one')

    def test_preview_candidates_and_protected(self):
        (self.root/'Downloads'/'GPOS_FirstBun_DEBUG.apk').write_bytes(b'pretend APK')
        (self.root/'Downloads'/'GPOS_KeyGen_TEST.apk').write_bytes(b'protected')
        self.assertEqual(self.call('plan'),0)
        report=self.stdout.getvalue()
        self.assertIn('CANDIDATE_COPY_TO_TEST FILE=GPOS_FirstBun_DEBUG.apk',report)
        self.assertIn('KEEP_PROTECTED_REVIEW FILE=GPOS_KeyGen_TEST.apk',report)
        self.assertTrue((self.root/'Downloads'/'GPOS_FirstBun_DEBUG.apk').exists())
        self.assertFalse((self.root/'Test'/'GPOS_FirstBun_DEBUG.apk').exists())

    def test_no_false_installed_provenance(self):
        (self.root/'Downloads'/'random.apk').write_bytes(b'random')
        self.assertEqual(self.call('copy','Downloads/random.apk','APKs/INSTALLED/random.apk'),40)
        self.assertFalse((self.root/'APKs/INSTALLED/random.apk').exists())

    def test_protected_keygen_copy_and_move_hold(self):
        (self.root/'Downloads'/'GPOS_KeyGen_TEST.apk').write_bytes(b'protected')
        for op in ('copy','move'):
            self.assertEqual(self.call(op,'Downloads/GPOS_KeyGen_TEST.apk','Test/GPOS_KeyGen_TEST.apk'),40)
        self.assertTrue((self.root/'Downloads'/'GPOS_KeyGen_TEST.apk').exists())

    def test_move_predelete_receipt_and_complete_receipt(self):
        (self.root/'Downloads'/'a.txt').write_text('artifact')
        self.assertEqual(self.call('move','Downloads/a.txt','Test/a.txt'),0)
        receipts=list((self.tools/'receipts').glob('FILES-*.json'))
        records=[f.read_text() for f in receipts]
        self.assertTrue(any('verified_move_predelete' in r for r in records))
        self.assertTrue(any('move_complete' in r for r in records))

    def test_hash_mismatch_source_preserved(self):
        p=self.root/'Downloads'/'bad';p.write_bytes(b'original')
        oldsha=g.sha
        calls=[0]
        def badsha(path):
            calls[0]+=1
            if calls[0]==2: return 'wrong'*12
            return oldsha(path)
        with mock.patch.object(g,'sha',side_effect=badsha):
            self.assertEqual(self.call('move','Downloads/bad','Test/bad'),40)
        self.assertTrue(p.exists())
        self.assertFalse((self.root/'Test/bad').exists())

if __name__ == '__main__':unittest.main(verbosity=2)
