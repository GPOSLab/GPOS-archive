from pathlib import Path
import hashlib
import os
import subprocess
import tempfile
import unittest

ROOT=Path('/mnt/data')
OLD=ROOT/'GPOS_Job003_Stage12D_S9_Supervised_v02_Trial_2026-11-18.sh'
NEW=ROOT/'GPOS_Job003_Stage13B_S9_Supervised_SignedLifecycle_v01.sh'
REPORTER=ROOT/'gpos_s9_stage13_lifecycle_reporter_v01.py'
class Guarded(unittest.TestCase):
    def test_protected_original_exact(self):
        self.assertEqual(hashlib.sha256(OLD.read_bytes()).hexdigest(),'6bbb97f60f0877dd1a39fd4b549ce730605b852609a1623b95e9e48000b5a358')
    def test_shell_syntax(self):
        r=subprocess.run(['bash','-n',str(NEW)],capture_output=True,text=True)
        self.assertEqual(r.returncode,0,r.stderr)
    def test_reporter_pin_exact(self):
        self.assertIn(hashlib.sha256(REPORTER.read_bytes()).hexdigest(),NEW.read_text())
    def test_stop_after_fresh_marker(self):
        s=NEW.read_text()
        self.assertLess(s.index('SHIFT_STOPPED'),s.index('--phase STOP_VERIFIED'))
        self.assertLess(s.index("stop_request\n[ -f \"$STOP\""),s.index('--phase STOP_VERIFIED'))
    def test_ready_after_lock_live_verified(self):
        s=NEW.read_text()
        self.assertLess(s.index('WORKER_NOT_READY'),s.index('--phase READY'))
        self.assertLess(s.index('--phase READY'),s.index('WORKER_READY_FOR_ONE_JOB'))
    def test_no_extra_workers_and_no_boot_activation(self):
        s=NEW.read_text();old=OLD.read_text()
        self.assertEqual(s.count('nohup bash "$W"'),1)
        self.assertEqual(s.count('nohup sh -c'),1)
        self.assertEqual(s.count('rm -- "$STOP"'),1)
        self.assertEqual(s.count('OWNER_BOOT_ENABLE'),old.count('OWNER_BOOT_ENABLE'))
    def test_no_device_job_dispatch(self):
        s=NEW.read_text()
        self.assertNotIn('gpos_core_jobs',s)
        self.assertNotIn('INSERT INTO',s)
    def test_no_home_negative(self):
        with tempfile.TemporaryDirectory() as d:
            # Missing pinned reporter rejects before any activation, no writes.
            p=subprocess.run(['bash',str(NEW)],env={**os.environ,'HOME':d},capture_output=True,text=True,timeout=10)
            self.assertEqual(p.returncode,45)
            self.assertIn('S9_STAGE13_HOLD=REPORTER_PIN',p.stdout)
            self.assertFalse((Path(d)/'GPOS').exists())
if __name__=='__main__':unittest.main(verbosity=1)
