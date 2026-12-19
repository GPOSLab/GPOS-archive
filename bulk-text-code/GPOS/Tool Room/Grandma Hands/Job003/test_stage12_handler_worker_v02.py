#!/usr/bin/env python3
"""Disposable Stage12 extension tests. No remote calls, live DB writes or S9 execution."""
from pathlib import Path
from tempfile import TemporaryDirectory
import datetime as dt
import hashlib, importlib.util, json, shutil, unittest, uuid, sys
from unittest.mock import patch
ROOT=Path(__file__).resolve().parent
ORIG=ROOT.parent/'originals'
PPF=Path('/mnt/data/gpos_job003_stage12a/originals/ppf.py')
SRC=ROOT/'gpos_s9_ppf_selfinspect_v02.py'
WORK=ROOT/'s9_job003_ppf_auto_worker_v02.sh'
mod=importlib.util.spec_from_file_location('handler2',SRC)
m=importlib.util.module_from_spec(mod);mod.loader.exec_module(m)
class Client:
    @staticmethod
    def offline_actions(action):
        if action!='PING':raise ValueError('unsupported')
        return {'status':'S9_HANDS_PING_OK','device_id':m.DEVICE}
def job(action=m.DISK_ACTION,payload=None):
    return {'id':str(uuid.uuid4()),'action':action,'payload':{} if payload is None else payload,'created_at':dt.datetime.now(dt.timezone.utc).isoformat()}
class Stage12(unittest.TestCase):
    def setUp(self):
        self.t=TemporaryDirectory();self.addCleanup(self.t.cleanup)
        self.root=Path(self.t.name);shutil.copy2(PPF,self.root/'ppf.py')
        self.calls=[];self.receipts=[]
    def simulate(self,j,ack=True):
        def p(path,body,key):
            self.calls.append(path)
            if path=='/poll':return 200,j
            self.receipts.append(body)
            return 200,{'status':'RECORDED' if ack else 'NOT_RECORDED'}
        return m.poll_once(self.root,self.root/'ppf.py',Client(),self.root/'fake',p)
    def test_01_sources_exact(self):
        self.assertEqual(hashlib.sha256(PPF.read_bytes()).hexdigest(),m.PPF_SHA)
        self.assertEqual(hashlib.sha256((ORIG/'gpos_s9_ppf_selfinspect_v01.py').read_bytes()).hexdigest(),'2b09a59ed431cd4a730f95bb7249b3a14c9026abdba093d1ae969db22668685c')
    def test_02_v02_does_not_modify_old_worker(self):
        self.assertEqual(hashlib.sha256((ORIG/'s9_job003_ppf_auto_worker_v01.sh').read_bytes()).hexdigest(),'c668659f09c358413233ddea6bbb32b8ae71df3016768e2f890ceab2100e4448')
    def test_03_worker_minimal_delta(self):
        old=(ORIG/'s9_job003_ppf_auto_worker_v01.sh').read_text()
        self.assertEqual(WORK.read_text().replace('gpos_s9_ppf_selfinspect_v02.py','gpos_s9_ppf_selfinspect_v01.py').replace(hashlib.sha256(SRC.read_bytes()).hexdigest(),'2b09a59ed431cd4a730f95bb7249b3a14c9026abdba093d1ae969db22668685c'),old)
    def test_04_old_pin_and_status(self):self.assertEqual(m.ACTION,'PPF_SELF_INSPECT')
    def test_05_new_action_exact(self):self.assertEqual(m.DISK_ACTION,'PPF_DISK_STATUS')
    def test_06_recipe_exact_pin(self):self.assertEqual(hashlib.sha256(m.DISK_RECIPE_BYTES).hexdigest(),m.DISK_RECIPE_SHA)
    def test_07_manifest_creation_private(self):
        p=m.prepare_disk_manifest(self.root);self.assertEqual(p.read_bytes(),m.DISK_RECIPE_BYTES);self.assertEqual(p.stat().st_mode&0o077,0)
    def test_08_manifest_idempotence(self):
        p=m.prepare_disk_manifest(self.root);self.assertEqual(m.prepare_disk_manifest(self.root),p)
    def test_09_manifest_tamper_hold(self):
        (self.root/m.DISK_MANIFEST_NAME).write_text('{}')
        with self.assertRaisesRegex(m.Hold,'MANIFEST_CONFLICT'):m.prepare_disk_manifest(self.root)
    def test_10_symlink_manifest_hold(self):
        (self.root/'other').write_text('x');(self.root/m.DISK_MANIFEST_NAME).symlink_to('other')
        with self.assertRaisesRegex(m.Hold,'MANIFEST_CONFLICT'):m.prepare_disk_manifest(self.root)
    def test_11_real_ppf_disk_command(self):
        r=m.run_disk_status(self.root,self.root/'ppf.py',str(uuid.uuid4()))
        self.assertEqual(r['status'],'S9_PPF_DISK_STATUS_OK');self.assertIsInstance(r['available_kib'],int)
        self.assertFalse(r['signed'] or r['installed'] or r['apk_built'])
    def test_12_receipt_replay_refused(self):
        jid=str(uuid.uuid4());m.run_disk_status(self.root,self.root/'ppf.py',jid)
        with self.assertRaisesRegex(m.Hold,'RECEIPT_REPLAY'):m.run_disk_status(self.root,self.root/'ppf.py',jid)
    def test_13_source_tamper_hold(self):
        (self.root/'ppf.py').write_text('tampered')
        with self.assertRaisesRegex(m.Hold,'ORIGINAL_PPF_PRE_PIN'):m.run_disk_status(self.root,self.root/'ppf.py',str(uuid.uuid4()))
    def test_14_real_ppf_selfinspect_retained(self):
        o=m.run_inspect(self.root,self.root/'ppf.py',str(uuid.uuid4()));self.assertEqual(o['status'],'S9_PPF_SELF_INSPECT_OK')
    def test_15_remote_disk_job_mocked_transport(self):
        j=job();self.assertEqual(self.simulate(j),'S9_PPF_RECEIPT_SENT');self.assertEqual(self.calls,['/poll','/receipt']);self.assertEqual(self.receipts[0]['result']['status'],'S9_PPF_DISK_STATUS_OK')
    def test_16_remote_old_action_mocked_transport(self):
        self.assertEqual(self.simulate(job('PPF_SELF_INSPECT')),'S9_PPF_RECEIPT_SENT');self.assertEqual(self.receipts[0]['result']['status'],'S9_PPF_SELF_INSPECT_OK')
    def test_17_remote_ping_unchanged(self):
        self.assertEqual(self.simulate(job('PING')),'S9_PPF_RECEIPT_SENT');self.assertEqual(self.receipts[0]['result']['status'],'S9_HANDS_PING_OK')
    def test_18_remote_shell_rejected(self):
        self.assertEqual(self.simulate(job('SHELL')),'S9_PPF_REJECTED_RECEIPT_SENT');self.assertFalse(self.receipts[0]['ok'])
    def test_19_payload_rejected(self):
        self.assertEqual(self.simulate(job(payload={'command':'df'})),'S9_PPF_REJECTED_RECEIPT_SENT');self.assertIn('PAYLOAD',self.receipts[0]['error'])
    def test_20_receipt_ack_required(self):
        with self.assertRaisesRegex(m.Hold,'CLOUD_RECEIPT'):self.simulate(job(),ack=False)
    def test_21_malformed_df_rejected(self):
        real=m.subprocess.run
        def corrupt(cmd,*a,**kw):
            p=real(cmd,*a,**kw)
            target=self.root/'receipts'/Path(cmd[-1]).name
            data=json.loads(target.read_text());data['stdout_tail']='malicious output'
            target.write_text(json.dumps(data));return p
        with patch.object(m.subprocess,'run',side_effect=corrupt):
            with self.assertRaisesRegex(m.Hold,'DF_FORMAT'):m.run_disk_status(self.root,self.root/'ppf.py',str(uuid.uuid4()))
    def test_22_session_bounds(self):
        with self.assertRaisesRegex(m.Hold,'SESSION_SCOPE'):m.session(self.root,max_seconds=601)
    def test_23_zero_new_exec_channels(self):
        src=SRC.read_text();self.assertNotIn('shell=True',src);self.assertNotIn('os.system(',src)
        self.assertEqual(json.loads(m.DISK_RECIPE_BYTES)['actions']['inspect']['command'],['df','-k','.'])
    def test_24_only_handler_pin_changes_worker(self):
        w=WORK.read_text();self.assertIn('STOP="$A/STOP"',w);self.assertIn('LOCK="$A/LOCK"',w);self.assertIn('python "$HANDLER" --session',w)
if __name__=='__main__':unittest.main(verbosity=2)
