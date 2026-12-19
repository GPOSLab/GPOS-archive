from pathlib import Path
import tempfile,unittest,os,subprocess,shutil,hashlib,stat
I=Path('/mnt/data/GPOS_Job003_Stage13D_SAFE_STOP_BootProbe_INSTALL_v01.py')
R=Path('/mnt/data/stage13d_source_qa')
class InstallTest(unittest.TestCase):
 def setUp(self):
  self.t=tempfile.TemporaryDirectory();self.addCleanup(self.t.cleanup)
  self.home=Path(self.t.name);self.a=self.home/'GPOS/Hands/Auto';self.a.mkdir(parents=True);self.a.chmod(0o700)
  self.b=self.home/'.termux/boot';self.b.mkdir(parents=True);self.b.chmod(0o700)
  self.stop=self.a/'STOP';self.stop.touch();self.stop.chmod(0o600)
  self.h98=self.b/'98-gpos-hands-job003-stage13d-v02';self.h99=self.b/'99-gpos-hands-job003'
  for d,s in ((self.h98,R/'s9_job003_boot_gate_v02_dormant.sh'),(self.h99,R/'s9_job003_boot_gate_v01.sh')):
   shutil.copyfile(s,d);d.chmod(0o700)
  self.probe=self.b/'97-gpos-stage13d-safe-probe-v01';self.arm=self.a/'OWNER_STAGE13D_PROBE_ONCE';self.receipt=self.a/'stage13d-safe-boot-probe-v01.receipt'
 def run_i(self):
  p=subprocess.run(['python',str(I)],env={**os.environ,'HOME':str(self.home)},capture_output=True,text=True,timeout=10)
  return p.returncode,p.stdout,p.stderr
 def expect_hold(self,s):
  rc,stdout,stderr=self.run_i();self.assertEqual(rc,45);self.assertIn('S9_STAGE13D_SAFE_PROBE_HOLD='+s,stdout);self.assertFalse(self.arm.exists())
 def test_01_success_stage_with_stop(self):
  rc,so,se=self.run_i();self.assertEqual(rc,0,(so,se));self.assertIn('ONE_REBOOT_PROBE_ARMED',so)
  self.assertEqual(stat.S_IMODE(self.probe.stat().st_mode),0o700)
  self.assertEqual(hashlib.sha256(self.probe.read_bytes()).hexdigest(),'1baffd15e251b6768ae930daf93f176fdfc361d8019179c1f1dcf53181a9fd03')
  self.assertEqual(stat.S_IMODE(self.arm.stat().st_mode),0o600)
  self.assertTrue(self.stop.exists());self.assertEqual(self.stop.stat().st_size,0)
  self.assertFalse(self.receipt.exists());self.assertEqual(len(list(self.b.iterdir())),3)
 def test_02_refuse_repeat_and_preserve_old(self):
  self.assertEqual(self.run_i()[0],0);before=self.probe.read_bytes();rc,out,_=self.run_i();self.assertEqual(rc,45);self.assertIn('ACTIVATION_PRESENT',out);self.assertEqual(self.probe.read_bytes(),before)
 def test_03_no_stop(self):self.stop.unlink();self.expect_hold('STOP_REQUIRED')
 def test_04_stop_perms(self):self.stop.chmod(0o644);self.expect_hold('STOP_REQUIRED')
 def test_05_unknown_hook(self):(self.b/'00-unknown').touch();self.expect_hold('UNKNOWN_BOOT_HOOKS')
 def test_06_tampered_old(self):self.h99.write_text('modified');self.expect_hold('ORIGINAL_HOOK_PIN')
 def test_07_missing_bootdir(self):shutil.rmtree(self.b);self.expect_hold('DIRECTORY')
 def test_08_other_arm(self):(self.a/'OWNER_BOOT_V02_ONE_SHOT').touch();self.expect_hold('ACTIVATION_PRESENT')
 def test_09_same_boot_cannot_claim(self):
  self.assertEqual(self.run_i()[0],0)
  p=subprocess.run(['bash',str(self.probe)],env={**os.environ,'HOME':str(self.home)},capture_output=True,text=True)
  self.assertEqual(p.returncode,43,(p.stdout,p.stderr));self.assertIn('NO_REBOOT_DETECTED',p.stderr);self.assertFalse(self.receipt.exists());self.assertTrue(self.arm.exists())
 def test_10_simulated_new_boot(self):
  self.assertEqual(self.run_i()[0],0)
  parts=self.arm.read_text().split();self.arm.write_text(f'{parts[0]} btime:100000000 {parts[2]}\n');self.arm.chmod(0o600)
  p=subprocess.run(['bash',str(self.probe)],env={**os.environ,'HOME':str(self.home)},capture_output=True,text=True)
  self.assertEqual(p.returncode,0,(p.stdout,p.stderr));self.assertIn('EXECUTED_STOP_PRESERVED',p.stdout)
  self.assertTrue(self.stop.exists());self.assertFalse(self.arm.exists());self.assertTrue(self.receipt.exists())
if __name__=='__main__':unittest.main(verbosity=2)
