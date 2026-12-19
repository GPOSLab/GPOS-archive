from __future__ import annotations
import hashlib,os,shutil,subprocess,tempfile,unittest
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=Path('/mnt/data/gpos_stage9_exact_sources')
SCRIPT=HERE/'stage_s9_ppf_v01.sh'
PINS={
 'ppf.py':'e9a97912598cd8727cc0f9e6153856f4c564502aebdef04d0b5fb0dff333791b',
 'gpos_s9_hands_ppf_binding_v01.py':'2a8edb6f2bf693b730c3f41ad9576893c8c1309ffe246a94f7b7fecbf887e2f8',
 'gpos_s9_hands_ppf_session_v01.py':'6aa5e5578ef9743c73ec6d65be2d5ee9779b4d99ee056e79eee6601a70ef5213',
}
MOCK='''#!/usr/bin/env python3
import os,sys,shutil
from pathlib import Path
args=sys.argv[1:]
url=args[-1]
name=url.rsplit('/',1)[-1]
if url.rsplit('/',2)[-2] != 'v01' or name not in os.environ['FIXTURE_NAMES'].split(','):
 sys.exit(91)
for required in ('x-core-device: core-d881358430718cbea4afcb19','x-core-ts: ','x-core-nonce: ','x-core-signature: '):
 if not any(required in args[i] for i in range(len(args))): sys.exit(92)
try: out=args[args.index('-o')+1]
except (ValueError,IndexError): sys.exit(93)
with open(os.environ['MOCK_CURL_LOG'],'a') as f:f.write(name+'\\n')
shutil.copyfile(Path(os.environ['FIXTURE_ROOT'])/name,Path(out))
'''
class Stage9Delivery(unittest.TestCase):
 def setUp(self):
  self.temp=tempfile.TemporaryDirectory()
  self.addCleanup(self.temp.cleanup)
  self.base=Path(self.temp.name)
  self.home=self.base/'home';self.hands=self.home/'GPOS'/'Hands';self.hands.mkdir(parents=True)
  self.key=self.hands/'s9-core.key'
  subprocess.run(['openssl','genpkey','-algorithm','RSA','-pkeyopt','rsa_keygen_bits:2048','-out',str(self.key)],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,check=True)
  self.key.chmod(0o600)
  self.fixture=self.base/'fixture';self.fixture.mkdir()
  for name in PINS:shutil.copyfile(ROOT/name,self.fixture/name)
  self.bin=self.base/'bin';self.bin.mkdir()
  curl=self.bin/'curl';curl.write_text(MOCK);curl.chmod(0o755)
  self.log=self.base/'curl.log'
  self.env={**os.environ,'HOME':str(self.home),'PATH':str(self.bin)+os.pathsep+os.environ['PATH'],'FIXTURE_ROOT':str(self.fixture),'MOCK_CURL_LOG':str(self.log),'FIXTURE_NAMES':','.join(PINS)}
 def run_stager(self):
  return subprocess.run(['bash',str(SCRIPT)],env=self.env,capture_output=True,text=True,timeout=30)
 def test_shell_syntax(self):
  self.assertEqual(subprocess.run(['bash','-n',str(SCRIPT)]).returncode,0)
 def test_first_staging_real_RSA_source_bytes(self):
  before=hashlib.sha256(self.key.read_bytes()).hexdigest()
  p=self.run_stager()
  self.assertEqual((p.returncode,p.stdout.strip()),(0,'S9_PPF_SOURCE_STAGED_ONLY_NO_EXECUTION'),p.stderr)
  dst=self.hands/'PPF_v0_1'
  self.assertEqual({f.name for f in dst.iterdir()},set(PINS))
  for name,sha in PINS.items():self.assertEqual(hashlib.sha256((dst/name).read_bytes()).hexdigest(),sha)
  self.assertEqual(hashlib.sha256(self.key.read_bytes()).hexdigest(),before)
  self.assertEqual(self.log.read_text().splitlines(),list(PINS))
 def test_second_staging_refuses_no_overwrite(self):
  self.assertEqual(self.run_stager().returncode,0)
  before=(self.hands/'PPF_v0_1'/'ppf.py').read_bytes()
  p=self.run_stager()
  self.assertNotEqual(p.returncode,0)
  self.assertIn('ALREADY_STAGED_NO_OVERWRITE',p.stderr)
  self.assertEqual((self.hands/'PPF_v0_1'/'ppf.py').read_bytes(),before)
 def test_tamper_fails_closed(self):
  p=self.fixture/'ppf.py';p.write_bytes(p.read_bytes().replace(b'PPF',b'PBF',1))
  x=self.run_stager()
  self.assertNotEqual(x.returncode,0);self.assertIn('SOURCE_SHA',x.stderr)
  self.assertFalse((self.hands/'PPF_v0_1').exists())
 def test_wrong_size_fails_closed(self):
  p=self.fixture/'ppf.py';p.write_bytes(p.read_bytes()+b'X')
  x=self.run_stager()
  self.assertNotEqual(x.returncode,0);self.assertIn('SOURCE_SIZE',x.stderr)
  self.assertFalse((self.hands/'PPF_v0_1').exists())
 def test_existing_destination_refuses(self):
  (self.hands/'PPF_v0_1').mkdir()
  x=self.run_stager()
  self.assertNotEqual(x.returncode,0);self.assertIn('ALREADY_STAGED_NO_OVERWRITE',x.stderr)
 def test_symlinked_destination_refuses(self):
  (self.hands/'PPF_v0_1').symlink_to(self.base/'other')
  x=self.run_stager()
  self.assertNotEqual(x.returncode,0);self.assertIn('ALREADY_STAGED_NO_OVERWRITE',x.stderr)
 def test_symlinked_hands_refuses(self):
  real=self.home/'GPOS'/'RealHands';self.hands.rename(real);self.hands.symlink_to(real)
  x=self.run_stager()
  self.assertNotEqual(x.returncode,0);self.assertIn('UNSAFE_GPOS_HOME',x.stderr)
 def test_missing_private_key_refuses(self):
  self.key.unlink()
  x=self.run_stager()
  self.assertNotEqual(x.returncode,0);self.assertIn('MISSING_OR_UNSAFE_S9_KEY',x.stderr)
 def test_script_never_calls_ppf_build_or_installer(self):
  t=SCRIPT.read_text()
  for forbidden in ('assembleDebug','apksigner sign','termux-open','--action build','--action package','--poll-once'):
   self.assertNotIn(forbidden,t)
 def test_test_pins_match_origins(self):
  for name,sha in PINS.items():self.assertEqual(hashlib.sha256((ROOT/name).read_bytes()).hexdigest(),sha)
if __name__=='__main__':unittest.main(verbosity=2)
