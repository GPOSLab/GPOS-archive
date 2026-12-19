import hashlib,os,pathlib,shutil,subprocess,tempfile,time,unittest
HERE=pathlib.Path(__file__).parent
INSTALL=HERE/'GPOS_Job003_Stage13E_OneBoot_Installer_v01.py'
GATE=HERE/'GPOS_Job003_Stage13E_OneBoot_SignedReceiver_Gate_v01.sh'
SOURCES={
'97-gpos-stage13d-safe-probe-v01':HERE/'sources/GPOS_Job003_Stage13D_SAFE_STOP_BootProbe_v01.sh',
'98-gpos-hands-job003-stage13d-v02':HERE/'sources/s9_job003_boot_gate_v02_dormant.sh',
'99-gpos-hands-job003':pathlib.Path('/mnt/data/boot_sources/s9_job003_boot_gate_v01.sh')}
NOW='uuid:'+pathlib.Path('/proc/sys/kernel/random/boot_id').read_text().strip()
class Installer(unittest.TestCase):
 def setUp(self):
  self.t=tempfile.TemporaryDirectory();self.addCleanup(self.t.cleanup)
  self.h=pathlib.Path(self.t.name)/'home';self.a=self.h/'GPOS/Hands/Auto';self.b=self.h/'.termux/boot'
  self.a.mkdir(parents=True,mode=0o700);self.a.chmod(0o700);self.b.mkdir(parents=True,mode=0o700);self.b.chmod(0o700)
  for name,s in SOURCES.items():shutil.copyfile(s,self.b/name);(self.b/name).chmod(0o700)
  self.stop=self.a/'STOP';self.stop.touch(mode=0o600);self.stop.chmod(0o600)
  self.receipt=self.a/'stage13d-safe-boot-probe-v01.receipt'
  self.receipt.write_text('S9_STAGE13D_SAFE_BOOT_PROBE=EXECUTED_STOP_PRESERVED\nPREBOOT=uuid:11111111-1111-4111-8111-111111111111\nPOSTBOOT='+NOW+'\n');self.receipt.chmod(0o600)
  self.arm=self.a/'OWNER_STAGE13E_ONE_BOOT';self.gate=self.b/'96-gpos-stage13e-oneboot-v01'
 def runit(self):
  env=os.environ.copy();env['HOME']=str(self.h)
  return subprocess.run(['python',str(INSTALL)],env=env,capture_output=True,text=True,timeout=7)
 def reject(self,why):
  r=self.runit();self.assertEqual(r.returncode,45,r.stdout+r.stderr);self.assertIn('S9_STAGE13E_SETUP_HOLD='+why,r.stdout+r.stderr);self.assertFalse(self.arm.exists());
 def test_happy_path(self):
  r=self.runit();self.assertEqual(r.returncode,0,r.stdout+r.stderr)
  self.assertIn('GATE_STAGED_STOP_PRESERVED',r.stdout)
  self.assertEqual(self.stop.read_bytes(),b'')
  self.assertEqual(self.gate.read_bytes(),GATE.read_bytes())
  self.assertEqual(self.gate.stat().st_mode&0o777,0o700)
  self.assertEqual(self.arm.stat().st_mode&0o777,0o600)
  x=self.arm.read_text().strip().split()
  self.assertEqual(len(x),4);self.assertEqual(x[1],NOW)
  self.assertGreater(int(x[3]),int(time.time()));self.assertLessEqual(int(x[3]),int(time.time())+1800)
  r2=self.runit();self.assertEqual(r2.returncode,45);self.assertIn('UNEXPECTED_ARM',r2.stdout)
 def test_stop_missing(self):self.stop.unlink();self.reject('STOP_REQUIRED')
 def test_stop_wrong_mode(self):self.stop.chmod(0o644);self.reject('STOP_REQUIRED')
 def test_missing_receipt(self):self.receipt.unlink();self.reject('SAFE_PROOF_FILE')
 def test_wrong_previous_boot(self):self.receipt.write_text('S9_STAGE13D_SAFE_BOOT_PROBE=EXECUTED_STOP_PRESERVED\nPOSTBOOT=uuid:00000000-0000-0000-0000-000000000000\n');self.reject('NOT_PREVIOUS_VERIFIED_BOOT')
 def test_receipt_status_bad(self):self.receipt.write_text('NOT_PROVEN\nPOSTBOOT='+NOW+'\n');self.reject('SAFE_PROOF_STATUS')
 def test_arm_collision(self):self.arm.touch();r=self.runit();self.assertEqual(r.returncode,45);self.assertIn('UNEXPECTED_ARM',r.stdout)
 def test_gate_collision(self):self.gate.touch();self.reject('GATE_ALREADY_STAGED')
 def test_unknown_boot_file(self):(self.b/'01-unknown').touch();self.reject('UNKNOWN_BOOT_ENTRY')
 def test_original_tamper(self):(self.b/'99-gpos-hands-job003').write_text('bad');self.reject('EXISTING_HOOK_PIN')
 def test_v02_tamper(self):(self.b/'98-gpos-hands-job003-stage13d-v02').write_text('bad');self.reject('EXISTING_HOOK_PIN')
 def test_probe_tamper(self):(self.b/'97-gpos-stage13d-safe-probe-v01').write_text('bad');self.reject('EXISTING_HOOK_PIN')
 def test_active_worker(self):(self.a/'LOCK').mkdir();self.reject('WORKER_ACTIVE')
 def test_old_enable(self):(self.a/'OWNER_BOOT_ENABLE').touch();self.reject('UNEXPECTED_ARM')
 def test_untrusted_dir(self):self.a.chmod(0o777);self.reject('MODE')
 def test_source_integrity_and_syntax(self):
  self.assertEqual(hashlib.sha256(GATE.read_bytes()).hexdigest(),'4865f04c7229bade5f019444448c2d8077d7db75ce8d456b9ed70a4a6a2fb967')
  self.assertEqual(GATE.stat().st_size,4999)
  self.assertEqual(subprocess.run(['bash','-n',str(GATE)]).returncode,0)
if __name__=='__main__':unittest.main(verbosity=2)
