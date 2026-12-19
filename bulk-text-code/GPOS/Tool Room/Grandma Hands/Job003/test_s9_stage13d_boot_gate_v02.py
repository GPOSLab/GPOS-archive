from __future__ import annotations
import hashlib
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import time
import unittest

HERE=Path(__file__).parent
SOURCE=HERE/'s9_job003_boot_gate_v02_dormant.sh'
OLD=HERE/'boot_sources/s9_job003_boot_gate_v01.sh'
STARTER=HERE/'boot_sources/GPOS_Job003_Stage13B_S9_Supervised_SignedLifecycle_v01.sh'
REPORTER=HERE/'boot_sources/gpos_s9_stage13_lifecycle_reporter_v01.py'

def pin(path):return hashlib.sha256(path.read_bytes()).hexdigest()

class Gate(unittest.TestCase):
    def setUp(self):
        self.t=tempfile.TemporaryDirectory();self.addCleanup(self.t.cleanup)
        self.root=Path(self.t.name);self.home=self.root/'home';self.home.mkdir()
        self.a=self.home/'GPOS/Hands/Auto';self.a.mkdir(parents=True, mode=0o700)
        self.b=self.home/'.termux/boot';self.b.mkdir(parents=True,mode=0o700)
        self.bin=self.root/'bin';self.bin.mkdir()
        for cmd in ('bash','stat','sha256sum','cut','id','cat','wc','rm','date'):
            p=shutil.which(cmd);assert p,(cmd)
            (self.bin/cmd).symlink_to(p)
        m=self.bin/'nohup';m.write_text('#!/bin/bash\nprintf "called:%s\\n" "$*" >> "$TEST_NOHUP_LOG"\n');m.chmod(0o700)
        self.fake_nohup=self.root/'nohup.log'
        self.hook=self.b/'99-gpos-hands-job003';shutil.copy2(OLD,self.hook);self.hook.chmod(0o700)
        self.starter=self.a/'s9_stage13c_supervised_start_v01.sh';shutil.copy2(STARTER,self.starter);self.starter.chmod(0o600)
        self.reporter=self.a/'gpos_s9_stage13_lifecycle_reporter_v01.py';shutil.copy2(REPORTER,self.reporter);self.reporter.chmod(0o600)
        self.stop=self.a/'STOP';self.stop.write_bytes(b'');self.stop.chmod(0o600)
        self.arm=self.a/'OWNER_BOOT_V02_ONE_SHOT'
        self.copy=self.root/'candidate-test-only.sh'
        raw=SOURCE.read_text().replace("PFX='/data/data/com.termux/files/usr/bin'",f"PFX='{self.bin}'")
        assert raw!=SOURCE.read_text();self.copy.write_text(raw);self.copy.chmod(0o700)
    def arm_one(self):
        self.stop.unlink();self.arm.write_text('OWNER_AUTHORIZED_S9_STAGE13D_ONE_BOOT_V02\n');self.arm.chmod(0o600)
    def run_gate(self):
        env=os.environ.copy();env.update({'HOME':str(self.home),'TEST_NOHUP_LOG':str(self.fake_nohup)})
        proc=subprocess.run(['/bin/bash',str(self.copy)],env=env,capture_output=True,text=True,timeout=10)
        return proc
    def test_01_pins_existing(self):
        self.assertEqual(pin(OLD),'a3dc233387d2d77b0e00baf4097490c5a6152786c307d46b44bbb27630ec1375')
        self.assertEqual(pin(STARTER),'9921d659e87d4b869e87e3a04560c0e0cd940a2f72880cf4789c28e3a1a91d51')
        self.assertEqual(pin(REPORTER),'9f2c610871f79935c9988bb34af148d5c883a679795371b3ec1dff5cb09c3a17')
        self.assertEqual(subprocess.run(['/bin/bash','-n',str(SOURCE)]).returncode,0)
    def test_02_stop_default_no_start(self):
        p=self.run_gate();self.assertEqual(p.returncode,0);self.assertIn('OWNER_STOP',p.stdout);self.assertFalse(self.fake_nohup.exists())
    def test_03_stop_is_veto_even_with_arm(self):
        self.arm.write_text('OWNER_AUTHORIZED_S9_STAGE13D_ONE_BOOT_V02\n');self.arm.chmod(0o600)
        p=self.run_gate();self.assertEqual(p.returncode,0);self.assertTrue(self.arm.exists());self.assertIn('OWNER_STOP',p.stdout)
    def test_04_stop_symlink_refuse(self):
        self.stop.unlink();self.stop.symlink_to(self.hook)
        p=self.run_gate();self.assertEqual(p.returncode,43);self.assertIn('STOP_SYMLINK',p.stderr);self.assertFalse(self.fake_nohup.exists())
    def test_05_stop_invalid_mode_refuse(self):
        self.stop.chmod(0o644);p=self.run_gate();self.assertEqual(p.returncode,43);self.assertIn('STOP_UNSAFE',p.stderr)
    def test_06_unarmed_skip(self):
        self.stop.unlink();p=self.run_gate();self.assertEqual(p.returncode,0);self.assertIn('NOT_ARMED',p.stdout)
    def test_07_arm_symlink_refuse(self):
        self.stop.unlink();self.arm.symlink_to(self.hook)
        p=self.run_gate();self.assertEqual(p.returncode,43);self.assertIn('ARM_SYMLINK',p.stderr)
    def test_08_legacy_enable_blocks(self):
        self.arm_one();(self.a/'OWNER_BOOT_ENABLE').write_text('old')
        p=self.run_gate();self.assertEqual(p.returncode,43);self.assertIn('ORIGINAL_ENABLE_PRESENT',p.stderr);self.assertTrue(self.arm.exists());self.assertFalse(self.stop.exists())
    def test_09_live_lock_blocks(self):
        self.arm_one();(self.a/'LOCK').mkdir()
        p=self.run_gate();self.assertEqual(p.returncode,43);self.assertIn('WORKER_ALREADY_ACTIVE',p.stderr)
    def test_10_old_hook_tamper_refuse(self):
        self.arm_one();self.hook.write_text('changed');p=self.run_gate();self.assertEqual(p.returncode,43);self.assertIn('OLD_BOOT_HOOK_PIN',p.stderr)
    def test_11_starter_tamper_refuse(self):
        self.arm_one();self.starter.write_text('bad');p=self.run_gate();self.assertEqual(p.returncode,43);self.assertIn('STARTER_PIN',p.stderr)
    def test_12_reporter_tamper_refuse(self):
        self.arm_one();self.reporter.write_text('bad');p=self.run_gate();self.assertEqual(p.returncode,43);self.assertIn('REPORTER_PIN',p.stderr)
    def test_13_wrong_arm_mode_refuse(self):
        self.arm_one();self.arm.chmod(0o644);p=self.run_gate();self.assertEqual(p.returncode,43);self.assertIn('ARM_MODE',p.stderr)
    def test_14_wrong_arm_content_refuse(self):
        self.arm_one();self.arm.write_text('OWNER_APPROVED_S9_STAGE11B_BOOT_V1');p=self.run_gate();self.assertEqual(p.returncode,43);self.assertIn('ARM_CONTENT',p.stderr)
    def test_15_log_symlink_refuse(self):
        self.arm_one();(self.a/'stage13d-boot-events.log').symlink_to(self.hook)
        p=self.run_gate();self.assertEqual(p.returncode,43);self.assertIn('LOG_UNSAFE',p.stderr)
    def test_16_log_overlimit_refuse(self):
        self.arm_one();f=self.a/'stage13d-boot-events.log';f.write_bytes(b'x'*16385);f.chmod(0o600)
        p=self.run_gate();self.assertEqual(p.returncode,43);self.assertIn('LOG_UNSAFE',p.stderr)
    def test_17_bad_auto_permissions_refuse(self):
        self.a.chmod(0o777);p=self.run_gate();self.assertEqual(p.returncode,43);self.assertIn('AUTO_MODE',p.stderr)
    def test_18_valid_one_shot_requests_only(self):
        self.arm_one();p=self.run_gate();self.assertEqual(p.returncode,0,(p.stdout,p.stderr));self.assertIn('START_REQUESTED_NOT_RUNNING_PROOF',p.stdout)
        self.assertFalse(self.arm.exists());self.assertTrue(self.stop.is_file());self.assertEqual(self.stop.read_bytes(),b'');self.assertEqual(self.stop.stat().st_mode&0o777,0o600)
        self.assertFalse((self.a/'OWNER_BOOT_ENABLE').exists());self.assertEqual(pin(self.hook),pin(OLD))
        self.assertEqual(pin(self.starter),pin(STARTER));self.assertEqual(pin(self.reporter),pin(REPORTER))
        for _ in range(20):
            if self.fake_nohup.exists():break
            time.sleep(.05)
        self.assertIn(str(self.starter),self.fake_nohup.read_text())
    def test_19_second_boot_does_not_repeat(self):
        self.arm_one();p=self.run_gate();self.assertEqual(p.returncode,0)
        q=self.run_gate();self.assertEqual(q.returncode,0);self.assertIn('OWNER_STOP',q.stdout);self.assertFalse(self.arm.exists())
    def test_20_no_permanent_autostart_primitives(self):
        s=SOURCE.read_text();self.assertNotIn('termux-wake-lock',s);self.assertNotIn('termux-job-scheduler',s)
        self.assertNotIn('OWNER_BOOT_ENABLE"',s.split('rm -- "$ARM"')[1])
        self.assertNotIn('curl ',s);self.assertNotIn('wget ',s)

if __name__=='__main__':unittest.main(verbosity=2)
