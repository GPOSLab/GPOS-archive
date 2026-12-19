from __future__ import annotations
import importlib.util
import json
import os
from pathlib import Path
import stat
import tempfile
import unittest
import uuid
from unittest.mock import patch

SOURCE=Path(__file__).with_name('gpos_s9_stage13_lifecycle_reporter_v01.py')
spec=importlib.util.spec_from_file_location('gpos_stage13_lifecycle',SOURCE)
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)

class Response:
    status=200
    def __init__(self,body):self.body=body
    def __enter__(self):return self
    def __exit__(self,*a):return False
    def read(self,n):return self.body[:n]
class Opener:
    def __init__(self,body):self.body=body;self.requests=[]
    def open(self,req,timeout=12):self.requests.append((req,timeout));return Response(self.body)
class Client:
    CORE='https://example.test/functions/v1/gpos-core'
    @staticmethod
    def json_bytes(x):return json.dumps(x,sort_keys=True,separators=(',',':')).encode()
    @staticmethod
    def signature(*args):
        if args[0]!='POST' or args[1]!=m.CORE_ROUTE: raise AssertionError('path not pinned')
        return 'mock_signature'
class Stage13(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.home=Path(self.tmp.name)
        self.a=self.home/'GPOS'/'Hands'/'Auto'
        self.p=self.home/'GPOS'/'Hands'/'PPF_v0_1'
        self.a.mkdir(parents=True,mode=0o700)
        self.p.mkdir(parents=True)
        self.offset=0;self.pid=os.getpid()
        self.source_pin_patch=patch.object(m,'SOURCE_PINS',())
        self.source_pin_patch.start()
        self.addCleanup(self.source_pin_patch.stop)
        self.log=self.a/'worker.log'
        self.log.write_text('2026-11-18T12:18:00Z SHIFT_STARTED\n2026-11-18T12:19:00Z SHIFT_STOPPED\n')
    def ready(self):
        (self.a/'LOCK').mkdir()
        (self.a/'LOCK'/'pid').write_text(str(self.pid)+'\n')
    def stopped(self):
        (self.a/'STOP').write_bytes(b'');(self.a/'STOP').chmod(0o600)
    def check(self,phase):m.local_evidence(self.home,phase,self.pid,self.offset)
    def assert_hold(self,phase,reason):
        with self.assertRaises(m.Hold) as ctx:self.check(phase)
        self.assertEqual(str(ctx.exception),reason)
    def test_positive_ready(self):self.ready();self.check('READY')
    def test_positive_stop(self):self.stopped();self.check('STOP_VERIFIED')
    def test_ready_requires_live_worker(self):self.assert_hold('READY','WORKER_LOCK_PID')
    def test_ready_rejects_stop(self):self.ready();self.stopped();self.assert_hold('READY','STOP_PREVENTS_READY')
    def test_ready_rejects_pid_drift(self):self.ready();(self.a/'LOCK'/'pid').write_text('1\n');self.assert_hold('READY','WORKER_LOCK_PID')
    def test_stop_requires_stop(self):self.assert_hold('STOP_VERIFIED','STOP_NOT_RESTORED')
    def test_stop_rejects_unsafe_mode(self):self.stopped();(self.a/'STOP').chmod(0o644);self.assert_hold('STOP_VERIFIED','STOP_NOT_RESTORED')
    def test_stop_rejects_nonempty_stop(self):self.stopped();(self.a/'STOP').write_text('false');self.assert_hold('STOP_VERIFIED','STOP_NOT_RESTORED')
    def test_stop_rejects_lock(self):self.stopped();(self.a/'LOCK').mkdir();self.assert_hold('STOP_VERIFIED','WORKER_LOCK_PRESENT')
    def test_stop_rejects_enable(self):self.stopped();(self.a/'OWNER_BOOT_ENABLE').write_text('abc');self.assert_hold('STOP_VERIFIED','BOOT_ENABLE_PRESENT')
    def test_stop_rejects_missing_fresh_log(self):self.stopped();self.offset=self.log.stat().st_size;self.assert_hold('STOP_VERIFIED','FRESH_WORKER_LOG_MARKER_MISSING')
    def test_stop_rejects_tampered_log(self):self.stopped();self.log.write_text('SHIFT_STOPPED\n');self.assert_hold('STOP_VERIFIED','FRESH_WORKER_LOG_MARKER_MISSING')
    def test_stop_rejects_symlink_stop(self):
        self.stopped();(self.a/'STOP').unlink();(self.a/'STOP').symlink_to(self.log);self.assert_hold('STOP_VERIFIED','STOP_NOT_RESTORED')
    def test_stop_rejects_unsafe_directory(self):self.stopped();self.a.chmod(0o755);self.assert_hold('STOP_VERIFIED','AUTO_DIRECTORY_MODE')
    def test_stop_rejects_log_truncate(self):self.stopped();self.offset=self.log.stat().st_size+1;self.assert_hold('STOP_VERIFIED','FRESH_WORKER_LOG_MARKER_MISSING')
    def test_phase_rejects_extra(self):self.assert_hold('RUN','PHASE_NOT_ALLOWED')
    def test_uuid4(self):
        token=str(uuid.uuid4())
        self.assertEqual(m.canonical_uuid4(token),token)
    def test_uuid4_rejects_other(self):
        for s in ('hello',str(uuid.uuid1()),str(uuid.uuid4()).upper()):
            with self.assertRaises(m.Hold):m.canonical_uuid4(s)
    def test_signed_post_exact_route_and_ack(self):
        session=str(uuid.uuid4());p={'schema':m.SCHEMA,'session_id':session,'phase':'READY','proof':m.PROOF['READY']}
        op=Opener(json.dumps({'status':'LIFECYCLE_RECORDED','phase':'READY','session_id':session}).encode())
        out=m.submit_lifecycle(Client(),Path('/fake/key'),p,opener=op,clock=lambda:1795000000,nonce_factory=lambda:'a'*32)
        self.assertEqual(out['phase'],'READY')
        req,timeout=op.requests[0]
        self.assertEqual(req.full_url,Client.CORE+m.CORE_ROUTE)
        self.assertEqual(json.loads(req.data),p)
        self.assertEqual(req.get_method(),'POST')
        self.assertEqual(timeout,12)
    def test_ack_mismatch_rejected(self):
        p={'schema':m.SCHEMA,'session_id':str(uuid.uuid4()),'phase':'READY','proof':m.PROOF['READY']}
        op=Opener(b'{"status":"LIFECYCLE_RECORDED","phase":"STOP_VERIFIED","session_id":"fake"}')
        with self.assertRaisesRegex(m.Hold,'LIFECYCLE_ACK_MISMATCH'):
            m.submit_lifecycle(Client(),Path('/fake/key'),p,opener=op,clock=lambda:1795000000,nonce_factory=lambda:'a'*32)
    def test_invalid_nonce_rejected(self):
        p={'schema':m.SCHEMA,'session_id':str(uuid.uuid4()),'phase':'READY','proof':m.PROOF['READY']}
        with self.assertRaisesRegex(m.Hold,'NONCE_INVALID'):
            m.submit_lifecycle(Client(),Path('/fake/key'),p,clock=lambda:1795000000,nonce_factory=lambda:'NOPE')
    def test_original_source_hash_guard(self):
        f=self.home/'test_client.py';f.write_text('fake')
        with self.assertRaisesRegex(m.Hold,'ORIGINAL_CLIENT_PIN'):m.pin(f,m.CLIENT_SHA,m.CLIENT_LEN)
    def test_no_side_effect_functions_in_reporter(self):
        txt=SOURCE.read_text()
        for bad in ('subprocess.run(', 'os.system(', 'shutil.move(', 'unlink(', '.write_text(', '.write_bytes(', 'chmod(', 'rm -rf', 'OWNER_BOOT_ENABLE\').unlink'):
            self.assertNotIn(bad,txt)
if __name__=='__main__':unittest.main(verbosity=2)
