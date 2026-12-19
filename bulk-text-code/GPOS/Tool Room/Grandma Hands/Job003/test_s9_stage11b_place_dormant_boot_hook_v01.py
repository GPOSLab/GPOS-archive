import hashlib, os, pathlib, shutil, subprocess, tempfile, unittest
BASE=pathlib.Path(__file__).parent
SCRIPT=BASE/'s9_stage11b_place_dormant_boot_hook_v01.sh'
SRC=pathlib.Path('/mnt/data/gpos_stage11b_lab/s9_job003_boot_gate_v01.sh')
WORKER=pathlib.Path('/mnt/data/gpos_stage11b_lab/s9_job003_ppf_auto_worker_v01.sh')
class Checks(unittest.TestCase):
 def setUp(self):
  self.t=tempfile.TemporaryDirectory(); self.addCleanup(self.t.cleanup)
  self.home=pathlib.Path(self.t.name)/'home';self.auto=self.home/'GPOS'/'Hands'/'Auto';self.auto.mkdir(parents=True,mode=0o700)
  self.boot=self.home/'.termux'/'boot';self.boot.mkdir(parents=True,mode=0o700)
  self.source=self.auto/SRC.name; self.worker=self.auto/WORKER.name
  shutil.copyfile(SRC,self.source);shutil.copyfile(WORKER,self.worker)
  self.source.chmod(0o600);self.worker.chmod(0o600)
  self.hook=self.boot/'99-gpos-hands-job003'
 def run_stage(self):
  return subprocess.run(['bash',str(SCRIPT)],env={**os.environ,'HOME':str(self.home)},capture_output=True,text=True,timeout=8)
 def test_01_syntax(self):
  self.assertEqual(subprocess.run(['bash','-n',str(SCRIPT)]).returncode,0)
 def test_02_success_exact_unexecuted_copy(self):
  result=self.run_stage();self.assertEqual(result.returncode,0,result.stderr)
  self.assertIn('S9_STAGE11B_DORMANT_HOOK_STAGED_NO_EXECUTION',result.stdout)
  self.assertEqual(self.hook.read_bytes(),SRC.read_bytes());self.assertEqual(self.hook.stat().st_mode&0o777,0o700)
  self.assertFalse((self.auto/'OWNER_BOOT_ENABLE').exists())
  self.assertFalse((self.auto/'boot-events.log').exists())
  self.assertFalse((self.auto/'worker.log').exists())
  self.assertFalse((self.auto/'LOCK').exists())
  self.assertEqual(self.source.stat().st_mode&0o777,0o600)
 def test_03_source_tamper_rejected(self):
  self.source.write_bytes(self.source.read_bytes()+b'X');r=self.run_stage()
  self.assertIn('HOLD=SOURCE_PIN',r.stderr);self.assertFalse(self.hook.exists())
 def test_04_worker_tamper_rejected(self):
  self.worker.write_bytes(self.worker.read_bytes()+b'X');r=self.run_stage()
  self.assertIn('HOLD=SOURCE_PIN',r.stderr);self.assertFalse(self.hook.exists())
 def test_05_existing_boot_item_preserved(self):
  x=self.boot/'other';x.write_text('untouched');r=self.run_stage()
  self.assertIn('HOLD=BOOT_NOT_EMPTY',r.stderr);self.assertEqual(x.read_text(),'untouched');self.assertFalse(self.hook.exists())
 def test_06_enable_marker_refused(self):
  (self.auto/'OWNER_BOOT_ENABLE').write_text('request');r=self.run_stage()
  self.assertIn('HOLD=BOOT_ENABLE_PRESENT',r.stderr);self.assertFalse(self.hook.exists())
 def test_07_boot_dir_symlink_refused(self):
  shutil.rmtree(self.boot);other=self.home/'target';other.mkdir();self.boot.symlink_to(other,target_is_directory=True)
  r=self.run_stage();self.assertIn('HOLD=BOOT_DIR',r.stderr);self.assertFalse((other/'99-gpos-hands-job003').exists())
 def test_08_directory_mode_refused(self):
  self.boot.chmod(0o755);r=self.run_stage();self.assertIn('HOLD=BOOT_DIR',r.stderr);self.assertFalse(self.hook.exists())
 def test_09_second_run_no_clobber(self):
  self.assertEqual(self.run_stage().returncode,0);before=self.hook.read_bytes();r=self.run_stage()
  self.assertIn('HOLD=BOOT_NOT_EMPTY',r.stderr);self.assertEqual(self.hook.read_bytes(),before)
 def test_10_source_absent_refused(self):
  self.source.unlink();r=self.run_stage();self.assertIn('HOLD=SOURCE_PATH_OR_MODE',r.stderr);self.assertFalse(self.hook.exists())
if __name__=='__main__':unittest.main(verbosity=2)
