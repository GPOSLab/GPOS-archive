"""One bounded new LAB04 protocol seam, not the old LAB02 regression campaign."""
import hashlib
import json
import pathlib
import unittest
import zipfile
import crew_tool_link_local as c

RECEIPT=pathlib.Path('/mnt/data/gpos_antfarm_study/LAB04_REAL_TOOL_EXCHANGE_RECEIPT.json')
ORIGINAL=pathlib.Path('/mnt/data/gpos_antfarm_study/GPOS_AntFarm_Cartridge_Real_Communication_2026-11-05.zip')
ORIGINAL_SHA='182b7239fef730265e113e2a89c9d97d93252e0474dc8cc90a6a4b8b67ed1dc9'

class Proof(unittest.TestCase):
    def test_original_cartridge_unchanged(self):
        self.assertEqual(hashlib.sha256(ORIGINAL.read_bytes()).hexdigest(),ORIGINAL_SHA)
        with zipfile.ZipFile(ORIGINAL) as z:
            self.assertEqual(len(z.namelist()),102)
            self.assertIsNone(z.testzip())
            self.assertNotIn('TOOL006_LOCAL_DISPOSABLE/ANTFARM_CARTRIDGE/crew_tool_link_local.py',z.namelist())
    def test_actual_process_and_two_way_tool_replies(self):
        r=json.loads(RECEIPT.read_text())
        self.assertEqual(r['real_os_processes'],2)
        self.assertEqual(len(set(r['process_ids'].values())),2)
        self.assertEqual(r['worker_messages'],8)
        self.assertEqual(r['peer_tool_calls'],2)
        tools=[m for m in r['messages'] if m['request_op']=='EXEC_TOOL']
        self.assertEqual({m['to'] for m in tools},{'SOURCE_CHECK','QA_CHALLENGE'})
        self.assertEqual({m['reply']['tool'] for m in tools if m['reply_type']=='TOOL_RESULT'}, {'source_report'})
        self.assertEqual(r['actual_independent_ai_agents'],0)
        self.assertEqual(r['external_services'],0)
        self.assertEqual(r['rdc_calls'],0)
    def test_real_plan_is_hold_on_stale_relay(self):
        r=json.loads(RECEIPT.read_text())
        self.assertEqual(r['final_plan'],'HOLD__OBTAIN_FRESH_AUTHENTICATED_DELIVERY_PROOF')
        self.assertTrue(r['unverified_delivery'])
    def test_plan_not_hardwired_hold_for_valid_hypothetical_receipt(self):
        facts={'source_sha256':'a'*64,'version_code':2,'scope':'SOURCE_ONLY_VERIFIED'}
        audit={'source_sha256':'a'*64,'fresh_delivery_proof':True,'delivered_version_code':2,'native_apk_receipt':None}
        self.assertEqual(c.decide(facts,audit),'NEXT__QUALIFIED_LIL_BAKER_NATIVE_TEST_BAKE')
        audit['delivered_version_code']=1
        self.assertEqual(c.decide(facts,audit),'HOLD__REPAIR_MATCHED_SOURCE_DELIVERY')
        audit['delivered_version_code']=2;audit['native_apk_receipt']='unverified'
        self.assertEqual(c.decide(facts,audit),'HOLD__NATIVE_RECEIPT_REQUIRES_SEPARATE_QA')
    def test_wrong_source_sha_refused(self):
        with self.assertRaises(c.Hold):
            c.decide({'source_sha256':'a','version_code':2,'scope':'SOURCE_ONLY_VERIFIED'},
                     {'source_sha256':'b','fresh_delivery_proof':True,'delivered_version_code':2})
    def test_wrong_qa_tool_call_refused(self):
        with self.assertRaises(c.Hold):c.handle('QA_CHALLENGE',{'op':'EXEC_TOOL','tool':'deploy_to_phone'})
    def test_qa_refuses_unpinned_peer_facts(self):
        with self.assertRaises(c.Hold):
            c.handle('QA_CHALLENGE',{'op':'EXEC_TOOL','tool':'audit_delivery',
                            'payload':{'facts':{'source_sha256':'0'*64,'version_code':2}}})

if __name__=='__main__':unittest.main()
