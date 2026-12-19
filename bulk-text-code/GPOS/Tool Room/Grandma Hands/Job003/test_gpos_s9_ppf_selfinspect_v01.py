import datetime as dt
import hashlib
import importlib.util
import json
from pathlib import Path
import shutil
import tempfile
import unittest
import uuid

HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('gpos_selfinspect',HERE/'gpos_s9_ppf_selfinspect_v01.py')
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)

class FakeCoreClient:
    @staticmethod
    def offline_actions(action):
        if action != 'PING':raise ValueError('wrong action')
        return {'status':'S9_HANDS_PING_OK','device_id':m.DEVICE}

def job(action=m.ACTION,payload=None,age=0):
    return {'id':str(uuid.uuid4()),'action':action,'payload':{} if payload is None else payload,
            'created_at':(dt.datetime.now(dt.timezone.utc)-dt.timedelta(seconds=age)).isoformat()}

class SelfInspectTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup)
        self.home=Path(self.tmp.name)
        self.root=self.home/'GPOS'/'Hands'/'PPF_v0_1';self.root.mkdir(parents=True)
        shutil.copy2(HERE/'ppf.py',self.root/'ppf.py')
        shutil.copy2(HERE/'s9_original_client.py',self.root.parent/'s9_job003_core_client_v01.py')
        self.key=self.root.parent/'dummy-key'
        self.key.write_text('unit-test-no-signature')
    def expect_hold(self,fn,token):
        with self.assertRaises(m.Hold) as x:fn()
        self.assertIn(token,str(x.exception))
    def test_pins_real_files(self):
        h,root,source,client=m.local_paths(self.home)
        self.assertEqual(source.parent,root)
        self.assertEqual(m.digest(source),m.PPF_SHA)
        self.assertEqual(m.digest(client),m.CLIENT_SHA)
    def test_real_ppf_inspect_and_matching_receipt(self):
        result=m.run_inspect(self.root,self.root/'ppf.py',str(uuid.uuid4()))
        self.assertEqual(result['status'],'S9_PPF_SELF_INSPECT_OK')
        self.assertEqual(result['artifact_sha256'],m.PPF_SHA)
        self.assertFalse(result['apk_built'] or result['signed'] or result['installed'])
        self.assertEqual(m.load_original_client(self.root.parent/'s9_job003_core_client_v01.py').DEVICE,m.DEVICE)
    def test_repeat_manifest_is_idempotent(self):
        p=m.prepare_manifest(self.root);v=p.read_bytes()
        self.assertEqual(m.prepare_manifest(self.root),p)
        self.assertEqual(p.read_bytes(),v)
    def test_conflicting_manifest_holds(self):
        p=self.root/m.MANIFEST_NAME;p.write_text('{}')
        self.expect_hold(lambda:m.prepare_manifest(self.root),'MANIFEST_CONFLICT')
        self.assertEqual(p.read_text(),'{}')
    def test_pinned_source_tamper_holds(self):
        p=self.root/'ppf.py';p.write_bytes(p.read_bytes()+b'X')
        self.expect_hold(lambda:m.local_paths(self.home),'ORIGINAL_PPF_PIN')
    def test_symlinked_root_holds(self):
        self.root.rename(self.root.parent/'Actual')
        self.root.symlink_to(self.root.parent/'Actual')
        self.expect_hold(lambda:m.local_paths(self.home),'WORKSHOP_PATH')
    def test_replayed_receipt_refused(self):
        jobid=str(uuid.uuid4())
        m.run_inspect(self.root,self.root/'ppf.py',jobid)
        self.expect_hold(lambda:m.run_inspect(self.root,self.root/'ppf.py',jobid),'RECEIPT_REPLAY')
    def test_job_action_validation(self):
        d=job();self.assertEqual(m.validate_job(d),(d['id'],m.ACTION))
    def test_old_job_holds(self):self.expect_hold(lambda:m.validate_job(job(age=302)),'TIME_WINDOW')
    def test_future_job_holds(self):self.expect_hold(lambda:m.validate_job(job(age=-32)),'TIME_WINDOW')
    def test_payload_holds(self):self.expect_hold(lambda:m.validate_job(job(payload={'cmd':'sh'})),'PAYLOAD')
    def test_extra_field_holds(self):
        d=job();d['command']='rm';self.expect_hold(lambda:m.validate_job(d),'ENVELOPE')
    def test_bad_id_holds(self):
        d=job();d['id']='garbage';self.expect_hold(lambda:m.validate_job(d),'JOB_ID')
    def test_unsigned_job_holds(self):
        d=job();d['created_at']='2026-11-17 15:00:00'
        self.expect_hold(lambda:m.validate_job(d),'TIMEZONE')
    def test_no_job_yields_no_receipt(self):
        calls=[]
        def post(path,body,key):calls.append(path);return (204,None)
        self.assertEqual(m.poll_once(self.root,self.root/'ppf.py',FakeCoreClient(),self.key,post),'S9_PPF_SESSION_NO_JOB')
        self.assertEqual(calls,['/poll'])
    def test_real_ppf_cloud_success_simulated_transport(self):
        d=job();sent=[]
        def post(path,body,key):
            if path=='/poll':return 200,d
            sent.append(body);return 200,{'status':'RECORDED'}
        self.assertEqual(m.poll_once(self.root,self.root/'ppf.py',FakeCoreClient(),self.key,post),'S9_PPF_RECEIPT_SENT')
        self.assertEqual(sent[0]['id'],d['id']);self.assertTrue(sent[0]['ok'])
        self.assertEqual(sent[0]['result']['status'],'S9_PPF_SELF_INSPECT_OK')
    def test_unsupported_action_fails_with_matched_receipt(self):
        d=job(action='SHELL');sent=[]
        def post(path,body,key):
            if path=='/poll':return 200,d
            sent.append(body);return 200,{'status':'RECORDED'}
        self.assertEqual(m.poll_once(self.root,self.root/'ppf.py',FakeCoreClient(),self.key,post),'S9_PPF_REJECTED_RECEIPT_SENT')
        self.assertFalse(sent[0]['ok']);self.assertEqual(sent[0]['id'],d['id'])
    def test_no_remote_build_or_sign(self):
        text=(HERE/'gpos_s9_ppf_selfinspect_v01.py').read_text()
        self.assertIn("'command': ['sha256sum', 'ppf.py']",text)
        self.assertNotIn('assembleDebug',text)
        self.assertNotIn('apksigner sign',text)
        self.assertNotIn('shell=True',text)
    def test_receipt_server_ack_needed(self):
        d=job()
        def post(path,body,key):return ((200,d) if path=='/poll' else (200,{'status':'NOT_RECORDED'}))
        self.expect_hold(lambda:m.poll_once(self.root,self.root/'ppf.py',FakeCoreClient(),self.key,post),'CLOUD_RECEIPT')

if __name__=='__main__':unittest.main(verbosity=2)
