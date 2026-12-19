#!/usr/bin/env python3
"""Disposable offline QA for additive, existing Hands/PPF integration.
No Core credentials, network, device, package build, sign, or installation.
"""
import copy
import datetime as dt
import hashlib
import json
import pathlib
import shutil
import tempfile
import unittest
import uuid

import gpos_s9_hands_ppf_binding_v01 as binding

HERE = pathlib.Path(__file__).resolve().parent
S9 = HERE/'GPOS_S9_Hands_Core_Client_CANDIDATE_v01.py'
PPF = HERE/'ppf.py'
RECIPE = HERE/binding.RECIPE_NAME


class OfflineBindingQA(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix='gpos-ppf-bench-')
        self.addCleanup(self.temp.cleanup)
        t=pathlib.Path(self.temp.name)
        self.project=t/'FroggyProject'
        self.project.mkdir()
        (self.project/'.ppf.json').write_text(json.dumps(binding.MANIFEST,indent=2)+'\n')
        shutil.copy2(RECIPE,self.project/binding.RECIPE_NAME)
        self.s9=t/'original_s9.py';shutil.copy2(S9,self.s9)
        self.ppf=t/'original_ppf.py';shutil.copy2(PPF,self.ppf)
        self.pins=binding.LocalPins(self.s9,self.ppf,self.project)
        self.id=str(uuid.uuid4())
        self.now=dt.datetime.now(dt.timezone.utc)
        self.job={'id':self.id,'action':binding.PROPOSED_ACTION,'payload':{},
                  'created_at':self.now.isoformat()}
        self.calls=[]

    def post(self,route,body,key):
        self.calls.append((route,copy.deepcopy(body)))
        if route=='/poll':return 200,copy.deepcopy(self.job)
        self.assertEqual(route,'/receipt')
        return 200,{'status':'RECORDED'}

    def run_one(self):
        return binding.run_once(self.pins,pathlib.Path('/no-real-key'),post=self.post,now=self.now)

    def assert_failed_without_ppf(self):
        self.assertEqual('S9_HANDS_REJECTED_OR_HELD',self.run_one())
        self.assertEqual(['/poll','/receipt'],[r for r,b in self.calls])
        self.assertFalse(self.calls[1][1]['ok'])
        self.assertFalse((self.project/'receipts').exists())

    def test_01_original_sha_pins(self):
        self.assertEqual(binding.S9_SHA,binding.sha(S9))
        self.assertEqual(binding.PPF_SHA,binding.sha(PPF))
        self.assertEqual(binding.RECIPE_SHA,binding.sha(RECIPE))
        self.assertEqual(binding.RECIPE_BYTES,RECIPE.stat().st_size)

    def test_02_real_original_ppf_inspects_real_original_recipe(self):
        self.assertEqual('S9_HANDS_RECEIPT_SENT',self.run_one())
        self.assertEqual(['/poll','/receipt'],[r for r,b in self.calls])
        rec=self.calls[1][1]
        self.assertTrue(rec['ok']);self.assertEqual(self.id,rec['id'])
        self.assertEqual(binding.PROPOSED_RESULT,rec['result']['status'])
        self.assertEqual(binding.RECIPE_SHA,rec['result']['recipe_sha256'])
        self.assertFalse(rec['result']['apk_built'])
        self.assertFalse(rec['result']['signed'])
        self.assertFalse(rec['result']['installed'])
        self.assertEqual(binding.RECIPE_SHA,binding.sha(self.project/binding.RECIPE_NAME))
        self.assertTrue((self.project/'receipts'/(self.id+'-ppf-inspect.json')).is_file())

    def test_03_original_ping_preserved(self):
        self.job['action']='PING'
        self.assertEqual('S9_HANDS_RECEIPT_SENT',self.run_one())
        self.assertEqual('S9_HANDS_PING_OK',self.calls[1][1]['result']['status'])
        self.assertFalse((self.project/'receipts').exists())

    def test_04_unknown_remote_shell_refused(self):
        self.job['action']='SHELL'
        self.assert_failed_without_ppf()

    def test_05_remote_payload_injection_refused(self):
        self.job['payload']={'command':['sh','-c','echo bad']}
        self.assert_failed_without_ppf()
        self.assertEqual('HOLD_ACTION_OR_PAYLOAD',self.calls[1][1]['error'])

    def test_06_forged_go_refused(self):
        self.job['payload']={'GO':True}
        self.assert_failed_without_ppf()
        self.assertEqual('HOLD_ACTION_OR_PAYLOAD',self.calls[1][1]['error'])

    def test_07_unknown_envelope_field_refused(self):
        self.job['extra']='approval'
        self.assert_failed_without_ppf()
        self.assertEqual('HOLD_JOB_ENVELOPE',self.calls[1][1]['error'])

    def test_08_invalid_job_id_refused(self):
        self.job['id']='not-a-uuid'
        with self.assertRaisesRegex(binding.Hold,'JOB_ID'):
            self.run_one()

    def test_09_job_time_expired_refused(self):
        self.job['created_at']=(self.now-dt.timedelta(seconds=301)).isoformat()
        self.assert_failed_without_ppf()
        self.assertEqual('HOLD_JOB_EXPIRED_OR_FUTURE',self.calls[1][1]['error'])

    def test_10_job_time_future_refused(self):
        self.job['created_at']=(self.now+dt.timedelta(seconds=31)).isoformat()
        self.assert_failed_without_ppf()
        self.assertEqual('HOLD_JOB_EXPIRED_OR_FUTURE',self.calls[1][1]['error'])

    def test_11_manifest_mutated_refused(self):
        m=copy.deepcopy(binding.MANIFEST)
        m['actions']['inspect']['command']=['sh','-c','true']
        (self.project/'.ppf.json').write_text(json.dumps(m))
        self.assert_failed_without_ppf()
        self.assertEqual('HOLD_PPF_MANIFEST_POLICY',self.calls[1][1]['error'])

    def test_12_recipe_tampered_refused(self):
        with (self.project/binding.RECIPE_NAME).open('ab') as f:f.write(b'\n')
        self.assert_failed_without_ppf()
        self.assertEqual('HOLD_FROGGY_RECIPE_SHA_OR_FILE',self.calls[1][1]['error'])

    def test_13_ppf_tampered_refused(self):
        with self.ppf.open('ab') as f:f.write(b'\n# changed\n')
        self.assert_failed_without_ppf()
        self.assertEqual('HOLD_ORIGINAL_PPF_SHA_OR_FILE',self.calls[1][1]['error'])

    def test_14_s9_client_tamper_refused_before_poll(self):
        with self.s9.open('ab') as f:f.write(b'\n# changed\n')
        with self.assertRaisesRegex(binding.Hold,'S9_CLIENT_SHA_OR_FILE'):
            self.run_one()
        self.assertEqual([],self.calls)

    def test_15_manifest_symlink_refused(self):
        (self.project/'.ppf.json').unlink()
        (self.project/'.ppf.json').symlink_to(self.ppf)
        self.assert_failed_without_ppf()
        self.assertEqual('HOLD_PPF_MANIFEST_MISSING_OR_LINKED',self.calls[1][1]['error'])

    def test_16_recipe_symlink_refused(self):
        (self.project/binding.RECIPE_NAME).unlink()
        (self.project/binding.RECIPE_NAME).symlink_to(RECIPE)
        self.assert_failed_without_ppf()

    def test_17_receipts_symlink_refused(self):
        (self.project/'receipts').symlink_to(self.project, target_is_directory=True)
        self.assertEqual('S9_HANDS_REJECTED_OR_HELD',self.run_one())
        self.assertEqual('HOLD_RECEIPTS_UNSAFE',self.calls[1][1]['error'])

    def test_18_no_clobber_duplicate_receipt(self):
        self.assertEqual('S9_HANDS_RECEIPT_SENT',self.run_one())
        self.calls.clear()
        self.assertEqual('S9_HANDS_REJECTED_OR_HELD',self.run_one())
        self.assertEqual('HOLD_EXISTING_RECEIPT_NO_OVERWRITE',self.calls[1][1]['error'])

    def test_19_no_job_does_not_run_ppf(self):
        def no_job(route,body,key):return 204,None
        self.assertEqual('S9_HANDS_NO_JOB',binding.run_once(self.pins,pathlib.Path('/none'),post=no_job))
        self.assertFalse((self.project/'receipts').exists())

    def test_20_missing_recipe_refused(self):
        (self.project/binding.RECIPE_NAME).unlink()
        self.assert_failed_without_ppf()

    def test_21_bad_receipt_ack_holds(self):
        def post(route,body,key):
            if route=='/poll':return 200,copy.deepcopy(self.job)
            return 409,{'error':'not_claimed'}
        with self.assertRaisesRegex(binding.Hold,'RECEIPT_NOT_ACKNOWLEDGED'):
            binding.run_once(self.pins,pathlib.Path('/none'),post=post,now=self.now)

    def test_22_project_symlink_refused(self):
        shortcut=pathlib.Path(self.temp.name)/'linkproject'
        shortcut.symlink_to(self.project, target_is_directory=True)
        self.pins=binding.LocalPins(self.s9,self.ppf,shortcut)
        self.assert_failed_without_ppf()

    def test_23_legacy_tools_handler_preserved(self):
        self.job['action']='TOOLS'
        self.assertEqual('S9_HANDS_RECEIPT_SENT',self.run_one())
        self.assertEqual('S9_HANDS_TOOLS_OK',self.calls[1][1]['result']['status'])

    def test_24_ppf_manifest_only_inspect(self):
        self.assertEqual({'inspect'},set(binding.MANIFEST['actions']))
        self.assertEqual(['sha256sum',binding.RECIPE_NAME],binding.MANIFEST['actions']['inspect']['command'])

    def test_25_no_external_trigger_by_default(self):
        import subprocess,sys
        p=subprocess.run([sys.executable,str(HERE/'gpos_s9_hands_ppf_binding_v01.py')],capture_output=True,text=True,check=True)
        self.assertIn('SOURCE_ONLY',p.stdout)
        self.assertFalse((self.project/'receipts').exists())

if __name__=='__main__':unittest.main(verbosity=2)
