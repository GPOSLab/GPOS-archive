from pathlib import Path
import os, tempfile, subprocess, unittest, shutil
ROOT=Path(__file__).parent
BASE=ROOT/'bootstrap_v1.sh';WORKER=ROOT/'worker_v1.sh';CLIENT=Path('/mnt/data/gpos_s8_hands_client_v1.sh');LAUNCH=ROOT/'one_paste.txt'
class EndToEnd(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup);self.p=Path(self.tmp.name)
  self.home=self.p/'home';(self.home/'GPOS/Hands').mkdir(parents=True);(self.home/'GPOS/Hands/s8.key').write_text('A'*43+'=')
  self.b=self.p/'bin';self.b.mkdir()
  self.env=dict(os.environ,HOME=str(self.home),PATH=str(self.b)+':'+os.environ['PATH'],MOCK_BOOTSTRAP=str(BASE),MOCK_WORKER=str(WORKER),MOCK_CLIENT=str(CLIENT),MOCK_NOHUP_LOG=str(self.p/'nohup.log'))
  self.write('curl', '''out=""; prev=""; u=""; for a in "$@"; do if [ "$prev" = '-o' ]; then out="$a"; fi; case "$a" in */auto-v1/bootstrap) u='BOOTSTRAP';; */auto-v1/worker) u='WORKER';; */client) u='CLIENT';; esac; prev="$a"; done; case "$u" in BOOTSTRAP) cp "$MOCK_BOOTSTRAP" "$out";; WORKER) cp "$MOCK_WORKER" "$out";; CLIENT) cp "$MOCK_CLIENT" "$out";; *) exit 33;; esac
''')
  self.write('pm', '''exit 0''')
  self.write('nohup', '''echo started >> "$MOCK_NOHUP_LOG"; exit 0''')
 def write(self,name,code):
  p=self.b/name;p.write_text('#!/usr/bin/env bash\n'+code);p.chmod(0o755)
 def run_launch(self):
  return subprocess.run(['bash',str(LAUNCH)],env=self.env,capture_output=True,text=True,timeout=10)
 def test_01_complete_path(self):
  r=self.run_launch();self.assertEqual(r.returncode,0,r.stdout+r.stderr)
  self.assertIn('JOB003_LOCAL_SETUP=PASS',r.stdout)
  self.assertEqual((self.home/'GPOS/Hands/Auto/worker_v1.sh').read_bytes(),WORKER.read_bytes())
  self.assertEqual((self.home/'GPOS/Hands/Auto/client_v1.sh').read_bytes(),CLIENT.read_bytes())
 def test_02_changed_bootstrap_rejected_before_run(self):
  bad=self.p/'bad';bad.write_bytes(BASE.read_bytes()+b'echo malicious\n')
  self.env['MOCK_BOOTSTRAP']=str(bad)
  r=self.run_launch();self.assertNotEqual(r.returncode,0)
  self.assertIn('JOB003_HOLD_HASH',r.stdout)
  self.assertFalse((self.home/'GPOS/Hands/Auto').exists())
if __name__=='__main__':unittest.main(verbosity=2)
