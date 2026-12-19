import datetime as dt
import json
import pathlib
import sys
import unittest
import uuid
from unittest.mock import patch
sys.path.insert(0,str(pathlib.Path(__file__).parent))
import gpos_tool006_s9_core_receipt_join_v01 as j
import gpos_tool006_owner_intent_guard as g

NOW=dt.datetime(2026,11,16,5,20,0,tzinfo=dt.timezone.utc)
ROW={'id':'16077610-e0b0-4dc3-b6b3-ad7d8f212ab6','device_id':j.DEVICE,'action':'PING',
     'payload':{},'state':'done','created_at':'2026-11-16 05:09:10.838375+00',
     'claimed_at':'2026-11-16 05:15:17.134+00','completed_at':'2026-11-16 05:15:17.686+00',
     'result':{'status':j.RECEIPT_STATUS,'device_id':j.DEVICE},'error_text':None}
PROP={'schema':g.SCHEMA,'request_id':'d2ab3fd0-224e-4e53-bc4c-d41e9d18eed1',
      'issued_at_utc':'2026-11-16T05:19:00Z','operation':g.OPERATION,'mission':'universe','owner_gate':'HOLD'}

def raw(a):return json.dumps(a,sort_keys=True).encode()
class Checks(unittest.TestCase):
    def test_valid_join_still_hold(self):
        r=j.join(raw(ROW),raw(PROP),now=NOW)
        self.assertEqual(r['stage6_disposition'],'HOLD_CHAT_ORIGIN_AND_AUTOMATIC_RECEIVER')
        self.assertFalse(r['native_chat_ingress_connected'])
        self.assertFalse(r['cloud_mutated'])
        self.assertEqual(r['observed_core_receipt']['observed_result'],j.RECEIPT_STATUS)
    def test_valid_observation(self):
        self.assertEqual(j.inspect_receipt(raw(ROW))['observed_state'],'done')
    def test_guard_source_pin(self):
        j.guard_pinned()
    def bad_row(self,patch_fields,code):
        with self.assertRaises(j.Hold) as e:
            j.inspect_receipt(raw(dict(ROW,**patch_fields)))
        self.assertEqual(str(e.exception),code)
    def test_wrong_device(self):self.bad_row({'device_id':'core-other'},'HOLD_WRONG_JOB_IDENTITY_OR_ACTION')
    def test_shell(self):self.bad_row({'action':'SHELL'},'HOLD_WRONG_JOB_IDENTITY_OR_ACTION')
    def test_update_check(self):self.bad_row({'action':'UPDATE_CHECK'},'HOLD_WRONG_JOB_IDENTITY_OR_ACTION')
    def test_payload(self):self.bad_row({'payload':{'cmd':'x'}},'HOLD_WRONG_JOB_IDENTITY_OR_ACTION')
    def test_queued(self):self.bad_row({'state':'queued'},'HOLD_JOB_NOT_PROVEN_DONE')
    def test_claimed(self):self.bad_row({'state':'claimed'},'HOLD_JOB_NOT_PROVEN_DONE')
    def test_failed(self):self.bad_row({'state':'failed'},'HOLD_JOB_NOT_PROVEN_DONE')
    def test_wrong_status(self):self.bad_row({'result':{'status':'FAKE_OK','device_id':j.DEVICE}},'HOLD_JOB_NOT_PROVEN_DONE')
    def test_error(self):self.bad_row({'error_text':'bad'},'HOLD_JOB_NOT_PROVEN_DONE')
    def test_wrong_time_order(self):self.bad_row({'completed_at':'2026-11-16 05:14:00+00'},'HOLD_JOB_TIME_ORDER')
    def test_missing_timestamp(self):self.bad_row({'claimed_at':None},'HOLD_BAD_CLAIMED_AT')
    def test_wrong_uuid(self):self.bad_row({'id':'abc'},'HOLD_BAD_JOB_ID')
    def test_forged_extra_fields(self):self.bad_row({'authenticated_chat_origin_proven':True},'HOLD_CORE_EVIDENCE_FIELDS')
    def test_invalid_utf8(self):
        with self.assertRaises(j.Hold):j.inspect_receipt(b'\xff')
    def test_duplicate_json_field(self):
        with self.assertRaises(j.Hold):j.inspect_receipt(b'{"id":"a","id":"b"}')
    def test_large_response(self):
        with self.assertRaises(j.Hold):j.inspect_receipt(b'x'*5000)
    def test_forged_owner_go(self):
        with self.assertRaises(j.Hold):j.join(raw(ROW),raw(dict(PROP,owner_gate='GO')),now=NOW)
    def test_wrong_mission(self):
        with self.assertRaises(j.Hold):j.join(raw(ROW),raw(dict(PROP,mission='ndt')),now=NOW)
    def test_stale_proposal(self):
        with self.assertRaises(j.Hold):j.join(raw(ROW),raw(dict(PROP,issued_at_utc='2026-11-15T00:00:00Z')),now=NOW)
    def test_unapproved_operation(self):
        with self.assertRaises(j.Hold):j.join(raw(ROW),raw(dict(PROP,operation='ENQUEUE')),now=NOW)
    def test_guard_pin_mutated(self):
        with patch.object(j,'EXPECTED_GUARD_SHA256','0'*64):
            with self.assertRaises(j.Hold):j.guard_pinned()
    def test_non_utc_time(self):self.bad_row({'claimed_at':'2026-11-16T00:15:17-05:00'},'HOLD_BAD_CLAIMED_AT')
    def test_no_raw_credentials(self):
        self.assertNotIn('BEGIN PRIVATE KEY',pathlib.Path(j.__file__).read_text())
        self.assertFalse(j.join(raw(ROW),raw(PROP),now=NOW)['chat_origin_authentication_proven'])

if __name__=='__main__':unittest.main(verbosity=2)
