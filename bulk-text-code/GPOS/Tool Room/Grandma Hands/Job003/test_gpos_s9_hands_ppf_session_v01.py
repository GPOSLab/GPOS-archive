#!/usr/bin/env python3
"""Isolated session-runner QA: NO remote calls, no device wake/Termux changes."""
import datetime as dt
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
import uuid

import gpos_s9_hands_ppf_session_v01 as session
import gpos_s9_hands_ppf_binding_v01 as binding

ROOT=Path(__file__).resolve().parent
class SessionTests(unittest.TestCase):
    def setUp(self):
        t=tempfile.TemporaryDirectory(prefix='gpos-s9-ppf-session-')
        self.addCleanup(t.cleanup)
        self.root=Path(t.name)
        self.project=self.root/'project';self.project.mkdir()
        shutil.copy2(ROOT/binding.RECIPE_NAME,self.project/binding.RECIPE_NAME)
        (self.project/'.ppf.json').write_text(json.dumps(binding.MANIFEST)+'\n')
        self.s9=self.root/'s9.py';shutil.copy2(ROOT/'GPOS_S9_Hands_Core_Client_CANDIDATE_v01.py',self.s9)
        self.ppf=self.root/'ppf.py';shutil.copy2(ROOT/'ppf.py',self.ppf)
        self.pins=binding.LocalPins(self.s9,self.ppf,self.project)
        self.key=self.root/'NO_REAL_KEY'
        self.stop=self.root/'STOP'
        self.time=[0.0]
        self.mono=lambda:self.time[0]
        self.sleep=lambda v:self.time.__setitem__(0,self.time[0]+v)
        self.now=dt.datetime.now(dt.timezone.utc)
        self.job={'id':str(uuid.uuid4()),'action':'LIL_BAKER_PREFLIGHT','payload':{},'created_at':self.now.isoformat()}
        self.calls=[]
        self.response=200
        self.job_once=False
        self.count=0

    def post(self,route,body,key):
        self.calls.append((route,body))
        if route=='/poll':
            self.count+=1
            if self.response==204 or self.job_once and self.count>1:return 204,None
            if self.response==503:raise OSError('simulated service error')
            return 200,self.job.copy()
        self.assertEqual(route,'/receipt')
        return 200,{'status':'RECORDED'}

    def run_session(self,binding_path=None,**kw):
        return session.run_foreground_session(binding_path=binding_path or ROOT/'gpos_s9_hands_ppf_binding_v01.py',
          pins=self.pins,key=self.key,post=self.post,stop=self.stop,mono=self.mono,
          sleep=kw.pop('sleep',self.sleep), rules=kw.pop('rules',session.SessionRules(seconds=30,poll_interval_seconds=15,max_jobs=1)),**kw)

    def test_pin_binding_unmodified(self):
        self.assertEqual(session.BINDING_SHA,binding.sha(ROOT/'gpos_s9_hands_ppf_binding_v01.py'))

    def test_original_preflight_ppf_executes_real_inspect_once(self):
        result=self.run_session()
        self.assertEqual(1,result['jobs'])
        self.assertEqual(1,result['polls'])
        self.assertEqual(['/poll','/receipt'],[c[0] for c in self.calls])
        self.assertEqual(binding.PROPOSED_RESULT,self.calls[1][1]['result']['status'])
        self.assertFalse(self.calls[1][1]['result']['apk_built'])

    def test_ping_original_action_preserved(self):
        self.job['action']='PING';result=self.run_session()
        self.assertEqual(1,result['jobs'])
        self.assertEqual('S9_HANDS_PING_OK',self.calls[1][1]['result']['status'])
        self.assertFalse((self.project/'receipts').exists())

    def test_no_job_bounded_two_polls(self):
        self.response=204;result=self.run_session()
        self.assertEqual(2,result['polls']);self.assertEqual(0,result['jobs'])
        self.assertEqual(30.0,self.time[0])
        self.assertFalse((self.project/'receipts').exists())

    def test_stop_before_start_performs_no_cloud_call(self):
        self.stop.touch();r=self.run_session()
        self.assertEqual('STOPPED',r['status']);self.assertFalse(r['poll_attempted']);self.assertEqual([],self.calls)

    def test_stop_after_first_no_job(self):
        self.response=204
        def sleep(v):self.sleep(v);self.stop.touch()
        r=self.run_session(sleep=sleep)
        self.assertEqual('STOPPED',r['status']);self.assertEqual(1,r['polls'])

    def test_stop_symlink_denied_before_network(self):
        self.stop.symlink_to(self.ppf)
        with self.assertRaisesRegex(session.Hold,'STOP_SYMLINK'):self.run_session()
        self.assertFalse(self.calls)

    def test_unknown_shell_failure_receipt_then_stop(self):
        self.job['action']='SHELL';r=self.run_session()
        self.assertEqual('REJECTED_JOB_STOP',r['status']);self.assertEqual(1,r['rejections'])
        self.assertFalse(self.calls[1][1]['ok']);self.assertFalse((self.project/'receipts').exists())

    def test_forged_owner_flag_failure_receipt_then_stop(self):
        self.job['payload']={'owner_go':True};r=self.run_session()
        self.assertEqual('REJECTED_JOB_STOP',r['status']);self.assertEqual(1,r['rejections'])
        self.assertEqual('HOLD_ACTION_OR_PAYLOAD',self.calls[1][1]['error'])

    def test_recipe_modified_fails_before_poll(self):
        with (self.project/binding.RECIPE_NAME).open('ab') as f:f.write(b'XXX')
        with self.assertRaisesRegex(ValueError,'FROGGY_RECIPE_SHA'):self.run_session()
        self.assertFalse(self.calls)

    def test_original_ppf_modified_fails_before_poll(self):
        with self.ppf.open('ab') as f:f.write(b'# mutated')
        with self.assertRaisesRegex(ValueError,'ORIGINAL_PPF_SHA'):self.run_session()
        self.assertFalse(self.calls)

    def test_original_s9_modified_fails_before_poll(self):
        with self.s9.open('ab') as f:f.write(b'# mutated')
        with self.assertRaisesRegex(ValueError,'S9_CLIENT_SHA'):self.run_session()
        self.assertFalse(self.calls)

    def test_safety_interval_short_denied(self):
        with self.assertRaisesRegex(session.Hold,'SESSION_RULES'):
            self.run_session(rules=session.SessionRules(seconds=30,poll_interval_seconds=1))
        self.assertFalse(self.calls)

    def test_safety_duration_long_denied(self):
        with self.assertRaisesRegex(session.Hold,'SESSION_RULES'):
            self.run_session(rules=session.SessionRules(seconds=3600))
        self.assertFalse(self.calls)

    def test_repeated_cloud_errors_stop(self):
        self.response=503;r=self.run_session(rules=session.SessionRules(seconds=45,max_errors=2,poll_interval_seconds=15))
        self.assertEqual('HOLD_REPEATED_POLL_FAILURE',r['status'])
        self.assertEqual(2,r['polls']);self.assertEqual(2,r['errors']);self.assertEqual(2,len(self.calls))

    def test_source_pin_tamper_stops_before_network(self):
        copy=self.root/'binding.py';shutil.copy2(ROOT/'gpos_s9_hands_ppf_binding_v01.py',copy)
        with copy.open('ab') as f:f.write(b'# tamper')
        with self.assertRaisesRegex(session.Hold,'BINDING_SOURCE_PIN'):
            self.run_session(binding_path=copy)
        self.assertFalse(self.calls)

    def test_no_external_activation_by_default(self):
        p=subprocess.run([sys.executable,str(ROOT/'gpos_s9_hands_ppf_session_v01.py')],capture_output=True,text=True,check=True)
        self.assertIn('SOURCE_ONLY',p.stdout)
        self.assertFalse(self.calls)

    def test_do_not_repeat_preflight_receipt(self):
        self.job_once=True
        r=self.run_session(rules=session.SessionRules(seconds=60,max_jobs=4,poll_interval_seconds=15))
        self.assertEqual(1,r['jobs'])
        self.assertEqual(1,len([c for c in self.calls if c[0]=='/receipt']))

if __name__=='__main__':unittest.main(verbosity=2)
