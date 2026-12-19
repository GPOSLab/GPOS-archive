#!/usr/bin/env python3
"""Only an isolated fake transport. Never connect to Supabase; no actual S9."""
from pathlib import Path
import hashlib, os, shutil, subprocess, tempfile, unittest
ROOT=Path(__file__).resolve().parent
BASE=ROOT.parent
SCRIPT=ROOT/'s9_stage12_signed_stage_v02.sh'
HANDLER=ROOT/'gpos_s9_ppf_selfinspect_v02.py'
WORKER=ROOT/'s9_job003_ppf_auto_worker_v02.sh'
OLD=BASE/'originals'
BOOT=Path('/mnt/data/gpos_stage11b_screenoff/source/s9_job003_boot_gate_v01.sh')
class Stager(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.addCleanup(self.temp.cleanup)
        self.home=Path(self.temp.name)/'home'
        hands=self.home/'GPOS'/'Hands';self.auto=hands/'Auto';self.ppf=hands/'PPF_v0_1';self.boot=self.home/'.termux'/'boot'
        self.auto.mkdir(parents=True,mode=0o700);self.ppf.mkdir();self.boot.mkdir(parents=True,mode=0o700)
        for src,dst,mode in [(OLD/'gpos_s9_ppf_selfinspect_v01.py',self.ppf/'gpos_s9_ppf_selfinspect_v01.py',0o600),(OLD/'s9_job003_ppf_auto_worker_v01.sh',self.auto/'s9_job003_ppf_auto_worker_v01.sh',0o600),(BOOT,self.boot/'99-gpos-hands-job003',0o700)]:shutil.copyfile(src,dst);dst.chmod(mode)
        (self.auto/'STOP').touch(mode=0o600)
        (hands/'s9-core.key').write_text('TEST PRIVATE KEY ONLY');(hands/'s9-core.key').chmod(0o600)
        (hands/'s9-core.pub.der').write_bytes(b'TEST PUBKEY ONLY')
        self.fakepub=hashlib.sha256(b'TEST PUBKEY ONLY').hexdigest()
        self.fakebin=Path(self.temp.name)/'bin';self.fakebin.mkdir()
        (self.fakebin/'openssl').write_text('#!/bin/sh\necho FAKE_ONLY\n');(self.fakebin/'openssl').chmod(0o755)
        (self.fakebin/'curl').write_text('''#!/bin/bash
set -e
out='';last=''
while [ $# -gt 0 ]; do
  case "$1" in -o) out="$2"; shift 2;; *) last="$1"; shift;; esac
done
case "$last" in
  */gpos_s9_ppf_selfinspect_v02.py) f="${SIM_HANDLER:?}" ;;
  */s9_job003_ppf_auto_worker_v02.sh) f="${SIM_WORKER:?}" ;;
  *) exit 99 ;;
esac
cp "$f" "$out"
if [ "${SIM_CORRUPT:-0}" = 1 ]; then printf X >> "$out"; fi
''');(self.fakebin/'curl').chmod(0o755)
        self.script=SCRIPT.read_text().replace("PUBPIN='d881358430718cbea4afcb19d4c182854f5062d96d07677a85116999df01aa8e'",f"PUBPIN='{self.fakepub}'")
        self.env=os.environ|{'HOME':str(self.home),'PATH':str(self.fakebin)+':'+os.environ['PATH'],'SIM_HANDLER':str(HANDLER),'SIM_WORKER':str(WORKER)}
    def runit(self,corrupt=False):
        env=self.env.copy();env['SIM_CORRUPT']='1' if corrupt else '0'
        return subprocess.run(['bash','-c',self.script],env=env,capture_output=True,text=True,timeout=20)
    def hold(self,token):
        x=self.runit();self.assertNotEqual(x.returncode,0);self.assertIn('S9_STAGE12_HOLD='+token,x.stderr)
        self.assertFalse((self.auto/'s9_job003_ppf_auto_worker_v02.sh').exists());self.assertFalse((self.ppf/'gpos_s9_ppf_selfinspect_v02.py').exists())
    def test_01_bash_parse(self):self.assertEqual(subprocess.run(['bash','-n',str(SCRIPT)]).returncode,0)
    def test_02_success(self):
        x=self.runit();self.assertEqual(x.returncode,0,x.stderr)
        self.assertIn('S9_STAGE12_SOURCES_STAGED_ONLY_NO_EXECUTION',x.stdout)
        self.assertEqual((self.ppf/HANDLER.name).read_bytes(),HANDLER.read_bytes())
        self.assertEqual((self.auto/WORKER.name).read_bytes(),WORKER.read_bytes())
        self.assertTrue((self.auto/'STOP').exists())
    def test_03_repeated_pinned_stage(self):
        a=self.runit();self.assertEqual(a.returncode,0,a.stderr);b=self.runit();self.assertEqual(b.returncode,0,b.stderr)
    def test_04_wrong_data_holds(self):
        x=self.runit(corrupt=True);self.assertEqual(x.returncode,45);self.assertIn('DOWNLOAD_SIZE',x.stderr)
        self.assertFalse((self.auto/WORKER.name).exists());self.assertFalse((self.ppf/HANDLER.name).exists())
    def test_05_stop_missing_holds(self):(self.auto/'STOP').unlink();self.hold('STOP_REQUIRED')
    def test_06_stop_not_empty_holds(self):(self.auto/'STOP').write_text('oops');self.hold('STOP_REQUIRED')
    def test_07_enable_present_holds(self):(self.auto/'OWNER_BOOT_ENABLE').touch();self.hold('OWNER_ENABLE_PRESENT')
    def test_08_lock_present_holds(self):(self.auto/'LOCK').mkdir();self.hold('WORKER_ACTIVE_OR_LOCKED')
    def test_09_old_source_changed_holds(self):(self.ppf/'gpos_s9_ppf_selfinspect_v01.py').write_text('changed');self.hold('OLD_SOURCE_OR_BOOT_CHANGED')
    def test_10_boot_hook_changed_holds(self):(self.boot/'99-gpos-hands-job003').write_text('wrong');self.hold('OLD_SOURCE_OR_BOOT_CHANGED')
    def test_11_extra_boot_hook_holds(self):(self.boot/'98-rogue').touch();self.hold('BOOT_UNEXPECTED_ENTRIES')
    def test_12_new_worker_collision_holds(self):(self.auto/WORKER.name).write_text('wrong');x=self.runit();self.assertIn('TARGET_COLLISION',x.stderr);self.assertFalse((self.ppf/HANDLER.name).exists())
    def test_13_identity_bad_holds(self):(self.home/'GPOS'/'Hands'/'s9-core.pub.der').write_text('bad');self.hold('DEVICE_IDENTITY')
    def test_14_key_permissions_holds(self):(self.home/'GPOS'/'Hands'/'s9-core.key').chmod(0o644);self.hold('KEY')
    def test_15_no_stop_removal_in_script(self):self.assertNotIn('rm -f -- "$A/STOP"',SCRIPT.read_text());self.assertNotIn('OWNER_APPROVED_S9_STAGE11B_BOOT_V1',SCRIPT.read_text())
    def test_16_old_sources_unchanged_success(self):
        originals=[(self.ppf/'gpos_s9_ppf_selfinspect_v01.py').read_bytes(),(self.auto/'s9_job003_ppf_auto_worker_v01.sh').read_bytes(),(self.boot/'99-gpos-hands-job003').read_bytes()]
        x=self.runit();self.assertEqual(x.returncode,0,x.stderr)
        self.assertEqual(originals,[(self.ppf/'gpos_s9_ppf_selfinspect_v01.py').read_bytes(),(self.auto/'s9_job003_ppf_auto_worker_v01.sh').read_bytes(),(self.boot/'99-gpos-hands-job003').read_bytes()])
if __name__=='__main__':unittest.main(verbosity=2)
