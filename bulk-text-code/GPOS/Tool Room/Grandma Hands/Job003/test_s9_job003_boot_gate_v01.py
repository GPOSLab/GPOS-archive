"""Only the new S9 boot-gate seam. No Termux:Boot, real phone, worker or cloud exercised."""
import hashlib
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import time
import unittest

ROOT = Path(__file__).resolve().parent
HOOK = ROOT / 's9_job003_boot_gate_v01.sh'
ORIGINAL = ROOT / 's9_job003_ppf_auto_worker_v01.sh'
PIN = 'c668659f09c358413233ddea6bbb32b8ae71df3016768e2f890ceab2100e4448'

class BootGateTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.home = Path(self.tmp.name)
        self.auto = self.home/'GPOS'/'Hands'/'Auto'
        self.auto.mkdir(parents=True)
        self.worker = self.auto/ORIGINAL.name
        shutil.copyfile(ORIGINAL, self.worker)
        self.enable = self.auto/'OWNER_BOOT_ENABLE'
        self.marker = self.auto/'test-nohup-request.txt'
        self.stubbin = self.home/'bin'
        self.stubbin.mkdir()
        stub = self.stubbin/'nohup'
        stub.write_text('#!/bin/sh\nprintf "%s\\n" "$*" >> "$HOME/GPOS/Hands/Auto/test-nohup-request.txt"\n')
        stub.chmod(0o700)
        self.env = {**os.environ,'HOME':str(self.home),'PATH':str(self.stubbin)+':'+os.environ['PATH']}
    def approve_fixture(self):
        self.enable.write_text('OWNER_APPROVED_S9_STAGE11B_BOOT_V1\n')
        self.enable.chmod(0o600)
    def run_hook(self):
        p = subprocess.run(['/bin/sh',str(HOOK)],env=self.env, text=True,capture_output=True,timeout=3)
        time.sleep(.12)
        return p
    def test_01_source_original_untouched_and_shell_syntax(self):
        self.assertEqual(hashlib.sha256(ORIGINAL.read_bytes()).hexdigest(),PIN)
        self.assertEqual(subprocess.run(['/bin/sh','-n',str(HOOK)],capture_output=True).returncode,0)
    def test_02_dormant_without_explicit_local_gate(self):
        p=self.run_hook()
        self.assertEqual(p.returncode,0,p.stderr)
        self.assertIn('S9_BOOT_SKIP=NOT_ENABLED',p.stdout)
        self.assertFalse(self.marker.exists())
        self.assertFalse((self.auto/'boot-events.log').exists())
    def test_03_owner_stop_outvotes_enable(self):
        self.approve_fixture();(self.auto/'STOP').touch()
        p=self.run_hook()
        self.assertEqual(p.returncode,0,p.stderr)
        self.assertIn('S9_BOOT_SKIP=OWNER_STOP',p.stdout)
        self.assertFalse(self.marker.exists())
    def test_04_enabled_only_requests_fixed_pinned_worker(self):
        self.approve_fixture();p=self.run_hook()
        self.assertEqual(p.returncode,0,p.stderr)
        self.assertIn('START_REQUESTED_NOT_RUNNING_PROOF',p.stdout)
        self.assertIn('/data/data/com.termux/files/usr/bin/bash',self.marker.read_text())
        self.assertIn(str(self.worker),self.marker.read_text())
        self.assertIn('START_REQUESTED_NOT_RUNNING_PROOF',(self.auto/'boot-events.log').read_text())
    def test_05_gate_wrong_content_or_permissions_fails_closed(self):
        self.enable.write_text('GO\n');self.enable.chmod(0o600)
        self.assertIn('HOLD=ENABLE_CONTENT',self.run_hook().stderr)
        self.approve_fixture();self.enable.chmod(0o666)
        self.assertIn('HOLD=ENABLE_PERMISSIONS',self.run_hook().stderr)
        self.assertFalse(self.marker.exists())
    def test_06_tampered_worker_or_gate_symlink_blocked(self):
        self.approve_fixture();self.worker.write_bytes(self.worker.read_bytes()+b'tamper')
        self.assertIn('HOLD=WORKER_PIN',self.run_hook().stderr)
        self.assertFalse(self.marker.exists())
        self.worker.unlink();shutil.copyfile(ORIGINAL,self.worker)
        self.enable.unlink(); self.enable.symlink_to(self.worker)
        self.assertIn('HOLD=ENABLE_PATH',self.run_hook().stderr)
    def test_07_unsafe_log_and_no_recreation_of_missing_parent(self):
        self.approve_fixture();(self.auto/'boot-events.log').symlink_to(self.enable)
        self.assertIn('HOLD=LOG_PATH',self.run_hook().stderr)
        self.assertFalse(self.marker.exists())
        (self.auto/'boot-events.log').unlink();shutil.rmtree(self.auto)
        self.assertIn('HOLD=UNSAFE_PARENT',self.run_hook().stderr)
        self.assertFalse(self.auto.exists())
    def test_08_world_writable_log_refused(self):
        self.approve_fixture()
        log = self.auto / "boot-events.log"
        log.write_text("historical log\n")
        log.chmod(0o666)
        self.assertIn("HOLD=LOG_PATH", self.run_hook().stderr)
        self.assertFalse(self.marker.exists())
    def test_09_no_install_permission_wakelock_or_broad_shell(self):
        s=HOOK.read_text()
        for disallowed in ('termux-wake-lock','pm install','pkg install','apt install','curl ','eval ','bash -c','gpos-core/jobs','PPF_SELF_INSPECT'):
            self.assertNotIn(disallowed,s)
        self.assertIn('STOP',s)
        self.assertIn('OWNER_BOOT_ENABLE',s)

if __name__=='__main__': unittest.main(verbosity=2)
