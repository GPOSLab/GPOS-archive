from pathlib import Path
import hashlib, os, subprocess, shutil, tempfile, unittest
ROOT=Path(__file__).parent
S=ROOT/'s9_stage11b_signed_two_sources_v01.sh'
W=Path('/mnt/data/gpos_stage11b_lab/s9_job003_ppf_auto_worker_v01.sh')
B=Path('/mnt/data/gpos_stage11b_readback/s9_job003_boot_gate_v01.sh')
PINS={'s9_job003_ppf_auto_worker_v01.sh':(W,'c668659f09c358413233ddea6bbb32b8ae71df3016768e2f890ceab2100e4448',3873), 's9_job003_boot_gate_v01.sh':(B,'a3dc233387d2d77b0e00baf4097490c5a6152786c307d46b44bbb27630ec1375',1942)}
class Stage11BTests(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory(); self.addCleanup(self.tmp.cleanup)
  self.root=Path(self.tmp.name);self.home=self.root/'home';self.H=self.home/'GPOS'/'Hands';self.H.mkdir(parents=True); self.A=self.H/'Auto'
  (self.H/'s9-core.key').write_text('DUMMY NO REAL KEY');(self.H/'s9-core.key').chmod(0o600)
  (self.H/'s9-core.pub.der').write_text('DUMMY NO REAL PUBLIC KEY')
  self.bin=self.root/'bin';self.bin.mkdir()
  (self.bin/'openssl').write_text('#!/bin/sh\ncase "$1" in rand) echo 0123456789abcdef0123456789abcdef;; dgst) cat >/dev/null; printf "fake";; base64) cat >/dev/null; echo ZmFrZQ==;; esac\n')
  (self.bin/'curl').write_text('#!/bin/sh\ncase "${FAKE_CURL_MODE:-ok}" in fail) exit 22;; esac\nout="";url=""\nwhile [ $# -gt 0 ]; do\n  if [ "$1" = "-o" ]; then shift;out="$1"; fi\n  url="$1";shift\ndone\ncase "$url" in\n  */s9_job003_ppf_auto_worker_v01.sh) f="$FAKE_WORKER";;\n  */s9_job003_boot_gate_v01.sh) f="$FAKE_BOOT";;\n  *) exit 35;;\nesac\ncase "${FAKE_CURL_MODE:-ok}" in tamper) echo TAMPER > "$out";; *) cp "$f" "$out";; esac\n')
  (self.bin/'sha256sum').write_text('#!/bin/sh\ncase "$1" in */s9-core.pub.der) echo "d881358430718cbea4afcb19d4c182854f5062d96d07677a85116999df01aa8e  $1";; *) exec /usr/bin/sha256sum "$@";; esac\n')
  for f in self.bin.iterdir():f.chmod(0o755)
  self.env={**os.environ,'HOME':str(self.home),'PATH':str(self.bin)+os.pathsep+os.environ['PATH'],'FAKE_WORKER':str(W),'FAKE_BOOT':str(B)}
 def run_stage(self,mode='ok'):
  return subprocess.run(['bash',str(S)],env={**self.env,'FAKE_CURL_MODE':mode},capture_output=True,text=True,timeout=12)
 def test_positive_stages_two_only(self):
  p=self.run_stage();self.assertEqual(p.returncode,0,(p.stdout,p.stderr));self.assertIn('S9_STAGE11B_SOURCE_STAGED_ONLY_NO_EXECUTION',p.stdout)
  self.assertEqual({f.name for f in self.A.iterdir()},set(PINS))
  for name,(src,hashv,size) in PINS.items():
   self.assertEqual((self.A/name).read_bytes(),src.read_bytes());self.assertEqual(hashlib.sha256((self.A/name).read_bytes()).hexdigest(),hashv)
 def test_repeat_reuses_exact_files(self):
  self.assertEqual(self.run_stage().returncode,0)
  self.assertEqual(self.run_stage().returncode,0)
  self.assertEqual({f.name for f in self.A.iterdir()},set(PINS))
 def test_tampered_remote_refuses_without_stage(self):
  p=self.run_stage('tamper');self.assertNotEqual(p.returncode,0);self.assertIn('HOLD=SIZE',p.stderr);self.assertFalse(self.A.exists())
 def test_transport_error_no_stage(self):
  p=self.run_stage('fail');self.assertNotEqual(p.returncode,0);self.assertIn('HOLD=SIGNED_GET',p.stderr);self.assertFalse(self.A.exists())
 def test_existing_collision_refused_and_unchanged(self):
  self.A.mkdir(mode=0o700);(self.A/'s9_job003_ppf_auto_worker_v01.sh').write_text('wrong')
  p=self.run_stage();self.assertNotEqual(p.returncode,0);self.assertIn('HOLD=EXISTING_COLLISION',p.stderr)
  self.assertEqual((self.A/'s9_job003_ppf_auto_worker_v01.sh').read_text(),'wrong')
 def test_target_symlink_refused(self):
  self.A.mkdir(mode=0o700);target=self.H/'protected';target.write_text('secret');(self.A/'s9_job003_ppf_auto_worker_v01.sh').symlink_to(target)
  p=self.run_stage();self.assertNotEqual(p.returncode,0);self.assertIn('HOLD=EXISTING_COLLISION',p.stderr);self.assertEqual(target.read_text(),'secret')
 def test_missing_key_no_fetch(self):
  (self.H/'s9-core.key').unlink();p=self.run_stage();self.assertNotEqual(p.returncode,0);self.assertIn('HOLD=KEY',p.stderr);self.assertFalse(self.A.exists())
 def test_no_persistence_and_no_command_expansion(self):
  x=S.read_text()
  for banned in ['termux-wake-lock','--session','nohup','/poll','/receipt','mkdir -p "$HOME/.termux/boot"','OWNER_APPROVED_S9_STAGE11B_BOOT_V1','pm install','eval ']:self.assertNotIn(banned,x)
  self.assertNotIn('rm -rf -- "$A"',x)
 def test_boot_enable_preexisting_hold(self):
  self.A.mkdir(mode=0o700);(self.A/'OWNER_BOOT_ENABLE').write_text('OLD_DO_NOT_TOUCH')
  p=self.run_stage();self.assertNotEqual(p.returncode,0);self.assertIn('HOLD=ENABLE_ALREADY_PRESENT',p.stderr);self.assertEqual((self.A/'OWNER_BOOT_ENABLE').read_text(),'OLD_DO_NOT_TOUCH')
 def test_nonempty_boot_folder_hold(self):
  boot=self.home/'.termux'/'boot';boot.mkdir(parents=True);(boot/'other-script.sh').write_text('#!/bin/sh')
  p=self.run_stage();self.assertNotEqual(p.returncode,0);self.assertIn('HOLD=BOOT_NOT_EMPTY',p.stderr);self.assertFalse(self.A.exists())
 def test_empty_boot_folder_does_not_gain_scripts(self):
  boot=self.home/'.termux'/'boot';boot.mkdir(parents=True);p=self.run_stage()
  self.assertEqual(p.returncode,0,p.stderr);self.assertEqual(list(boot.iterdir()),[])
if __name__=='__main__':unittest.main(verbosity=2)
