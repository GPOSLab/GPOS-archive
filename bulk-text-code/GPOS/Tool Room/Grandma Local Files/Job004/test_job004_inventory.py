#!/usr/bin/env python3
"""Disposable local safety/behavior tests for GPOS Folder Job004. No phone used."""
import hashlib
import os
import pathlib
import subprocess
import tempfile
import unittest

CMD = pathlib.Path(__file__).with_name('GPOS_Grandma_Job004_Inventory_OnePaste.sh').read_text().strip()

class Job004(unittest.TestCase):
    def setup_home(self, tmp):
        home = pathlib.Path(tmp)/'home'; home.mkdir()
        root = home/'storage/shared/GPOS'; root.mkdir(parents=True)
        (root/'Downloads').mkdir(); (root/'Test').mkdir(); (root/'Applications').mkdir()
        (root/'APK').mkdir(); (root/'APKs/TEST/KeyGen').mkdir(parents=True)
        (root/'APKs/ARCHIVE').mkdir(parents=True)
        (root/'BACKUPS').mkdir(); (root/'LIBRARY').mkdir()
        (root/'Downloads/GPOS_FirstBun_IconDraft_v02_DEBUG.apk').write_bytes(b'test-apk')
        (root/'Downloads/GPOS_KeyMaker_builder_2026-10-26.py').write_bytes(b'preserve-keygen')
        (root/'Test/player.apk').write_bytes(b'staged-test')
        (root/'APK/old-release.apk').write_bytes(b'protected-old')
        (root/'APKs/TEST/KeyGen/GPOS_Key_Generator_v2.3_TEST_SIGNED.apk').write_bytes(b'signer-preserved')
        (root/'BACKUPS/never_touch.enc').write_bytes(b'vault')
        (root/'LIBRARY/notes.txt').write_bytes(b'library')
        return home,root
    def runcommand(self,home):
        return subprocess.run(['bash','-c',CMD],env={**os.environ,'HOME':str(home)},text=True,capture_output=True)
    def snapshot(self,root):
        return {str(p.relative_to(root)):(p.is_dir(), hashlib.sha256(p.read_bytes()).hexdigest() if p.is_file() else None) for p in root.rglob('*')}
    def test_01_syntax(self):
        p=subprocess.run(['bash','-n','-c',CMD],capture_output=True)
        self.assertEqual(p.returncode,0,p.stderr)
    def test_02_actual_inventory_contains_only_selected_roots(self):
        with tempfile.TemporaryDirectory() as tmp:
            home,root=self.setup_home(tmp); before=self.snapshot(root)
            p=self.runcommand(home)
            self.assertEqual(p.returncode,0,p.stderr);self.assertIn('GPOS_OFFLINE_INVENTORY_COMPLETE_NO_CHANGES',p.stdout)
            self.assertIn('Downloads/GPOS_FirstBun_IconDraft_v02_DEBUG.apk',p.stdout)
            self.assertIn('APK/old-release.apk',p.stdout)
            self.assertIn('APKs/TEST/KeyGen/GPOS_Key_Generator_v2.3_TEST_SIGNED.apk',p.stdout)
            self.assertNotIn('never_touch.enc',p.stdout);self.assertNotIn('LIBRARY/notes.txt',p.stdout)
            self.assertEqual(before,self.snapshot(root))
    def test_03_missing_root_holds(self):
        with tempfile.TemporaryDirectory() as tmp:
            home=pathlib.Path(tmp)/'home';home.mkdir();p=self.runcommand(home)
            self.assertEqual(p.returncode,20);self.assertIn('GPOS_SCAN_HOLD_ROOT',p.stdout)
    def test_04_root_symlink_holds(self):
        with tempfile.TemporaryDirectory() as tmp:
            home,root=self.setup_home(tmp)
            moved=root.parent/'real'; root.rename(moved);root.symlink_to(moved,target_is_directory=True)
            p=self.runcommand(home)
            self.assertEqual(p.returncode,20);self.assertNotIn('old-release.apk',p.stdout)
    def test_05_apks_symlink_holds_no_external_walk(self):
        with tempfile.TemporaryDirectory() as tmp:
            home,root=self.setup_home(tmp)
            os.rename(root/'APKs',root/'APKs_OLD');(root/'APKs').symlink_to(root/'APKs_OLD',target_is_directory=True)
            p=self.runcommand(home)
            self.assertEqual(p.returncode,21);self.assertNotIn('GPOS_Key_Generator',p.stdout)
    def test_06_downloads_symlink_reports_hold(self):
        with tempfile.TemporaryDirectory() as tmp:
            home,root=self.setup_home(tmp)
            (root/'Downloads').rename(root/'Downloads_OLD');(root/'Downloads').symlink_to(root/'BACKUPS',target_is_directory=True)
            p=self.runcommand(home)
            self.assertEqual(p.returncode,0);self.assertIn('HOLD_SYMLINK',p.stdout);self.assertNotIn('never_touch.enc',p.stdout)
    def test_07_file_instead_of_directory_holds_shelf(self):
        with tempfile.TemporaryDirectory() as tmp:
            home,root=self.setup_home(tmp)
            (root/'Applications').rmdir();(root/'Applications').write_text('do not touch')
            p=self.runcommand(home)
            self.assertEqual(p.returncode,0);self.assertIn('HOLD_NOT_DIRECTORY',p.stdout)
            self.assertEqual((root/'Applications').read_text(),'do not touch')
    def test_08_script_has_no_network_or_mutating_commands(self):
        # No write/deletion/system/network commands in this bounded probe.
        self.assertNotIn('curl ',CMD);self.assertNotIn('wget ',CMD)
        for token in ('rm ','mv ','cp ','chmod ','mkdir ','touch ','python','termux-'):
            self.assertNotIn(token,CMD)
    def test_09_spaces_in_file_names_are_literal(self):
        with tempfile.TemporaryDirectory() as tmp:
            home,root=self.setup_home(tmp)
            (root/'Downloads'/'new test file (v2).apk').write_bytes(b'file')
            p=self.runcommand(home)
            self.assertIn('Downloads/new test file (v2).apk',p.stdout)
            self.assertEqual(p.returncode,0)
    def test_10_missing_shelves_reported_not_created(self):
        with tempfile.TemporaryDirectory() as tmp:
            home,root=self.setup_home(tmp)
            self.assertFalse((root/'APKs'/'INSTALLED').exists())
            p=self.runcommand(home)
            self.assertIn('=== APKs/INSTALLED ===\nMISSING',p.stdout)
            self.assertFalse((root/'APKs'/'INSTALLED').exists())

if __name__=='__main__': unittest.main(verbosity=2)
