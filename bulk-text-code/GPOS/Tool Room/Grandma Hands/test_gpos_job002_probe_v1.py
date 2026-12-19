"""Disposable local tests: real GPOS S8 client + proposed bounded launcher + fake cloud transport.
No device, Supabase, production secrets, or original script modifications.
"""
import os
import pathlib
import shutil
import subprocess
import tempfile
import unittest

RUNNER='/mnt/data/GPOS_Grandma_Hands_Job002_Probe_v1.sh'
CLIENT='/mnt/data/gpos_s8_hands_client_v1.sh'
FAKE_CURL='''#!/usr/bin/env python3
import os,sys,json,pathlib,shutil
args=sys.argv[1:]
mode=os.environ.get('MOCK_MODE','good')
state=pathlib.Path(os.environ['MOCK_STATE'])
url=next((a for a in args if 'gpos-s8-hands-v1/' in a),'')
if '/client' in url:
    if mode=='download_fail':sys.exit(22)
    out=args[args.index('-o')+1]
    if mode=='tamper':pathlib.Path(out).write_text('echo BAD_PAYLOAD\\n')
    else:shutil.copyfile(os.environ['MOCK_CLIENT'],out)
    sys.exit(0)
if '/poll' in url:
    n=int(state.read_text()) if state.exists() else 0
    state.write_text(str(n+1))
    if mode=='bad_action':print('12345678-1234-1234-1234-123456789abc|DELETE')
    elif mode=='bad_id':print('x|PING')
    elif mode=='no_job':pass
    elif mode=='single_ping' and n>0:pass
    elif n<2:print(('12345678-1234-1234-1234-123456789abc' if n==0 else '12345678-1234-1234-1234-123456789abd')+'|PING')
    sys.exit(0)
if '/receipt' in url:
    data=json.load(sys.stdin)
    with open(os.environ['MOCK_RECEIPT'],'a') as f:f.write(json.dumps(data)+'\\n')
    if mode=='receipt_fail':sys.exit(22)
    print('RECEIPT_OK');sys.exit(0)
sys.exit(44)
'''

class Job002ProbeTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root=pathlib.Path(self.tmp.name)
        home=self.root/'home'; hands=home/'GPOS'/'Hands';hands.mkdir(parents=True)
        (hands/'s8.key').write_text('A'*43+'=')
        bindir=self.root/'bin';bindir.mkdir()
        curl=bindir/'curl';curl.write_text(FAKE_CURL);curl.chmod(0o755)
        getprop=bindir/'getprop';getprop.write_text('#!/bin/sh\necho 28\n');getprop.chmod(0o755)
        self.env={**os.environ,'HOME':str(home),'PATH':str(bindir)+':'+os.environ['PATH'],
                  'MOCK_STATE':str(self.root/'state'),'MOCK_RECEIPT':str(self.root/'receipts'),
                  'MOCK_CLIENT':CLIENT}
    def run_job(self,mode='good'):
        return subprocess.run(['bash',RUNNER],env={**self.env,'MOCK_MODE':mode},capture_output=True,text=True,timeout=20)
    def receipts(self):
        f=self.root/'receipts';return f.read_text().splitlines() if f.exists() else []
    def test_two_remote_pings_then_no_job(self):
        r=self.run_job()
        self.assertEqual(r.returncode,0,r.stdout+'\n'+r.stderr)
        self.assertIn('JOB002_LOCAL_POLLS_COMPLETE=3',r.stdout)
        self.assertEqual(len(self.receipts()),2)
        self.assertEqual([__import__('json').loads(x)['result'][:16] for x in self.receipts()],['S8_HANDS_PING_OK','S8_HANDS_PING_OK'])
        self.assertNotIn('AAAAAAAAAAAA',r.stdout)
    def test_already_no_jobs_is_clean_noop(self):
        r=self.run_job('no_job'); self.assertEqual(r.returncode,0,r.stdout+r.stderr)
        self.assertEqual(len(self.receipts()),0)
        self.assertEqual((self.root/'state').read_text(),'3')
    def test_tamper_sha_refused_before_poll(self):
        r=self.run_job('tamper');self.assertEqual(r.returncode,25)
        self.assertIn('SOURCE_SHA_MISMATCH',r.stdout)
        self.assertFalse((self.root/'state').exists())
    def test_download_failure_stops(self):
        r=self.run_job('download_fail');self.assertEqual(r.returncode,24)
        self.assertFalse((self.root/'state').exists())
    def test_bad_action_cannot_run(self):
        r=self.run_job('bad_action');self.assertEqual(r.returncode,27)
        self.assertIn('unapproved action',r.stdout)
        self.assertEqual(len(self.receipts()),0)
    def test_bad_job_id_cannot_run(self):
        r=self.run_job('bad_id');self.assertEqual(r.returncode,27)
        self.assertIn('invalid job ID',r.stdout)
        self.assertEqual(len(self.receipts()),0)
    def test_no_key_refuses_before_any_network(self):
        (self.root/'home'/'GPOS'/'Hands'/'s8.key').unlink()
        r=self.run_job();self.assertEqual(r.returncode,20)
        self.assertFalse((self.root/'state').exists())
    def test_wrong_key_length_refuses(self):
        (self.root/'home'/'GPOS'/'Hands'/'s8.key').write_text('wrong')
        r=self.run_job();self.assertEqual(r.returncode,21)
        self.assertFalse((self.root/'state').exists())
    def test_failed_receipt_does_not_claim_success(self):
        r=self.run_job('receipt_fail');self.assertEqual(r.returncode,27)
        self.assertIn('CLIENT_ERROR_AT_POLL_1',r.stdout)
        self.assertNotIn('JOB002_LOCAL_POLLS_COMPLETE',r.stdout)
    def test_single_ping_is_handled(self):
        r=self.run_job('single_ping');self.assertEqual(r.returncode,0,r.stdout+r.stderr)
        self.assertEqual(len(self.receipts()),1)
    def test_no_original_client_mutation(self):
        import hashlib
        v=hashlib.sha256(pathlib.Path(CLIENT).read_bytes()).hexdigest()
        self.assertEqual(v,'30193d979fb5de5ca3e337bbb1f2fc0f5a61a16a55a56979c6d4566143d26bc7')

if __name__=='__main__':unittest.main(verbosity=2)
