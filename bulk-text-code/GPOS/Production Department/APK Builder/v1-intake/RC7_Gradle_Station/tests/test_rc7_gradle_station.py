"""RC7 Donkey: offline Gradle station — pins, refusal, isolated staging.

Success-path staging test uses mocked SHA matching ONLY in a tiny synthetic ZIP;
this is logic testing, not an official binary installation or APK compilation.
"""
import io
import json
from pathlib import Path
import stat
import subprocess
import sys
import tempfile
import unittest
from unittest import mock
from zipfile import ZipFile, ZipInfo

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import gradle_station as g


class RC7GradleStationDonkey(unittest.TestCase):
    def setUp(self):
        self.t = tempfile.TemporaryDirectory(prefix='gpos_rc7_donkey_')
        self.addCleanup(self.t.cleanup)
        self.root = Path(self.t.name)
        self.sandbox = self.root / 'scratch'
        self.sandbox.mkdir()
        (self.sandbox / g.MARKER).write_bytes(b'GPOS_RC7_DISPOSABLE\n')
        self.dist = self.root / 'gradle-8.9-bin.zip'
        self.jar = self.root / 'gradle-wrapper.jar'
        self.jar.write_bytes(b'SYNTHETIC WRAPPER - NOT EXECUTABLE')

    def fake_dist(self, names=None, symlink=False):
        names = names or ['gradle-8.9/bin/gradle', 'gradle-8.9/lib/gradle-launcher-8.9.jar']
        with ZipFile(self.dist, 'w') as z:
            for i, name in enumerate(names):
                if i == 0 and symlink:
                    info = ZipInfo(name)
                    info.create_system = 3
                    info.external_attr = ((stat.S_IFLNK | 0o777) << 16)
                    z.writestr(info, '/tmp/malicious')
                else:
                    z.writestr(name, b'SYNTHETIC - NOT OFFICIAL')

    def mocked_stage(self):
        real_sha = g.sha256_file
        def synthetic_sha(path):
            return g.BIN_SHA if Path(path) == self.dist else (g.WRAPPER_JAR_SHA if Path(path) == self.jar else real_sha(path))
        return mock.patch.object(g, 'sha256_file', side_effect=synthetic_sha)

    def test_expected_version_agp(self):
        self.assertEqual((g.VERSION, g.AGP), ('8.9', '8.7.3'))

    def test_published_bin_pin(self):
        self.assertEqual(g.BIN_SHA, 'd725d707bfabd4dfdc958c624003b3c80accc03f7037b5122c4b1d0ef15cecab')

    def test_published_wrapper_pin(self):
        self.assertEqual(g.WRAPPER_JAR_SHA, '498495120a03b9a6ab5d155f5de3c8f0d986a449153702fb80fc80e134484f17')

    def test_no_inputs_fail_closed(self):
        r = g.verify_official()
        self.assertEqual(r['status'], 'HOLD_OFFICIAL_BINARIES_NOT_VERIFIED')
        self.assertFalse(r['build_permission'])

    def test_missing_zip_is_hold(self):
        self.assertNotEqual(g.verify_official(self.dist, self.jar)['status'], 'VERIFIED_ASSETS_NOT_BUILD_APPROVAL')

    def test_wrong_checksum_is_hold(self):
        self.fake_dist()
        x = g.verify_official(self.dist, self.jar)
        self.assertEqual(x['distribution_status'], 'HASH_MISMATCH')
        self.assertEqual(x['wrapper_status'], 'HASH_MISMATCH')

    def test_relative_input_path_hold(self):
        x = g.verify_official('relative.zip')
        self.assertEqual(x['distribution_status'], 'HOLD_ABSOLUTE_INPUT_REQUIRED')

    def test_symlink_input_hold(self):
        self.fake_dist()
        alias = self.root / 'alias.zip'
        alias.symlink_to(self.dist)
        x = g.verify_official(alias)
        self.assertEqual(x['distribution_status'], 'HOLD_SYMLINK_INPUT')

    def test_no_sandbox_marker(self):
        self.fake_dist()
        (self.sandbox / g.MARKER).unlink()
        with self.assertRaises(g.Hold) as cm: g._check_sandbox(self.sandbox)
        self.assertEqual(cm.exception.code, 'HOLD_SANDBOX_MARKER')

    def test_wrong_sandbox_marker(self):
        (self.sandbox / g.MARKER).write_text('NOT APPROVED')
        with self.assertRaises(g.Hold): g._check_sandbox(self.sandbox)

    def test_symlink_sandbox_rejected(self):
        alias = self.root / 'sandbox-alias'
        alias.symlink_to(self.sandbox, target_is_directory=True)
        with self.assertRaises(g.Hold): g._check_sandbox(alias)

    def test_archive_path_traversal_rejected(self):
        self.fake_dist(['gradle-8.9/../escape', 'gradle-8.9/bin/gradle', 'gradle-8.9/lib/gradle-launcher-8.9.jar'])
        with ZipFile(self.dist) as z, self.assertRaises(g.Hold) as cm: g._safe_archive_entries(z)
        self.assertEqual(cm.exception.code, 'HOLD_ARCHIVE_PATH')

    def test_archive_outside_prefix_rejected(self):
        self.fake_dist(['evil/gradle', 'gradle-8.9/bin/gradle', 'gradle-8.9/lib/gradle-launcher-8.9.jar'])
        with ZipFile(self.dist) as z, self.assertRaises(g.Hold): g._safe_archive_entries(z)

    def test_archive_symlink_rejected(self):
        self.fake_dist(symlink=True)
        with ZipFile(self.dist) as z, self.assertRaises(g.Hold) as cm: g._safe_archive_entries(z)
        self.assertEqual(cm.exception.code, 'HOLD_ARCHIVE_SYMLINK')

    def test_archive_missing_launcher_rejected(self):
        self.fake_dist(['gradle-8.9/bin/gradle'])
        with ZipFile(self.dist) as z, self.assertRaises(g.Hold) as cm: g._safe_archive_entries(z)
        self.assertEqual(cm.exception.code, 'HOLD_ARCHIVE_MISSING_LAUNCHER')

    def test_archive_duplicate_rejected(self):
        self.fake_dist(['gradle-8.9/bin/gradle', 'gradle-8.9/bin/gradle', 'gradle-8.9/lib/gradle-launcher-8.9.jar'])
        with ZipFile(self.dist) as z, self.assertRaises(g.Hold) as cm: g._safe_archive_entries(z)
        self.assertEqual(cm.exception.code, 'HOLD_ARCHIVE_DUPLICATE')

    def test_stage_rejects_bad_dist_without_writing(self):
        self.fake_dist()
        with self.assertRaises(g.Hold): g.stage_verified(self.dist, self.jar, self.sandbox)
        self.assertFalse((self.sandbox/'gradle_station_8_9').exists())

    def test_stage_rejects_existing_output(self):
        (self.sandbox / 'gradle_station_8_9').mkdir()
        with self.assertRaises(g.Hold) as cm: g.stage_verified(self.dist, self.jar, self.sandbox)
        self.assertEqual(cm.exception.code, 'HOLD_STATION_ALREADY_EXISTS')

    def test_structure_with_simulated_sha_stages_only_assets(self):
        self.fake_dist()
        with self.mocked_stage():
            out = g.stage_verified(self.dist, self.jar, self.sandbox)
        receipt = json.loads((out/'STATION_HOLD.json').read_text())
        self.assertEqual(receipt['status'], 'ASSETS_STAGED_NOT_EXECUTED')
        self.assertFalse(receipt['build_permission'])
        self.assertTrue((out/'gradle-8.9/bin/gradle').exists())
        self.assertFalse(list(out.rglob('*.apk')))
        self.assertFalse(list(out.rglob('*.jks')))
        self.assertFalse((out/'gradlew').exists())
        self.assertFalse((out/'gradlew.bat').exists())

    def test_structure_with_simulated_sha_keeps_original_unchanged(self):
        self.fake_dist()
        before = self.dist.read_bytes(), self.jar.read_bytes()
        with self.mocked_stage(): g.stage_verified(self.dist, self.jar, self.sandbox)
        self.assertEqual(before, (self.dist.read_bytes(), self.jar.read_bytes()))

    def test_inspect_cli_no_input_exit2_no_download(self):
        proc = subprocess.run([sys.executable, str(Path(g.__file__)), 'inspect'],
            stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, timeout=5)
        self.assertEqual(proc.returncode, 2)
        self.assertFalse(json.loads(proc.stdout)['build_permission'])

    def test_stage_cli_no_input_exit2(self):
        proc = subprocess.run([sys.executable, str(Path(g.__file__)), 'stage'],
            stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, timeout=5)
        self.assertEqual(proc.returncode, 2)
        self.assertIn('HOLD_STAGE_NEEDS', proc.stdout)

    def test_no_network_or_compiler_implementation(self):
        src = Path(g.__file__).read_text('utf-8')
        self.assertNotIn('import requests', src)
        self.assertNotIn('import urllib', src)
        self.assertNotIn('import socket', src)
        self.assertNotIn('import subprocess', src)
        self.assertNotIn('os.system(', src)

    def test_staged_config_has_distribution_checksum(self):
        self.fake_dist()
        with self.mocked_stage(): out = g.stage_verified(self.dist, self.jar, self.sandbox)
        data = (out/'gradle_wrapper.properties.reference').read_text()
        self.assertIn('distributionSha256Sum='+g.BIN_SHA, data)
        self.assertIn('services.gradle.org/distributions/gradle-8.9-bin.zip', data)

    def test_never_changes_original_rr_source(self):
        self.fake_dist()
        original = self.root / 'RROriginalDoNotTouch'
        original.mkdir()
        (original / 'build.gradle').write_text('plugins { id "com.android.application" }\n')
        before = (original / 'build.gradle').read_bytes()
        with self.mocked_stage(): g.stage_verified(self.dist, self.jar, self.sandbox)
        self.assertEqual((original / 'build.gradle').read_bytes(), before)

if __name__ == '__main__': unittest.main()
