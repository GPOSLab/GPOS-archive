import os
import pathlib
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT=pathlib.Path(__file__).resolve().parent
SCRIPT=ROOT/'s9_stage11b_supervised_receiver_trial_v01.sh'
PIN_GATE=pathlib.Path('/mnt/data/gpos_stage11b_readback/s9_job003_boot_gate_v01.sh')
PIN_WORKER=pathlib.Path('/mnt/data/gpos_stage11b_lab/s9_job003_ppf_auto_worker_v01.sh')
SH_STUB='''#!/bin/sh
if [ "$1" = '-n' ]; then exec /bin/sh -n "$2"; fi
if [ "$1" = '-c' ]; then exec /bin/sh "$@"; fi
if [ "${FAKE_GATE_MODE:-ok}" = fail ]; then echo S9_BOOT_HOLD=SIM; exit 43; fi
if [ "${FAKE_GATE_MODE:-ok}" = no_worker ]; then echo S9_BOOT_START_REQUESTED_NOT_RUNNING_PROOF; exit 0; fi
nohup python3 "${SIM_WORKER}" "${HOME}" >/dev/null 2>&1 </dev/null &
echo S9_BOOT_START_REQUESTED_NOT_RUNNING_PROOF
'''
SLEEP_STUB='''#!/bin/sh
case "$1" in
 75) exec /bin/sleep 0.15 ;;
 120) exec /bin/sleep 2.5 ;;
 2) exec /bin/sleep 0.08 ;;
 *) exec /bin/sleep 0.02 ;;
esac
'''
SIM_WORKER='''import os,pathlib,sys,time
home=pathlib.Path(sys.argv[1]);a=home/'GPOS'/'Hands'/'Auto'; lock=a/'LOCK'; log=a/'worker.log';stop=a/'STOP'
lock.mkdir();(lock/'pid').write_text(str(os.getpid())+'\\n');log.write_text('2026-11-17T21:00:00Z SHIFT_STARTED\\n')
try:
  end=time.monotonic()+3.0
  while not stop.exists() and time.monotonic()<end:
    time.sleep(0.01)
  if stop.exists():
    with log.open('a') as f:f.write('2026-11-17T21:01:00Z SHIFT_STOPPED\\n')
finally:
  try:(lock/'pid').unlink()
  except FileNotFoundError:pass
  try:lock.rmdir()
  except OSError:pass
'''

class TrialGateTests(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup)
  self.base=pathlib.Path(self.tmp.name);self.home=self.base/'home';self.a=self.home/'GPOS'/'Hands'/'Auto';self.a.mkdir(parents=True)
  self.boot=self.home/'.termux'/'boot';self.boot.mkdir(parents=True)
  self.a.chmod(0o700);self.boot.chmod(0o700)
  self.hook=self.boot/'99-gpos-hands-job003';shutil.copyfile(PIN_GATE,self.hook);self.hook.chmod(0o700)
  self.worker=self.a/'s9_job003_ppf_auto_worker_v01.sh';shutil.copyfile(PIN_WORKER,self.worker);self.worker.chmod(0o600)
  self.bin=self.base/'bin';self.bin.mkdir()
  for name,contents in [('sh',SH_STUB),('sleep',SLEEP_STUB)]:
   f=self.bin/name;f.write_text(contents);f.chmod(0o755)
  self.sim=self.base/'sim_worker.py';self.sim.write_text(SIM_WORKER)
  self.env={**os.environ,'HOME':str(self.home),'PATH':str(self.bin)+':'+os.environ['PATH'],'SIM_WORKER':str(self.sim)}
 def trial(self,mode='ok'):
  return subprocess.run(['/bin/bash',str(SCRIPT)],env={**self.env,'FAKE_GATE_MODE':mode},capture_output=True,text=True,timeout=8)
 def assert_dormant(self):
  self.assertFalse((self.a/'OWNER_BOOT_ENABLE').exists())
 def test_syntax(self):
  self.assertEqual(subprocess.run(['/bin/bash','-n',str(SCRIPT)],capture_output=True).returncode,0)
 def test_scope_flags_and_pins(self):
  t=SCRIPT.read_text();self.assertIn('c668659f09c358413233ddea6bbb32b8ae71df3016768e2f890ceab2100e4448',t)
  self.assertIn('a3dc233387d2d77b0e00baf4097490c5a6152786c307d46b44bbb27630ec1375',t)
  for forbidden in ('curl ','termux-wake-lock','curl -fs','PPF_SELF_INSPECT','pm install','kill -9','rm -rf','OWNER_BOOT_ENABLE" >'):
   self.assertNotIn(forbidden,t)
 def test_success_mocked_gate_and_worker(self):
  p=self.trial();self.assertEqual(p.returncode,0,p.stderr);self.assertIn('S9_TRIAL_WORKER_START_OBSERVED',p.stdout)
  self.assertIn('S9_TRIAL_STOP_REQUESTED',p.stdout);self.assertIn('S9_TRIAL_STOP_VERIFIED_ENABLE_ABSENT',p.stdout)
  self.assertFalse((self.a/'LOCK').exists());self.assertTrue((self.a/'STOP').is_file());self.assert_dormant()
  self.assertIn('SHIFT_STOPPED',(self.a/'worker.log').read_text())
 def test_preexisting_enable_rejected(self):
  f=self.a/'OWNER_BOOT_ENABLE';f.write_text('any');p=self.trial();self.assertIn('PREEXISTING_CONTROL_OR_LOG',p.stderr);self.assertEqual(f.read_text(),'any')
 def test_preexisting_stop_rejected(self):
  (self.a/'STOP').touch();self.assertIn('PREEXISTING_CONTROL_OR_LOG',self.trial().stderr)
 def test_preexisting_lock_rejected(self):
  (self.a/'LOCK').mkdir();self.assertIn('PREEXISTING_CONTROL_OR_LOG',self.trial().stderr)
 def test_preexisting_worker_log_rejected(self):
  (self.a/'worker.log').write_text('historical');self.assertIn('PREEXISTING_CONTROL_OR_LOG',self.trial().stderr)
 def test_preexisting_boot_event_log_rejected(self):
  (self.a/'boot-events.log').touch();self.assertIn('PREEXISTING_BOOT_LOG',self.trial().stderr)
 def test_missing_hook_rejected(self):
  self.hook.unlink();self.assertIn('SOURCE_PATH_OR_MODE',self.trial().stderr)
 def test_symlink_hook_rejected(self):
  self.hook.unlink();self.hook.symlink_to(PIN_GATE);self.assertIn('SOURCE_PATH_OR_MODE',self.trial().stderr)
 def test_changed_worker_rejected(self):
  self.worker.write_bytes(self.worker.read_bytes()+b'\n');self.assertIn('SOURCE_PIN',self.trial().stderr)
 def test_changed_gate_rejected(self):
  self.hook.write_bytes(self.hook.read_bytes()+b'\n');self.assertIn('SOURCE_PIN',self.trial().stderr)
 def test_wrong_mode_rejected(self):
  self.hook.chmod(0o600);self.assertIn('SOURCE_PATH_OR_MODE',self.trial().stderr)
 def test_gate_failure_creates_stop_and_removes_enable(self):
  p=self.trial('fail');self.assertIn('BOOT_GATE_FAILED',p.stderr)
  self.assert_dormant();self.assertTrue((self.a/'STOP').is_file())
 def test_no_worker_proof_fails_closed(self):
  p=self.trial('no_worker');self.assertIn('NO_WORKER_START_PROOF',p.stderr)
  self.assert_dormant();self.assertTrue((self.a/'STOP').is_file())
if __name__=='__main__': unittest.main(verbosity=2)
