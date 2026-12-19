"""Isolated Linux safety fixtures only. No S9 boot, phone work, Supabase jobs or real daemon."""
import hashlib, os, pathlib, shutil, subprocess, tempfile, unittest, time

HERE=pathlib.Path(__file__).parent
S=HERE/'GPOS_Job003_Stage13E_OneBoot_SignedReceiver_Gate_v01.sh'
FILES={
  '97-gpos-stage13d-safe-probe-v01':(HERE/'sources/GPOS_Job003_Stage13D_SAFE_STOP_BootProbe_v01.sh','1baffd15e251b6768ae930daf93f176fdfc361d8019179c1f1dcf53181a9fd03'),
  '98-gpos-hands-job003-stage13d-v02':(HERE/'sources/s9_job003_boot_gate_v02_dormant.sh','45bf85e06f9c8aa5433b141812562e3f2b8c91eceba2ea96a810064a0bbec369'),
  '99-gpos-hands-job003':(pathlib.Path('/mnt/data/boot_sources/s9_job003_boot_gate_v01.sh'),'a3dc233387d2d77b0e00baf4097490c5a6152786c307d46b44bbb27630ec1375'),
}
# Fix exact pin from source; fixture confirms all actual source digests.
FILES['99-gpos-hands-job003']=(FILES['99-gpos-hands-job003'][0],'a3dc233387d2d77b0e00baf4097490c5a6152786c307d46b44bbb27630ec1375')
STARTER=pathlib.Path('/mnt/data/boot_sources/GPOS_Job003_Stage13B_S9_Supervised_SignedLifecycle_v01.sh')
REPORTER=pathlib.Path('/mnt/data/boot_sources/gpos_s9_stage13_lifecycle_reporter_v01.py')
NONCE='a'*32
EXP=str(int(time.time())+1200)
NOW='uuid:'+pathlib.Path('/proc/sys/kernel/random/boot_id').read_text().strip()
PRE='uuid:00000000-0000-4000-8000-000000000000'

class Gate(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.source=S.read_bytes()
  cls.assertions={
   'syntax':subprocess.run(['bash','-n',str(S)],capture_output=True).returncode==0,
   'no_script_write':b'OWNER_STAGE13E_ONE_BOOT' in cls.source and b'set -euo pipefail' in cls.source,
   'source_sha':len(hashlib.sha256(cls.source).hexdigest())==64,
  }
  assert all(cls.assertions.values()),cls.assertions
  for name,(path,sha) in FILES.items():
   actual=hashlib.sha256(path.read_bytes()).hexdigest()
   assert actual==sha,(name,actual,sha)
  assert hashlib.sha256(STARTER.read_bytes()).hexdigest()=='9921d659e87d4b869e87e3a04560c0e0cd940a2f72880cf4789c28e3a1a91d51'
  assert hashlib.sha256(REPORTER.read_bytes()).hexdigest()=='9f2c610871f79935c9988bb34af148d5c883a679795371b3ec1dff5cb09c3a17'
 def setUp(self):
  self.t=tempfile.TemporaryDirectory();self.addCleanup(self.t.cleanup)
  self.root=pathlib.Path(self.t.name); self.home=self.root/'home'
  self.a=self.home/'GPOS/Hands/Auto';self.a.mkdir(parents=True,mode=0o700);self.a.chmod(0o700)
  self.b=self.home/'.termux/boot';self.b.mkdir(parents=True,mode=0o700);self.b.chmod(0o700)
  for name,(src,sha) in FILES.items():
   shutil.copyfile(src,self.b/name);(self.b/name).chmod(0o700)
  for src,name in [(STARTER,'s9_stage13c_supervised_start_v01.sh'),(REPORTER,'gpos_s9_stage13_lifecycle_reporter_v01.py')]:
   shutil.copyfile(src,self.a/name);(self.a/name).chmod(0o600)
  (self.a/'STOP').touch(mode=0o600);(self.a/'STOP').chmod(0o600)
  self.receipt=self.a/'stage13d-safe-boot-probe-v01.receipt'
  self.receipt.write_text('S9_STAGE13D_SAFE_BOOT_PROBE=EXECUTED_STOP_PRESERVED\nPOSTBOOT='+PRE+'\n');self.receipt.chmod(0o600)
  self.arm=self.a/'OWNER_STAGE13E_ONE_BOOT'
  self.arm.write_text('OWNER_APPROVED_S9_STAGE13E_ONE_BOOT_V01 '+PRE+' '+NONCE+' '+EXP+'\n');self.arm.chmod(0o600)
  self.log=self.a/'stage13e-one-boot-events.log'
  self.bin=self.root/'bin';self.bin.mkdir()
  for command in ['stat','sha256sum','cat','awk','head','sed','wc','rm','date','bash','id','cut']:
   full=shutil.which(command);assert full
   (self.bin/command).symlink_to(full)
  fake=self.bin/'nohup';fake.write_text('#!/bin/sh\nprintf "CALLED\\n" >> "$HOME/fake_launches"\nexit 0\n');fake.chmod(0o755)
  self.sh=self.root/'fixture_gate.sh';self.sh.write_bytes(self.source.replace(b"PFX='/data/data/com.termux/files/usr/bin'",("PFX='"+str(self.bin)+"'").encode()));self.sh.chmod(0o700)
 def runit(self):
  env=os.environ.copy();env['HOME']=str(self.home)
  return subprocess.run(['/bin/bash',str(self.sh)],capture_output=True,text=True,timeout=8,env=env)
 def safe(self):
  self.assertTrue((self.a/'STOP').exists());self.assertEqual((self.a/'STOP').read_bytes(),b'')
 def reject(self,code=None):
  p=self.a/'STOP'
  before=(p.is_symlink(),p.exists(),p.read_bytes() if p.is_file() and not p.is_symlink() else None)
  r=self.runit();self.assertNotEqual(r.returncode,0,r.stdout+r.stderr)
  if code:self.assertIn(code,r.stdout+r.stderr)
  after=(p.is_symlink(),p.exists(),p.read_bytes() if p.is_file() and not p.is_symlink() else None)
  self.assertEqual(before,after)
  self.assertFalse((self.home/'fake_launches').exists())
 def test_valid_one_shot(self):
  r=self.runit();self.assertEqual(r.returncode,0,r.stdout+r.stderr);self.assertIn('START_REQUESTED_NOT_RUNNING_PROOF',r.stdout)
  self.safe();self.assertFalse(self.arm.exists())
  for _ in range(30):
   if (self.home/'fake_launches').exists():break
   time.sleep(0.05)
  self.assertEqual((self.home/'fake_launches').read_text(),'CALLED\n');self.assertTrue(self.log.exists())
  second=self.runit();self.assertEqual(second.returncode,0);self.assertEqual((self.home/'fake_launches').read_text(),'CALLED\n')
 def test_disarmed_is_inert(self):
  self.arm.unlink();r=self.runit();self.assertEqual(r.returncode,0);self.assertFalse(self.log.exists());self.safe()
 def test_same_boot_rejects(self):
  self.arm.write_text('OWNER_APPROVED_S9_STAGE13E_ONE_BOOT_V01 '+NOW+' '+NONCE+' '+EXP+'\n');self.receipt.write_text('S9_STAGE13D_SAFE_BOOT_PROBE=EXECUTED_STOP_PRESERVED\nPOSTBOOT='+NOW+'\n');self.reject('REBOOT_NOT_OBSERVED')
 def test_stop_absent(self):self.a.joinpath('STOP').unlink();self.reject('STOP_NOT_SAFE')
 def test_stop_symlink(self):self.a.joinpath('STOP').unlink();self.a.joinpath('STOP').symlink_to(self.receipt);self.reject('STOP_NOT_SAFE')
 def test_wrong_arm_label(self):self.arm.write_text('BAD '+PRE+' '+NONCE+' '+EXP+'\n');self.reject('ARM_CONTENT')
 def test_arm_symlink(self):self.arm.unlink();self.arm.symlink_to(self.receipt);self.reject('ARM_SYMLINK')
 def test_arm_permissions(self):self.arm.chmod(0o644);self.reject('ARM_PATH')
 def test_arm_extra(self):self.arm.write_text('OWNER_APPROVED_S9_STAGE13E_ONE_BOOT_V01 '+PRE+' '+NONCE+' '+EXP+' extra\n');self.reject('ARM_EXTRA')
 def test_expired_arm(self):self.arm.write_text('OWNER_APPROVED_S9_STAGE13E_ONE_BOOT_V01 '+PRE+' '+NONCE+' '+str(int(time.time())-30)+'\n');self.reject('ARM_EXPIRED_OR_FUTURE')
 def test_far_future_arm(self):self.arm.write_text('OWNER_APPROVED_S9_STAGE13E_ONE_BOOT_V01 '+PRE+' '+NONCE+' '+str(int(time.time())+100000)+'\n');self.reject('ARM_EXPIRED_OR_FUTURE')
 def test_wrong_prior_boot(self):self.receipt.write_text('S9_STAGE13D_SAFE_BOOT_PROBE=EXECUTED_STOP_PRESERVED\nPOSTBOOT=uuid:11111111-1111-4111-8111-111111111111\n');self.reject('PRIOR_BOOT_MISMATCH')
 def test_bad_prior_receipt(self):self.receipt.write_text('NOT_PROVEN\nPOSTBOOT='+PRE+'\n');self.reject('SAFE_BOOT_STATUS')
 def test_original_tamper(self):self.b.joinpath('99-gpos-hands-job003').write_text('evil');self.reject('ORIGINAL_HOOK_PIN')
 def test_v02_tamper(self):self.b.joinpath('98-gpos-hands-job003-stage13d-v02').write_text('evil');self.reject('V02_HOOK_PIN')
 def test_probe_tamper(self):self.b.joinpath('97-gpos-stage13d-safe-probe-v01').write_text('evil');self.reject('PROBE_PIN')
 def test_starter_tamper(self):self.a.joinpath('s9_stage13c_supervised_start_v01.sh').write_text('evil');self.reject('STARTER_PIN')
 def test_reporter_tamper(self):self.a.joinpath('gpos_s9_stage13_lifecycle_reporter_v01.py').write_text('evil');self.reject('REPORTER_PIN')
 def test_old_enable_present(self):self.a.joinpath('OWNER_BOOT_ENABLE').touch();self.reject('OTHER_ACTIVATION')
 def test_old_v02_arm_present(self):self.a.joinpath('OWNER_BOOT_V02_ONE_SHOT').touch();self.reject('OTHER_ACTIVATION')
 def test_probe_arm_present(self):self.a.joinpath('OWNER_STAGE13D_PROBE_ONCE').touch();self.reject('OTHER_ACTIVATION')
 def test_worker_lock_present(self):self.a.joinpath('LOCK').mkdir();self.reject('WORKER_ALREADY_ACTIVE')
 def test_bad_log_symlink(self):self.log.symlink_to(self.receipt);self.reject('LOG_UNSAFE')
 def test_auto_bad_mode(self):self.a.chmod(0o755);self.reject('AUTO_DIRECTORY_MODE')
 def test_no_new_boot_authority_strings(self):
  for token in (b'termux-wake-lock',b'rm -- "$STOP"',b'OWNER_BOOT_ENABLE\"\n( set -C',b'PPF_RUN_SHELL',b'export SERVICE_ROLE'):
   self.assertNotIn(token,self.source)
if __name__=='__main__':unittest.main(verbosity=2)
