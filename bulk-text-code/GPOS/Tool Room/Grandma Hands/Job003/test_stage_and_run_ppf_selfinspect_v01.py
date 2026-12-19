import hashlib,os,subprocess,tempfile,shutil,unittest
from pathlib import Path
HERE=Path(__file__).parent
BOOT=HERE/'stage_and_run_ppf_selfinspect_v01.sh'
SRC=HERE/'gpos_s9_ppf_selfinspect_v01.py'
PIN='2b09a59ed431cd4a730f95bb7249b3a14c9026abdba093d1ae969db22668685c'
class BootstrapTests(unittest.TestCase):
 def setUp(self):
  self.temp=tempfile.TemporaryDirectory();self.addCleanup(self.temp.cleanup)
  self.home=Path(self.temp.name)
  self.hands=self.home/'GPOS'/'Hands';self.hands.mkdir(parents=True)
  (self.hands/'PPF_v0_1').mkdir()
  self.key=self.hands/'s9-core.key'
  subprocess.run(['openssl','genpkey','-algorithm','RSA','-pkeyopt','rsa_keygen_bits:2048','-out',str(self.key)],capture_output=True,check=True)
  self.bin=self.home/'bin';self.bin.mkdir()
  curl=self.bin/'curl';curl.write_text('#!/usr/bin/env python3\nimport os,shutil,sys\nargs=sys.argv[1:]\nassert any("x-core-signature:" in a for a in args)\nassert args[-1].endswith("/hands-s9/ppf/v01/gpos_s9_ppf_selfinspect_v01.py")\nshutil.copyfile(os.environ["SRC_FIXTURE"],args[args.index("-o")+1])\n');curl.chmod(0o755)
  p=self.bin/'python';p.write_text('#!/bin/sh\ncase "$1" in\n  -) exec /usr/bin/python3 "$@" ;;\n  */gpos_s9_ppf_selfinspect_v01.py) echo S9_PPF_BOOTSTRAP_TEST_SESSION ;;\n  *) exec /usr/bin/python3 "$@" ;;\nesac\n');p.chmod(0o755)
  self.env={**os.environ,'HOME':str(self.home),'PATH':str(self.bin)+':'+os.environ['PATH'],'SRC_FIXTURE':str(SRC)}
 def runit(self):return subprocess.run(['bash',str(BOOT)],env=self.env,capture_output=True,text=True,timeout=20)
 def test_bash_n(self):self.assertEqual(subprocess.run(['bash','-n',str(BOOT)]).returncode,0)
 def test_first_exact_staging_and_handoff(self):
  x=self.runit();self.assertEqual(x.returncode,0,x.stderr)
  t=self.hands/'PPF_v0_1'/'gpos_s9_ppf_selfinspect_v01.py'
  self.assertEqual(hashlib.sha256(t.read_bytes()).hexdigest(),PIN)
  self.assertIn('S9_PPF_BOOTSTRAP_TEST_SESSION',x.stdout)
 def test_second_run_reuses_pinned_source(self):
  self.assertEqual(self.runit().returncode,0)
  self.env['SRC_FIXTURE']=str(self.home/'nonexistent-source')
  second=self.runit();self.assertEqual(second.returncode,0,second.stderr)
  self.assertIn('S9_PPF_BOOTSTRAP_TEST_SESSION',second.stdout)
 def test_wrong_hash_holds_no_target(self):
  bad=self.home/'bad';bad.write_bytes(SRC.read_bytes()+b'X')
  self.env['SRC_FIXTURE']=str(bad)
  x=self.runit()
  self.assertNotEqual(x.returncode,0)
  self.assertIn('DOWNLOADED_SOURCE_HASH',x.stderr)
  self.assertFalse((self.hands/'PPF_v0_1'/'gpos_s9_ppf_selfinspect_v01.py').exists())
 def test_existing_tampered_handler_holds(self):
  dst=self.hands/'PPF_v0_1'/'gpos_s9_ppf_selfinspect_v01.py';dst.write_bytes(b'bad code')
  x=self.runit();self.assertNotEqual(x.returncode,0)
  self.assertIn('STAGED_HANDLER_HASH',x.stderr)
  self.assertEqual(dst.read_bytes(),b'bad code')
 def test_staging_root_symlink_holds(self):
  d=self.hands/'PPF_v0_1';d.rename(self.hands/'original');d.symlink_to(self.hands/'original')
  x=self.runit();self.assertNotEqual(x.returncode,0)
  self.assertIn('STAGE9_MISSING',x.stderr)
if __name__=='__main__':unittest.main(verbosity=2)
