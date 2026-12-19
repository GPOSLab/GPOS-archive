import importlib.util
from pathlib import Path
import os
import stat
import tempfile
import unittest
from unittest.mock import patch
import json
import subprocess
import hashlib
import base64

MODULE = Path(__file__).with_name('gpos_s9_hands_core_client_v01.py')
spec = importlib.util.spec_from_file_location('s9', MODULE)
s9 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(s9)

class Response:
    def __init__(self, status=200, data=b'{}'):
        self.status, self.data = status, data
    def __enter__(self): return self
    def __exit__(self, *args): return False
    def read(self, amt): return self.data[:amt]

class FakeOpener:
    def __init__(self, result): self.result = result; self.request = None
    def open(self, request, timeout):
        self.request = request
        if isinstance(self.result, Exception): raise self.result
        return self.result

class CoreTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        home = Path(self.temp.name)
        d=home/'GPOS'/'Hands';d.mkdir(parents=True)
        self.key=d/'s9-core.key';self.pub=d/'s9-core.pub.der'
        subprocess.run(['openssl','genrsa','-out',str(self.key),'2048'],capture_output=True,check=True)
        subprocess.run(['openssl','pkey','-in',str(self.key),'-pubout','-outform','DER','-out',str(self.pub)],capture_output=True,check=True)
        self.key.chmod(0o600)
        self.home=home
    def post(self, path, value, resp):
        return s9.core_post(path,value,self.key,FakeOpener(resp),clock=lambda:1792100000,nonce_factory=lambda:'a'*32)
    def test_01_source_syntax(self):
        self.assertTrue(MODULE.read_text().startswith('#!/data/data/com.termux/'))
    def test_02_no_network_offline(self):
        self.assertEqual(s9.main(['--offline-status']),0)
    def test_03_public_key_pin_pass(self):
        with patch.object(s9,'EXPECTED_PUB_SHA', hashlib.sha256(self.pub.read_bytes()).hexdigest()):
            self.assertEqual(self.key,s9.private_key_location(self.home))
    def test_04_public_key_mismatch(self):
        with self.assertRaisesRegex(s9.Hold,'PUBLIC_KEY_PIN'):
            s9.private_key_location(self.home)
    def test_05_private_key_exposed_rejected(self):
        self.key.chmod(0o644)
        with patch.object(s9,'EXPECTED_PUB_SHA', hashlib.sha256(self.pub.read_bytes()).hexdigest()):
            with self.assertRaisesRegex(s9.Hold,'PERMISSIONS'):
                s9.private_key_location(self.home)
    def test_06_symlink_key_rejected(self):
        other=self.home/'unlinked';self.key.rename(other);self.key.symlink_to(other)
        with self.assertRaisesRegex(s9.Hold,'LINKED'):
            s9.private_key_location(self.home)
    def test_07_canonical_signature_verified(self):
        opener=FakeOpener(Response(data=b'{"status":"READY"}'))
        code, data=s9.core_post('/update-manifest',{'package_name':'x'},self.key,opener,clock=lambda:1792100000,nonce_factory=lambda:'a'*32)
        r=opener.request; body=r.data
        can='\n'.join(('POST','/update-manifest',r.headers['X-core-ts'],r.headers['X-core-nonce'],hashlib.sha256(body).hexdigest())).encode()
        with tempfile.TemporaryDirectory() as t:
            canfile=Path(t)/'msg';sigfile=Path(t)/'sig';canfile.write_bytes(can);sigfile.write_bytes(base64.b64decode(r.headers['X-core-signature']))
            pubpem=Path(t)/'pub.pem'
            subprocess.run(['openssl','pkey','-in',str(self.key),'-pubout','-out',str(pubpem)],capture_output=True,check=True)
            out=subprocess.run(['openssl','dgst','-sha256','-verify',str(pubpem),'-signature',str(sigfile),str(canfile)],capture_output=True,check=True)
            self.assertIn(b'Verified OK',out.stdout)
        self.assertEqual(code,200);self.assertEqual(data['status'],'READY')
    def test_08_signed_probe(self):
        self.assertEqual('S9_HANDS_SIGNED_PROBE_PASS',s9.run('probe',self.key,post=lambda p,b,k:(200,{'package_name':s9.PROBE_PACKAGE,'status':'NO_MANIFEST'})))
    def test_09_probe_failure_holds(self):
        with self.assertRaisesRegex(s9.Hold,'PROBE_RESPONSE'):
            s9.run('probe',self.key,post=lambda *a:(200,{'status':'APPROVED'}))
    def test_10_poll_no_job(self):
        self.assertEqual(s9.run('poll-once',self.key,post=lambda *a:(204,None)),'S9_HANDS_CONNECTED_NO_JOB')
    def test_11_ping_job_receipt(self):
        calls=[]
        uid='eaa7ab63-579c-48cb-94c7-462f81d38d07'
        def post(p,b,k):
            calls.append((p,b))
            return (200,{'id':uid,'action':'PING','payload':{}}) if p=='/poll' else (200,{'status':'RECORDED'})
        self.assertEqual(s9.run('poll-once',self.key,post),'S9_HANDS_RECEIPT_SENT')
        self.assertEqual(calls[1][1]['result']['status'],'S9_HANDS_PING_OK')
    def test_12_tools_job_receipt(self):
        calls=[]; uid='eaa7ab63-579c-48cb-94c7-462f81d38d07'
        def post(p,b,k):
            calls.append((p,b))
            return (200,{'id':uid,'action':'TOOLS','payload':{}}) if p=='/poll' else (200,{'status':'RECORDED'})
        self.assertEqual(s9.run('poll-once',self.key,post),'S9_HANDS_RECEIPT_SENT')
        self.assertTrue(all(isinstance(v,bool) for v in calls[1][1]['result']['available'].values()))
    def test_13_dangerous_action_refused(self):
        calls=[];uid='eaa7ab63-579c-48cb-94c7-462f81d38d07'
        def post(p,b,k):
            calls.append((p,b))
            return (200,{'id':uid,'action':'SHELL','payload':{'command':'rm -rf /'}}) if p=='/poll' else (200,{'status':'RECORDED'})
        self.assertEqual(s9.run('poll-once',self.key,post),'S9_HANDS_REJECTED_UNAUTHORIZED_JOB')
        self.assertEqual(calls[1][1]['ok'],False)
    def test_14_ping_payload_refused(self):
        calls=[];uid='eaa7ab63-579c-48cb-94c7-462f81d38d07'
        def post(p,b,k):
            calls.append((p,b))
            return (200,{'id':uid,'action':'PING','payload':{'cmd':'uname'}}) if p=='/poll' else (200,{'status':'RECORDED'})
        self.assertEqual(s9.run('poll-once',self.key,post),'S9_HANDS_REJECTED_UNAUTHORIZED_JOB')
        self.assertFalse(calls[1][1]['ok'])
    def test_15_invalid_job_id_holds(self):
        with self.assertRaisesRegex(s9.Hold,'JOB_ID_INVALID'):
            s9.parse_job({'id':'../../etc/passwd','action':'PING','payload':{}})
    def test_16_receipt_unacknowledged_holds(self):
        uid='eaa7ab63-579c-48cb-94c7-462f81d38d07'
        def post(p,b,k):return (200,{'id':uid,'action':'PING','payload':{}}) if p=='/poll' else (200,{'status':'WHATEVER'})
        with self.assertRaisesRegex(s9.Hold,'RECEIPT_NOT_ACKNOWLEDGED'):
            s9.run('poll-once',self.key,post)
    def test_17_oversized_response_holds(self):
        with self.assertRaisesRegex(s9.Hold,'RESPONSE_TOO_LARGE'):
            self.post('/poll',{},Response(data=b'x'*(s9.MAX_RESPONSE+1)))
    def test_18_non_json_holds(self):
        with self.assertRaisesRegex(s9.Hold,'CORE_JSON_INVALID'):
            self.post('/poll',{},Response(data=b'not-json'))
    def test_19_nonallowlisted_route_holds(self):
        with self.assertRaisesRegex(s9.Hold,'ROUTE_NOT_ALLOWED'):
            self.post('/shell',{},Response())
    def test_20_invalid_nonce_holds(self):
        with self.assertRaisesRegex(s9.Hold,'INVALID_NONCE'):
            s9.core_post('/poll',{},self.key,FakeOpener(Response()),clock=lambda:1792100000,nonce_factory=lambda:'h'*32)
    def test_21_signed_request_204_no_job(self):
        self.assertEqual(self.post('/poll',{},Response(status=204,data=b'')),(204,None))
    def test_22_redirect_denied(self):
        with self.assertRaisesRegex(s9.Hold,'UNEXPECTED_HTTP_REDIRECT'):
            s9.NoRedirect().redirect_request(None,None,302,'redirect',{},'https://evil.example')
    def test_23_bad_envelope_holds(self):
        with self.assertRaisesRegex(s9.Hold,'JOB_ENVELOPE_INVALID'):
            s9.parse_job({'id':'eaa7ab63-579c-48cb-94c7-462f81d38d07','action':'PING','payload':None})

if __name__=='__main__':unittest.main(verbosity=1)
