"""Disposable, time-compressed Linux fixture for original immutable Stage 11B screen-off trial.
Never claims Android field proof. Does not contact Supabase or S9.
"""
from pathlib import Path
import hashlib, os, subprocess, tempfile, shutil, unittest, stat, time, signal

ROOT=Path(__file__).parent
ORIGINAL=(ROOT/'s9_stage11b_screenoff_trial_v01.sh').read_text()
SOURCE=ROOT/'source'
GATE='a3dc233387d2d77b0e00baf4097490c5a6152786c307d46b44bbb27630ec1375'
WORKER='c668659f09c358413233ddea6bbb32b8ae71df3016768e2f890ceab2100e4448'
MOCK_SH=r'''#!/bin/sh
if [ "$1" = '-n' ]; then exec /usr/bin/sh "$@"; fi
if [ "$1" = "$HOME/.termux/boot/99-gpos-hands-job003" ]; then
  if [ "${SIMULATE_HOOK_FAIL:-0}" = 1 ]; then exit 43; fi
  nohup /usr/bin/sh -c '
    A="$1"; mkdir "$A/LOCK" || exit 1
    printf "%s\n" "$$" > "$A/LOCK/pid"
    printf "%s SHIFT_STARTED\n" "$(date -u +%Y-%m-%dT%H:%M:%SZ)" >> "$A/worker.log"
    while [ ! -e "$A/STOP" ]; do sleep .02; done
    printf "%s SHIFT_STOPPED\n" "$(date -u +%Y-%m-%dT%H:%M:%SZ)" >> "$A/worker.log"
    rm -f "$A/LOCK/pid"; rmdir "$A/LOCK"
  ' _ "$HOME/GPOS/Hands/Auto" </dev/null >/dev/null 2>&1 &
  printf 'S9_BOOT_START_REQUESTED_NOT_RUNNING_PROOF\n'
  exit 0
fi
exec /usr/bin/sh "$@"
'''
class ScreenoffTrial(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.expected_sha=hashlib.sha256((ROOT/'s9_stage11b_screenoff_trial_v01.sh').read_bytes()).hexdigest()
        cls.test_script=ORIGINAL.replace('sleep 210', 'sleep 3').replace('sleep 145', 'sleep .5').replace('sleep 2', 'sleep .04').replace('for ((i=0;i<350;i++))', 'for ((i=0;i<100;i++))')
    def setUp(self):
        self.t=tempfile.TemporaryDirectory(prefix='gpos-stage11b-screenoff-')
        self.home=Path(self.t.name)/'home'
        self.auto=self.home/'GPOS'/'Hands'/'Auto'
        self.boot=self.home/'.termux'/'boot'
        for x in (self.auto,self.boot): x.mkdir(parents=True,mode=0o700)
        self.gate=self.boot/'99-gpos-hands-job003'
        self.worker=self.auto/'s9_job003_ppf_auto_worker_v01.sh'
        shutil.copyfile(SOURCE/'s9_job003_boot_gate_v01.sh',self.gate)
        shutil.copyfile(SOURCE/'s9_job003_ppf_auto_worker_v01.sh',self.worker)
        os.chmod(self.gate,0o700);os.chmod(self.worker,0o600)
        self.stop=self.auto/'STOP';self.stop.write_bytes(b'');os.chmod(self.stop,0o600)
        self.log=self.auto/'worker.log';self.log.write_text('2026-11-17T22:00:00Z SHIFT_STARTED\n2026-11-17T22:10:00Z SHIFT_STOPPED\n');os.chmod(self.log,0o600)
        self.bootlog=self.auto/'boot-events.log';self.bootlog.write_text('2026-11-17T22:00:00Z START_REQUESTED_NOT_RUNNING_PROOF\n');os.chmod(self.bootlog,0o600)
        (self.home/'bin').mkdir()
        sh=self.home/'bin'/'sh';sh.write_text(MOCK_SH);os.chmod(sh,0o700)
        self.p=self.home/'trial.sh';self.p.write_text(self.test_script);os.chmod(self.p,0o700)
        self.env=dict(os.environ,HOME=str(self.home),PATH=str(self.home/'bin')+':'+os.environ['PATH'])
        self.env.pop('SIMULATE_HOOK_FAIL',None)
    def tearDown(self):
        self.t.cleanup()
    def run_trial(self):
        return subprocess.run(['/bin/bash',str(self.p)],env=self.env,capture_output=True,text=True,timeout=12)
    def assert_hold(self,tag):
        r=self.run_trial()
        self.assertNotEqual(0,r.returncode,r.stdout)
        self.assertIn('S9_SCREENOFF_HOLD='+tag,r.stderr)
        self.assertTrue(self.stop.is_file() or tag in ('HOOK_FAILED','WORKER_NOT_OBSERVED','STOP_NOT_SAFE'))
        return r
    def test_00_original_pins_and_bash_syntax(self):
        self.assertEqual(hashlib.sha256(self.gate.read_bytes()).hexdigest(),GATE)
        self.assertEqual(hashlib.sha256(self.worker.read_bytes()).hexdigest(),WORKER)
        self.assertEqual(0,subprocess.run(['/bin/bash','-n',str(ROOT/'s9_stage11b_screenoff_trial_v01.sh')]).returncode)
    def test_01_success_proves_new_shift_and_stop(self):
        r=self.run_trial()
        self.assertEqual(r.returncode,0,r.stdout+'\n'+r.stderr)
        for m in ['S9_SCREENOFF_WORKER_RUNNING_ENABLE_REMOVED','S9_SCREENOFF_WINDOW_START_UTC=','S9_SCREENOFF_LOCK_SCREEN_NOW','S9_SCREENOFF_WINDOW_END_UTC=','S9_SCREENOFF_WORKER_ALIVE_AFTER_WINDOW','S9_SCREENOFF_STOP_RESTORED','S9_SCREENOFF_NEW_SHIFT_STOP_VERIFIED_STOP_PRESENT']:
            self.assertIn(m,r.stdout)
        self.assertEqual(self.log.read_text().count('SHIFT_STARTED'),2)
        self.assertEqual(self.log.read_text().count('SHIFT_STOPPED'),2)
        self.assertFalse((self.auto/'LOCK').exists())
        self.assertFalse((self.auto/'OWNER_BOOT_ENABLE').exists())
        self.assertTrue(self.stop.exists())
    def test_02_missing_stop_rejected(self):
        self.stop.unlink(); self.assert_hold('STOP_NOT_SAFE')
    def test_03_symlink_stop_rejected(self):
        self.stop.unlink();self.stop.symlink_to(self.log);self.assert_hold('STOP_NOT_SAFE')
    def test_04_bad_stop_permissions_rejected(self):
        os.chmod(self.stop,0o644);self.assert_hold('STOP_NOT_SAFE')
    def test_05_existing_enable_rejected(self):
        (self.auto/'OWNER_BOOT_ENABLE').write_text('old');self.assert_hold('ACTIVE_OR_UNSAFE_CONTROL')
    def test_06_existing_lock_rejected(self):
        (self.auto/'LOCK').mkdir();self.assert_hold('ACTIVE_OR_UNSAFE_CONTROL')
    def test_07_bad_gate_pin_rejected(self):
        self.gate.write_bytes(self.gate.read_bytes()+b'x');self.assert_hold('SOURCE_PIN')
    def test_08_bad_worker_pin_rejected(self):
        self.worker.write_bytes(self.worker.read_bytes()+b'1');self.assert_hold('SOURCE_PIN')
    def test_09_other_boot_hook_rejected(self):
        (self.boot/'secret.sh').write_text('hi');self.assert_hold('OTHER_BOOT_HOOKS')
    def test_10_previous_log_unbalanced_rejected(self):
        self.log.write_text('2026-11-17T22:00:00Z SHIFT_STARTED\n');self.assert_hold('PREVIOUS_SHIFT_UNBALANCED')
    def test_11_previous_log_wrong_terminal_rejected(self):
        with self.log.open('a') as f:f.write('2026-11-17T22:11:00Z HOLD_PREVIOUS\n')
        self.assert_hold('PREVIOUS_SHIFT_NOT_STOPPED')
    def test_12_preexisting_bootlog_symlink_rejected(self):
        self.bootlog.unlink();self.bootlog.symlink_to(self.log);self.assert_hold('OLD_BOOTLOG_UNSAFE')
    def test_13_hook_failure_restores_stop_and_enable(self):
        self.env['SIMULATE_HOOK_FAIL']='1'
        r=self.run_trial()
        self.assertNotEqual(r.returncode,0)
        self.assertIn('S9_SCREENOFF_HOLD=HOOK_FAILED',r.stderr)
        self.assertTrue(self.stop.is_file())
        self.assertFalse((self.auto/'OWNER_BOOT_ENABLE').exists())
    def test_14_watchdog_restores_stop_if_controller_is_killed(self):
        # Keep foreground inside the simulated locked-screen window while watchdog arms.
        self.p.write_text(self.test_script.replace('sleep .5','sleep 8').replace('sleep 3','sleep 1.5'))
        proc=subprocess.Popen(['/bin/bash',str(self.p)],env=self.env,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True,start_new_session=True)
        try:
            deadline=time.monotonic()+4
            while time.monotonic()<deadline and not (self.auto/'LOCK'/'pid').exists():
                time.sleep(.025)
            self.assertTrue((self.auto/'LOCK'/'pid').exists(),'simulated worker not started')
            self.assertFalse(self.stop.exists(),'controller already restored STOP before injected fault')
            proc.kill()  # SIGKILL: shell EXIT trap cannot run
            proc.wait(timeout=2)
            deadline=time.monotonic()+4
            while time.monotonic()<deadline and not self.stop.exists():
                time.sleep(.05)
            self.assertTrue(self.stop.is_file(),'short-lived watchdog did not restore STOP')
            self.assertFalse((self.auto/'OWNER_BOOT_ENABLE').exists())
            deadline=time.monotonic()+2
            while time.monotonic()<deadline and (self.auto/'LOCK').exists():time.sleep(.02)
            self.assertFalse((self.auto/'LOCK').exists(),'simulated worker did not see STOP')
        finally:
            if proc.poll() is None:proc.kill()
            proc.stdout.close();proc.stderr.close()
    def test_15_no_cloud_or_job_side_effect_command(self):
        for forbidden in ('/register','/receipt','/poll','curl ','wget ','termux-wake-lock','termux-wake-unlock','rm -rf','supabase','PPF_SELF_INSPECT'):
            self.assertNotIn(forbidden,ORIGINAL)
        self.assertIn('S9_SCREENOFF_WINDOW_START_UTC',ORIGINAL)
        self.assertIn('S9_SCREENOFF_WINDOW_END_UTC',ORIGINAL)
    def test_16_no_source_mutation_and_pin_bytes(self):
        self.assertEqual(1942,len(self.gate.read_bytes()))
        self.assertEqual(3873,len(self.worker.read_bytes()))
        self.assertIn('WORKER_PIN',ORIGINAL)
        self.assertIn('GATE_PIN',ORIGINAL)

if __name__=='__main__': unittest.main(verbosity=2)
