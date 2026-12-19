import importlib
import sys
import unittest
from unittest.mock import patch
sys.path.insert(0, '/mnt/data')
import GPOS_shared_dispatch_lab01 as d

class Routing(unittest.TestCase):
    def test_four_mission_sources_are_separate(self):
        sources={k:tuple(d.route(k)['source_ids']) for k in ('universe','pitstop','ndt','fairy')}
        self.assertEqual(len(set(sources.values())),4)

    def test_full_live_roster_is_not_claimed(self):
        for k in d.ALLOWED_MISSIONS:
            self.assertFalse(d.route(k)['current_full_barrel_proven'])

    def test_every_candidate_unfired_on_preview(self):
        for k in d.ALLOWED_MISSIONS:
            self.assertTrue(all(a['stage']=='SELECTED_NOT_EXECUTED' for a in d.route(k)['methods']))

    def test_unsupported_mission_rejected(self):
        with self.assertRaisesRegex(d.Hold,'UNKNOWN_MISSION'):d.route('froggy')

    def test_no_real_agents_or_fairy_claimed(self):
        for k in d.ALLOWED_MISSIONS:
            x=d.route(k)
            self.assertEqual((x['named_autonomous_agent_calls'],x['actual_fairy_worker_calls']),(0,0))

    def test_owner_hold_remains(self):
        for k in d.ALLOWED_MISSIONS:
            x=d.route(k)
            self.assertEqual((x['final_decision'],x['owner_gate']),('HOLD_UNPROVEN_ACTION','HOLD'))

    def test_no_background_learning_writes(self):
        for k in d.ALLOWED_MISSIONS:
            x=d.route(k)
            self.assertEqual((x['model_calls'],x['memory_writes'],x['install_or_release_actions']),(0,0,0))

    def test_no_unqualified_execution_for_other_jobs(self):
        for k in ('pitstop','ndt','fairy'):
            x=d.route(k,execute=True)
            self.assertEqual(x['execution_status'],'HOLD_NO_QUALIFIED_EXECUTOR_FOR_MISSION')

    def test_tampered_selection_status_rejected(self):
        orig=d.selection.select
        def forged(k,task):
            a=orig(k,task)
            a['selected_methods'][0]['selection_status']='FAKE_FIRED'
            return a
        with patch.object(d.selection,'select',side_effect=forged):
            with self.assertRaisesRegex(d.Hold,'UNEXPECTED_SELECTION_STATUS'):d.route('universe')

    def test_librarian_selection_mismatch_rejected(self):
        orig=d.librarian.choose
        def forged(k,task):
            x=orig(k,task)
            x['selected_source_ids']=['WRONG_SCOPE']
            return x
        with patch.object(d.librarian,'choose',side_effect=forged):
            with self.assertRaisesRegex(d.Hold,'LIBRARIAN_DOCUMENT_IDS_MISMATCH'):d.route('ndt')

    def test_forged_mario_evidence_rejected(self):
        with patch.object(d.mario,'dispatch_mario',return_value={'state':'FAKE_FIRED'}):
            # Registry keeps function reference from original and must be patched at adapter itself.
            saved=d.CAPABILITIES['TRACE_EXISTING_LOCAL_DEPENDENCY_AND_ANTFARM_ROUTE']['adapter']
            try:
                d.CAPABILITIES['TRACE_EXISTING_LOCAL_DEPENDENCY_AND_ANTFARM_ROUTE']['adapter']=lambda *args:{'state':'FAKE_FIRED'}
                with self.assertRaisesRegex(d.Hold,'METHOD_RESULT_NOT_VERIFIED'):d.route('universe',execute=True)
            finally:d.CAPABILITIES['TRACE_EXISTING_LOCAL_DEPENDENCY_AND_ANTFARM_ROUTE']['adapter']=saved

    def test_mario_worker_actual_execution(self):
        x=d.route('universe',execute=True)
        self.assertEqual(x['execution_status'],'BOUNDED_METHOD_EXECUTION_VERIFIED')
        self.assertEqual(x['method_result']['antfarm_messages'],4)
        self.assertEqual(x['method_result']['verified_chain_files'],6)
        self.assertEqual(sum(a['stage']=='EXECUTED_AND_INDEPENDENTLY_EVIDENCE_CHECKED' for a in x['methods']),1)
        self.assertEqual(x['final_decision'],'HOLD_UNPROVEN_ACTION')

if __name__=='__main__':unittest.main(verbosity=2)
