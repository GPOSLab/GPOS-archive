"""RC6 Donkey: original PPF build dispatch on a NON-ANDROID marker fixture.

Tests the actual existing executor without building an APK, installing an SDK,
starting CI, touching original R&R, manufacturing an APK or making a new engine.
"""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import rc5_host_preflight as rc5

EXPECTED_PPF_SHA = 'e9a97912598cd8727cc0f9e6153856f4c564502aebdef04d0b5fb0dff333791b'
EXPECTED_SNAPSHOT_SHA = 'd4a02616daec1365ed86bfe347e21f7a3d13a7158ecda3053c0a1dff630899ec'
MARKER = 'GPOS_RC6_DISPOSABLE_PPF_DISPATCH_PROOF_ONLY_NOT_AN_APK\n'


class OriginalPPFBuildDispatchDonkey(unittest.TestCase):
    def setUp(self):
        raw = os.environ.get('GPOS_PPF_ORIGINAL', '')
        self.assertTrue(raw, 'ORIGINAL_PPF_HOLD: path not supplied')
        self.ppf = Path(raw)
        self.assert_original_ppf_pin(self.ppf)
        self.tmp = tempfile.TemporaryDirectory(prefix='gpos_rc6_donkey_')
        self.addCleanup(self.tmp.cleanup)
        self.home = Path(self.tmp.name)
        self.project = self.home / 'dispatch_fixture_NOT_RR'
        self.project.mkdir(mode=0o700)
        self.script = "from pathlib import Path; import os; Path('dispatch-marker.proof').write_text(" \
                      "'GPOS_RC6_DISPOSABLE_PPF_DISPATCH_PROOF_ONLY_NOT_AN_APK\\n' " \
                      "+ 'PPF_ACTION=' + os.environ.get('PPF_ACTION','') + '\\n', encoding='utf-8')"

    def assert_original_ppf_pin(self, path):
        """Pin the exact supplied PPF, including negative-case alternatives."""
        self.assertTrue(path.is_file(), 'ORIGINAL_PPF_HOLD: actual file absent')
        self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), EXPECTED_PPF_SHA,
                         'ORIGINAL_PPF_HOLD: pinned original worker differs')

    def manifest(self, cmd=None, artifact='dispatch-marker.proof'):
        v = {'schema': 1, 'name': 'RC6 SYNTHETIC PPF TEST - NOT ANDROID',
             'actions': {'build': {'command': cmd or [sys.executable, '-c', self.script],
                                   'timeout_seconds': 20, 'working_dir': '.', 'artifacts': [artifact]}}}
        (self.project / '.ppf.json').write_text(json.dumps(v, sort_keys=True)+'\n')
        return v

    def run_ppf(self, action='build', receipt='run-receipt.json'):
        return subprocess.run([sys.executable, str(self.ppf), '--project', str(self.project),
                               '--action', action, '--receipt', receipt], cwd=self.home,
                              stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                              text=True, timeout=30, check=False)

    def test_original_ppf_build_dispatch_works_in_disposable_fixture(self):
        self.manifest()
        out = self.run_ppf()
        self.assertEqual(out.returncode, 0, out.stderr)
        self.assertIn('PPF_EXIT 0', out.stdout)
        receipt = json.loads((self.project/'run-receipt.json').read_text())
        content = (self.project/'dispatch-marker.proof').read_text()
        self.assertEqual(content, MARKER+'PPF_ACTION=build\n')
        self.assertEqual(receipt['action'], 'build')
        self.assertEqual(receipt['exit_code'], 0)
        self.assertEqual(len(receipt['artifacts']), 1)
        artifact = receipt['artifacts'][0]
        self.assertEqual(artifact['path'], 'dispatch-marker.proof')
        self.assertEqual(artifact['bytes'], len(content.encode('utf-8')))
        self.assertEqual(artifact['sha256'], hashlib.sha256(content.encode('utf-8')).hexdigest())
        self.assertFalse(list(self.project.rglob('*.apk')))
        self.assertFalse(list(self.project.rglob('*.jks')))
        self.assertFalse(list(self.project.rglob('*.keystore')))

    def test_missing_build_action_denied(self):
        self.manifest()
        manifest = json.loads((self.project/'.ppf.json').read_text())
        manifest['actions'].pop('build')
        (self.project/'.ppf.json').write_text(json.dumps(manifest))
        out = self.run_ppf()
        self.assertEqual(out.returncode, 2)
        self.assertIn('ACTION_NOT_CONFIGURED', out.stderr)
        self.assertFalse((self.project/'dispatch-marker.proof').exists())

    def test_injected_shell_string_is_not_valid_command(self):
        self.manifest()
        m = json.loads((self.project/'.ppf.json').read_text())
        m['actions']['build']['command'] = 'sh -c harmful'
        (self.project/'.ppf.json').write_text(json.dumps(m))
        out = self.run_ppf()
        self.assertEqual(out.returncode, 2)
        self.assertIn('BAD_COMMAND', out.stderr)
        self.assertFalse((self.project/'dispatch-marker.proof').exists())

    def test_traversal_receipt_is_blocked(self):
        self.manifest()
        out = self.run_ppf(receipt='../escape.json')
        self.assertEqual(out.returncode, 2)
        self.assertIn('PATH_ESCAPE', out.stderr)
        self.assertFalse((self.home/'escape.json').exists())

    def test_missing_artifact_is_not_falsely_reported(self):
        self.manifest(artifact='this-should-not-exist.apk')
        out = self.run_ppf()
        self.assertEqual(out.returncode, 0, out.stderr)
        receipt = json.loads((self.project/'run-receipt.json').read_text())
        self.assertEqual(receipt['artifacts'], [])
        self.assertFalse(list(self.project.rglob('*.apk')))

    def test_nonzero_process_creates_failure_receipt(self):
        self.manifest(cmd=[sys.executable, '-c', 'import sys; sys.exit(7)'])
        out = self.run_ppf()
        self.assertEqual(out.returncode, 7)
        receipt = json.loads((self.project/'run-receipt.json').read_text())
        self.assertEqual(receipt['exit_code'], 7)
        self.assertEqual(receipt['artifacts'], [])
        self.assertFalse(list(self.project.rglob('*.apk')))

    def test_ppf_action_does_not_implicitly_build_while_testing(self):
        self.manifest()
        out = self.run_ppf(action='test')
        self.assertEqual(out.returncode, 2)
        self.assertIn('ACTION_NOT_CONFIGURED', out.stderr)
        self.assertFalse((self.project/'dispatch-marker.proof').exists())

    def test_actual_rr_snapshot_is_not_a_compiled_apk(self):
        p = os.environ.get('GPOS_APK_BUILDER_RR_SNAPSHOT', '')
        self.assertTrue(p, 'RR_SNAPSHOT_HOLD: source-only original missing')
        file = Path(p)
        self.assertEqual(hashlib.sha256(file.read_bytes()).hexdigest(), EXPECTED_SNAPSHOT_SHA)
        with ZipFile(file) as z:
            self.assertEqual(len([name for name in z.namelist() if name.startswith('source/')]), 6)
            manifest = json.loads(z.read('source/.ppf.json'))
            self.assertEqual(manifest['actions']['build']['command'],
                             ['gradle', ':app:assembleDebug', '--no-daemon'])
            self.assertEqual(manifest['actions']['build']['artifacts'],
                             ['app/build/outputs/apk/debug/app-debug.apk'])
            self.assertFalse(any(name.endswith('.apk') for name in z.namelist()))

    def test_host_preflight_still_cannot_authorize_build(self):
        report = rc5.inspect_host({'JAVA_HOME': '/a/missing/fake/path',
                                   'GRADLE_HOME': '/a/missing/fake/path',
                                   'ANDROID_HOME': '/a/missing/fake/path'})
        self.assertFalse(report['toolchain_binary_integrity_proven'])
        self.assertFalse(report['toolchain_runtime_proven'])
        self.assertFalse(report['host_metadata_complete_not_executable_proof'])
        self.assertFalse(report['network_or_download_used'])

    def test_bad_original_ppf_pin_refused_before_dispatch(self):
        mutated = self.home/'tampered_ppf.py'
        mutated.write_bytes(self.ppf.read_bytes()+b'\n# inadmissible mutation\n')
        with self.assertRaisesRegex(AssertionError, 'ORIGINAL_PPF_HOLD'):
            self.assert_original_ppf_pin(mutated)
        self.assertFalse(list(self.home.rglob('*.apk')))


if __name__ == '__main__': unittest.main()
