from pathlib import Path
import os, unittest, tempfile, subprocess, hashlib, shutil
ROOT = Path(__file__).parent
WORKER = ROOT/'worker_v1.sh'
BOOTSTRAP = ROOT/'bootstrap_v1.sh'
CLIENT=Path('/mnt/data/gpos_s8_hands_client_v1.sh')
PIN = '30193d979fb5de5ca3e337bbb1f2fc0f5a61a16a55a56979c6d4566143d26bc7'

def stub(bin_dir, name, src):
 p=bin_dir/name;p.write_text('#!/usr/bin/env bash\n'+src);p.chmod(0o755)

class TestJob003(unittest.TestCase):
 def setUp(self):
  self.t=tempfile.TemporaryDirectory()
  self.addCleanup(self.t.cleanup)
  self.d=Path(self.t.name);self.home=self.d/'home';self.home.mkdir()
  (self.home/'GPOS/Hands').mkdir(parents=True)
  (self.home/'GPOS/Hands/s8.key').write_text('A'*43+'=')
  self.bin=self.d/'bin';self.bin.mkdir()
  stub(self.bin,'curl','''
for item in "$@"; do case "$prev" in -o) target="$item";; esac; case "$item" in */client) url=client;; */auto-v1/worker) url=worker;; esac; prev="$item"; done
case "$url" in client) cp "$MOCK_CLIENT" "$target" ;; worker) cp "$MOCK_WORKER" "$target" ;; *) exit 38;; esac; exit 0
exit 38
''')
  stub(self.bin,'pm','''[ "${MOCK_BOOT_INSTALLED:-0}" = 1 ] && echo 'package:com.termux.boot'; exit 0''')
  stub(self.bin,'nohup','''printf 'NOHUP_STARTED\\n' >> "$MOCK_NOHUP_LOG"; exit 0''')
  self.env=dict(os.environ, HOME=str(self.home),PATH=str(self.bin)+':'+os.environ['PATH'],MOCK_CLIENT=str(CLIENT),MOCK_WORKER=str(WORKER),MOCK_NOHUP_LOG=str(self.d/'nohup.log'),MOCK_BOOT_INSTALLED='0')
 def run_boot(self):
  return subprocess.run(['bash',str(BOOTSTRAP)],env=self.env,capture_output=True,text=True,timeout=10)
 def test_01_syntax_and_source_pins(self):
  for p in (WORKER,BOOTSTRAP):
   self.assertEqual(subprocess.run(['bash','-n',str(p)]).returncode,0)
  self.assertEqual(hashlib.sha256(CLIENT.read_bytes()).hexdigest(),PIN)
  self.assertIn(hashlib.sha256(WORKER.read_bytes()).hexdigest(),BOOTSTRAP.read_text())
 def test_02_install_without_boot(self):
  r=self.run_boot();self.assertEqual(r.returncode,0,r.stdout+r.stderr)
  self.assertIn('JOB003_LOCAL_SETUP=PASS',r.stdout)
  self.assertIn('JOB003_BOOT_HOOK=UNAVAILABLE',r.stdout)
  b=self.home/'GPOS/Hands/Auto'
  self.assertEqual((b/'client_v1.sh').read_bytes(), CLIENT.read_bytes())
  self.assertEqual((b/'worker_v1.sh').read_bytes(), WORKER.read_bytes())
  self.assertFalse((self.home/'.termux').exists())
 def test_03_install_with_preexisting_boot_and_preserve_original(self):
  self.env['MOCK_BOOT_INSTALLED']='1';(self.home/'.termux/boot').mkdir(parents=True)
  other=self.home/'.termux/boot/01-legacy';other.write_text('DO_NOT_CHANGE')
  r=self.run_boot();self.assertEqual(r.returncode,0,r.stdout+r.stderr)
  self.assertIn('STAGED_NOT_PROVEN',r.stdout)
  self.assertEqual(other.read_text(),'DO_NOT_CHANGE')
  hook=self.home/'.termux/boot/99-gpos-hands-job003'
  self.assertTrue(hook.exists());self.assertIn('Auto/worker_v1.sh',hook.read_text())
  self.assertEqual(subprocess.run(['bash','-n',str(hook)]).returncode,0)
  self.assertIn(' &\nexit 0\n', hook.read_text())
  self.assertNotIn('\\nexit', hook.read_text())
 def test_04_existing_client_collision_refuses_preserves(self):
  b=self.home/'GPOS/Hands/Auto';b.mkdir()
  old=b/'client_v1.sh';old.write_text('PROTECTED')
  r=self.run_boot();self.assertNotEqual(r.returncode,0)
  self.assertIn('EXISTING_COLLISION_client_v1.sh',r.stdout)
  self.assertEqual(old.read_text(),'PROTECTED')
 def test_05_symlink_root_refused(self):
  out=self.d/'outside';out.mkdir()
  (self.home/'GPOS/Hands/Auto').symlink_to(out,target_is_directory=True)
  r=self.run_boot();self.assertNotEqual(r.returncode,0)
  self.assertIn('BAD_AUTO_FOLDER',r.stdout)
  self.assertEqual(list(out.iterdir()),[])
 def test_06_stop_file_refuses_install(self):
  b=self.home/'GPOS/Hands/Auto';b.mkdir();(b/'STOP').touch()
  r=self.run_boot();self.assertNotEqual(r.returncode,0)
  self.assertIn('OWNER_STOP_FILE_PRESENT',r.stdout)
 def test_07_modified_remote_worker_rejected(self):
  altered=self.d/'bad';altered.write_bytes(WORKER.read_bytes()+b'\necho unknown\n')
  self.env['MOCK_WORKER']=str(altered)
  r=self.run_boot();self.assertNotEqual(r.returncode,0)
  self.assertIn('BAD_SHA_worker_v1.sh',r.stdout)
  self.assertFalse((self.home/'GPOS/Hands/Auto/worker_v1.sh').exists())
 def test_08_idempotent_reinstall(self):
  self.assertEqual(self.run_boot().returncode,0)
  r=self.run_boot();self.assertEqual(r.returncode,0,r.stdout+r.stderr)
  self.assertIn('JOB003_PIN_OK=worker_v1.sh',r.stdout)
 def test_09_preexisting_boot_hook_collision(self):
  self.env['MOCK_BOOT_INSTALLED']='1';(self.home/'.termux/boot').mkdir(parents=True)
  h=self.home/'.termux/boot/99-gpos-hands-job003';h.write_text('DO_NOT_OVERWRITE')
  r=self.run_boot();self.assertNotEqual(r.returncode,0)
  self.assertIn('EXISTING_BOOT_HOOK_COLLISION',r.stdout)
  self.assertEqual(h.read_text(),'DO_NOT_OVERWRITE')
 def test_10_missing_key_refused(self):
  (self.home/'GPOS/Hands/s8.key').unlink()
  r=self.run_boot();self.assertNotEqual(r.returncode,0)
  self.assertIn('S8_KEY_MISSING',r.stdout)
 def test_11_unmodified_original_client_only_actions(self):
  src=CLIENT.read_text()
  self.assertIn('PING)',src);self.assertIn('TOOLS)',src)
  self.assertIn("*) echo 'HOLD: unapproved action'",src)
 def test_12_fake_worker_one_ping_receipt(self):
  b=self.home/'GPOS/Hands/Auto';b.mkdir()
  shutil.copy(CLIENT,b/'client_v1.sh')
  shutil.copy(WORKER,b/'worker_v1.sh')
  stub(self.bin,'curl','''
for a in "$@"; do case "$a" in */poll) if [ ! -f "$MOCK_POLL_FLAG" ]; then touch "$MOCK_POLL_FLAG"; echo '11111111-1111-1111-1111-111111111111|PING'; else echo ''; fi; exit 0;; */receipt) cat > "$MOCK_RECEIPT"; echo 'RECEIPT_OK'; exit 0;; esac; done
exit 1
''')
  stub(self.bin,'getprop','echo 28')
  stub(self.bin,'sleep','touch "$HOME/GPOS/Hands/Auto/STOP"; exit 0')
  self.env['MOCK_POLL_FLAG']=str(self.d/'polled')
  self.env['MOCK_RECEIPT']=str(self.d/'receipt.json')
  r=subprocess.run(['bash',str(WORKER)],env=self.env,capture_output=True,text=True,timeout=10)
  self.assertEqual(r.returncode,0,r.stdout+r.stderr)
  self.assertIn('JOB_RECEIPT_SENT',(b/'worker.log').read_text())
  self.assertIn('STOPPED',(b/'worker.log').read_text())
  self.assertIn('S8_HANDS_PING_OK',(self.d/'receipt.json').read_text())
  self.assertNotIn('A'*43,(b/'worker.log').read_text())
  self.assertFalse((b/'LOCK').exists())
 def test_13_client_tamper_stops_before_poll(self):
  b=self.home/'GPOS/Hands/Auto';b.mkdir()
  (b/'client_v1.sh').write_bytes(CLIENT.read_bytes()+b'changed')
  r=subprocess.run(['bash',str(WORKER)],env=self.env,capture_output=True,text=True,timeout=10)
  self.assertEqual(r.returncode,33)
  self.assertIn('HOLD_CLIENT_PIN',(b/'worker.log').read_text())
  self.assertFalse((b/'LOCK').exists())

if __name__=='__main__':unittest.main(verbosity=2)
