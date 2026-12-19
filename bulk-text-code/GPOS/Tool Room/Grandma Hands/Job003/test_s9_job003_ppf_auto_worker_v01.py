import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SCRIPT = ROOT / 's9_job003_ppf_auto_worker_v01.sh'
FIXTURE = ROOT / 'fixtures'
FAKE_PY = '''#!/bin/sh
case "${FAKE_MODE:-ok}" in
 ok)
   echo S9_PPF_LOCAL_INSPECT_OK
   echo S9_PPF_SESSION_STARTED
   echo S9_PPF_SESSION_NO_JOB
   echo S9_PPF_SESSION_FINISHED_NO_JOB
   touch "$HOME/GPOS/Hands/Auto/STOP"
   ;;
 job)
   echo S9_PPF_LOCAL_INSPECT_OK
   echo S9_PPF_SESSION_STARTED
   echo S9_PPF_RECEIPT_SENT
   echo S9_PPF_SESSION_SUCCESS
   touch "$HOME/GPOS/Hands/Auto/STOP"
   ;;
 fail) echo S9_PPF_HOLD=REPEAT_CORE_ERROR; exit 45 ;;
 malformed) echo UNKNOWN_SUCCESS ;;
 missing_preflight)
   echo S9_PPF_SESSION_STARTED
   echo S9_PPF_SESSION_FINISHED_NO_JOB
   ;;
esac
'''

class WorkerTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.home = self.root / 'home'
        self.hands = self.home / 'GPOS' / 'Hands'
        self.ppf = self.hands / 'PPF_v0_1'
        self.ppf.mkdir(parents=True)
        shutil.copy2(FIXTURE / 'gpos_s9_ppf_selfinspect_v01.py', self.ppf / 'gpos_s9_ppf_selfinspect_v01.py')
        shutil.copy2(FIXTURE / 'ppf.py', self.ppf / 'ppf.py')
        shutil.copy2(FIXTURE / 'GPOS_S9_Hands_Core_Client_CANDIDATE_v01.py', self.hands / 's9_job003_core_client_v01.py')
        (self.hands / 's9-core.key').write_text('local dummy QA fixture, never real device key')
        (self.hands / 's9-core.key').chmod(0o600)
        self.bin = self.root / 'bin'
        self.bin.mkdir()
        self.fake_python = self.bin / 'python'
        self.fake_python.write_text(FAKE_PY)
        self.fake_python.chmod(0o755)
        self.env = {**os.environ, 'HOME': str(self.home),
                    'PATH': str(self.bin) + os.pathsep + os.environ['PATH'],
                    'FAKE_MODE': 'ok'}
    def run_worker(self, mode='ok'):
        return subprocess.run(['bash', str(SCRIPT)], env={**self.env, 'FAKE_MODE': mode},
                              capture_output=True, text=True, timeout=12)
    def test_syntax(self):
        self.assertEqual(subprocess.run(['bash', '-n', str(SCRIPT)], capture_output=True).returncode, 0)
    def test_existing_pin_paths(self):
        self.assertIn("HANDLER_SHA='2b09a59ed431cd4a730f95bb7249b3a14c9026abdba093d1ae969db22668685c'", SCRIPT.read_text())
        self.assertIn("ORIGINAL_SHA='003195755ab7d08296d54364d52a9dc5649c4f99fcc922377b740f3901034799'", SCRIPT.read_text())
    def test_idle_session_stop_and_cleanup(self):
        p = self.run_worker()
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertIn('S9_AUTO_SHIFT_STARTED', p.stdout)
        self.assertIn('S9_AUTO_SHIFT_STOPPED', p.stdout)
        self.assertFalse((self.hands / 'Auto' / 'LOCK').exists())
        self.assertIn('SESSION_IDLE_COMPLETE', (self.hands / 'Auto' / 'worker.log').read_text())
        self.assertEqual((self.hands / 's9-core.key').read_text(),'local dummy QA fixture, never real device key')
    def test_receipted_session(self):
        p = self.run_worker('job')
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertIn('SESSION_JOB_RECEIPTED', (self.hands / 'Auto' / 'worker.log').read_text())
    def test_handler_tamper_refused(self):
        f=self.ppf/'gpos_s9_ppf_selfinspect_v01.py'
        f.write_bytes(f.read_bytes() + b'#tamper')
        p=self.run_worker()
        self.assertNotEqual(p.returncode,0)
        self.assertIn('S9_AUTO_HOLD=SOURCE_PIN',p.stderr)
        self.assertFalse((self.hands / 'Auto').exists())
    def test_client_tamper_refused(self):
        f=self.hands/'s9_job003_core_client_v01.py'
        f.write_bytes(f.read_bytes()+b'x')
        self.assertIn('S9_AUTO_HOLD=SOURCE_PIN',self.run_worker().stderr)
    def test_missing_key_refused(self):
        (self.hands/'s9-core.key').unlink()
        self.assertIn('S9_AUTO_HOLD=KEY_NOT_LOCAL',self.run_worker().stderr)
    def test_stop_preexisting_terminates_without_running(self):
        a=self.hands/'Auto';a.mkdir()
        (a/'STOP').touch()
        p=self.run_worker()
        self.assertEqual(p.returncode,0,p.stderr)
        self.assertIn('S9_AUTO_STOPPED',p.stdout)
        self.assertFalse((a/'worker.log').exists())
    def test_running_lock_does_not_duplicate(self):
        a=self.hands/'Auto'/'LOCK';a.mkdir(parents=True)
        (a/'pid').write_text(str(os.getpid())+'\n')
        p=self.run_worker()
        self.assertEqual(p.returncode,0,p.stderr)
        self.assertIn('S9_AUTO_ALREADY_RUNNING',p.stdout)
        self.assertEqual((a/'pid').read_text().strip(),str(os.getpid()))
    def test_dead_pid_exact_stale_lock_recovered(self):
        a=self.hands/'Auto'/'LOCK';a.mkdir(parents=True)
        (a/'pid').write_text('99999999\n')
        p=self.run_worker()
        self.assertEqual(p.returncode,0,p.stderr)
        self.assertFalse(a.exists())
    def test_unknown_lock_contents_blocked(self):
        a=self.hands/'Auto'/'LOCK';a.mkdir(parents=True)
        (a/'OTHER').touch()
        self.assertIn('S9_AUTO_HOLD=LOCK_UNKNOWN',self.run_worker().stderr)
        self.assertTrue((a/'OTHER').exists())
    def test_failed_client_stops(self):
        p=self.run_worker('fail')
        self.assertNotEqual(p.returncode,0)
        self.assertIn('S9_AUTO_HOLD=SESSION_FAILURE',p.stderr)
        self.assertIn('HOLD_SESSION_FAILURE',(self.hands/'Auto'/'worker.log').read_text())
    def test_malformed_result_rejected(self):
        p=self.run_worker('malformed')
        self.assertNotEqual(p.returncode,0)
        self.assertIn('S9_AUTO_HOLD=MISSING_PREFLIGHT',p.stderr)
    def test_log_symlink_refused(self):
        a=self.hands/'Auto';a.mkdir()
        (a/'worker.log').symlink_to(self.hands/'s9-core.key')
        self.assertIn('S9_AUTO_HOLD=UNSAFE_CONTROL_PATH',self.run_worker().stderr)
    def test_receipt_limit_preserves_all(self):
        out=self.ppf/'receipts';out.mkdir()
        for i in range(501): (out/f'{i}.json').touch()
        p=self.run_worker()
        self.assertIn('S9_AUTO_HOLD=RECEIPT_LIMIT',p.stderr)
        self.assertEqual(len(list(out.iterdir())),501)
    def test_no_boot_install_mutation_or_shell_injection(self):
        t=SCRIPT.read_text()
        for x in ('pm install','termux-wake-lock','am start','--action build','--action package','termux-open','git clone','curl ','eval ','bash -c'):
            self.assertNotIn(x,t)

if __name__ == '__main__': unittest.main(verbosity=2)
