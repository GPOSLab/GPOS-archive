from pathlib import Path
import os, shutil, subprocess, tempfile, unittest, hashlib
SRC=Path('/mnt/data/GPOS_Job003_Stage13D_SAFE_STOP_BootProbe_v01.sh')
REF=Path('/mnt/data/stage13d_source_qa')

class TestStage13DProbe(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.home=Path(self.tmp.name)
        self.a=self.home/'GPOS/Hands/Auto';self.a.mkdir(parents=True); self.a.chmod(0o700)
        self.b=self.home/'.termux/boot';self.b.mkdir(parents=True);self.b.chmod(0o700)
        self.arm=self.a/'OWNER_STAGE13D_PROBE_ONCE';self.stop=self.a/'STOP'
        self.stop.write_bytes(b'');self.stop.chmod(0o600)
        self.old=self.b/'99-gpos-hands-job003'; self.dorm=self.b/'98-gpos-hands-job003-stage13d-v02'
        for dest,orig in [(self.old,REF/'s9_job003_boot_gate_v01.sh'),(self.dorm,REF/'s9_job003_boot_gate_v02_dormant.sh')]:shutil.copyfile(orig,dest);dest.chmod(0o700)
        self.receipt=self.a/'stage13d-safe-boot-probe-v01.receipt'
    def armfile(self,label='OWNER_APPROVED_S9_SAFE_BOOT_PROBE_V01',before='btime:100000000',nonce='a'*32):
        self.arm.write_text(f'{label} {before} {nonce}\n');self.arm.chmod(0o600)
    def run_probe(self):
        p=subprocess.run(['bash',str(SRC)],env={**os.environ,'HOME':str(self.home)},capture_output=True,text=True,timeout=10)
        return p.returncode,p.stdout,p.stderr
    def expect_hold(self,fragment):
        rc,out,err=self.run_probe();self.assertEqual(rc,43,(out,err));self.assertIn(fragment,err);self.assertFalse(self.receipt.exists())
    def test_01_syntax(self):self.assertEqual(subprocess.run(['bash','-n',str(SRC)]).returncode,0)
    def test_02_no_arm_inert(self):
        rc,o,e=self.run_probe();self.assertEqual(rc,0,(o,e));self.assertFalse(self.receipt.exists());self.assertTrue(self.stop.exists())
    def test_03_safe_proof_and_one_shot(self):
        self.armfile();rc,o,e=self.run_probe();self.assertEqual(rc,0,(o,e));self.assertIn('EXECUTED_STOP_PRESERVED',o)
        self.assertFalse(self.arm.exists());self.assertTrue(self.stop.exists());self.assertIn('NONCE='+'a'*32,self.receipt.read_text());self.assertTrue(self.receipt.read_text().startswith('S9_STAGE13D_SAFE_BOOT_PROBE=EXECUTED_STOP_PRESERVED'))
        rc,o,e=self.run_probe();self.assertEqual(rc,0);self.assertTrue(self.receipt.exists());self.assertFalse(self.arm.exists())
    def test_04_same_boot_hold(self):
        # Get actual live stamp; fixture must fail if no reboot occurred.
        import re
        v=Path('/proc/sys/kernel/random/boot_id').read_text().strip();self.armfile(before='uuid:'+v);self.expect_hold('NO_REBOOT_DETECTED');self.assertTrue(self.arm.exists())
    def test_05_missing_stop_hold(self):self.armfile();self.stop.unlink();self.expect_hold('STOP_NOT_SAFE')
    def test_06_stop_symlink_hold(self):self.armfile();self.stop.unlink();self.stop.symlink_to(self.old);self.expect_hold('STOP_NOT_SAFE')
    def test_07_stop_content_hold(self):self.armfile();self.stop.write_text('x');self.expect_hold('STOP_NOT_SAFE')
    def test_08_stop_mode_hold(self):self.armfile();self.stop.chmod(0o644);self.expect_hold('STOP_NOT_SAFE')
    def test_09_wrong_arm_token(self):self.armfile(label='NOT_APPROVED');self.expect_hold('ARM_CONTENT')
    def test_10_invalid_arm_nonce(self):self.armfile(nonce='z'*32);self.expect_hold('ARM_NONCE')
    def test_11_arm_link_hold(self):self.arm.symlink_to(self.old);self.expect_hold('ARM_LINK')
    def test_12_old_hook_tamper(self):self.armfile();self.old.write_text('fake');self.expect_hold('OLD_HOOK_PIN')
    def test_13_new_hook_tamper(self):self.armfile();self.dorm.write_text('fake');self.expect_hold('DORMANT_PIN')
    def test_14_old_enable_hold(self):self.armfile();(self.a/'OWNER_BOOT_ENABLE').touch();self.expect_hold('OLD_ENABLE')
    def test_15_old_lock_hold(self):self.armfile();(self.a/'LOCK').mkdir();self.expect_hold('WORKER_LOCK')
    def test_16_v02_arm_hold(self):self.armfile();(self.a/'OWNER_BOOT_V02_ONE_SHOT').touch();self.expect_hold('V02_ARM')
    def test_17_receipt_collision_hold(self):
        self.armfile(); self.receipt.write_text('old')
        rc,out,err=self.run_probe();self.assertEqual(rc,43);self.assertIn('RECEIPT_COLLISION',err)
        self.assertEqual(self.receipt.read_text(),'old');self.assertTrue(self.arm.exists())
    def test_18_wrong_arm_mode(self):self.armfile();self.arm.chmod(0o644);self.expect_hold('ARM_MODE')
    def test_19_wrong_boot_dir_mode(self):self.armfile();self.b.chmod(0o755);self.expect_hold('BOOT_MODE')
    def test_20_no_worker_launch_strings(self):
        s=SRC.read_text();self.assertNotIn('nohup ',s);self.assertNotIn('rm -- "$STOP"',s);self.assertNotIn('OWNER_BOOT_ENABLE=',s)
        self.assertIn('pinned "$STOP"',s)

if __name__=='__main__':unittest.main(verbosity=2)
