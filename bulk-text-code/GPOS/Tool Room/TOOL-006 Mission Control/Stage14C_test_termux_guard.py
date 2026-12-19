import tempfile,os,shutil,subprocess,unittest,hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
GUARD=ROOT/'s9_stage14c_wake_launch_guard_SOURCE_ONLY.sh'
KNOWN=Path('/mnt/data/boot_sources/GPOS_Job003_Stage13B_S9_Supervised_SignedLifecycle_v01.sh')
class GuardTest(unittest.TestCase):
    def test_original_source_provenance(self):
        self.assertEqual(hashlib.sha256(KNOWN.read_bytes()).hexdigest(),'9921d659e87d4b869e87e3a04560c0e0cd940a2f72880cf4789c28e3a1a91d51')
        self.assertEqual(KNOWN.stat().st_size,4942)
    def test_guard_has_no_ticket_arguments(self):
        s=GUARD.read_text();self.assertIn('[ "$#" = 0 ]',s)
        self.assertIn('exec "$PFX/bash" "$STARTER"',s)
        self.assertNotIn('curl',s)
        self.assertNotIn('OWNER_WAKE_ENABLED',s)
    def check_hold(self,mode,arguments=None):
        with tempfile.TemporaryDirectory() as t:
            h=Path(t);a=h/'GPOS/Hands/Auto';a.mkdir(parents=True);a.chmod(0o700)
            sh=a/'s9_stage13c_supervised_start_v01.sh';sh.write_bytes(KNOWN.read_bytes());sh.chmod(0o600)
            stop=a/'STOP'
            if mode!='missing_stop':stop.touch();stop.chmod(0o600)
            if mode=='wrong_stop_mode':stop.chmod(0o644)
            if mode=='tampered_source':sh.write_text('tampered')
            if mode=='lock':(a/'LOCK').mkdir()
            if mode=='old_enable':(a/'OWNER_BOOT_ENABLE').touch()
            if mode=='one_shot':(a/'OWNER_STAGE13E_ONE_BOOT').touch()
            p=subprocess.run(['bash',str(GUARD)]+(arguments or []),env={**os.environ,'HOME':t},capture_output=True,text=True)
            self.assertEqual(p.returncode,45,p.stderr)
            self.assertIn('S9_STAGE14C_LAUNCH_HOLD=',p.stderr)
    def test_missing_stop(self):self.check_hold('missing_stop')
    def test_wrong_stop_mode(self):self.check_hold('wrong_stop_mode')
    def test_extra_args(self):self.check_hold('okay',['--arbitrary'])
    def test_tampered_source(self):self.check_hold('tampered_source')
    def test_lock(self):self.check_hold('lock')
    def test_old_enable(self):self.check_hold('old_enable')
    def test_one_shot(self):self.check_hold('one_shot')
if __name__=='__main__':unittest.main()
