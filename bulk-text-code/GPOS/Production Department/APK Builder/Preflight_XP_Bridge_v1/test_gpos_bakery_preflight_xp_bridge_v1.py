import json
import hashlib
import tempfile
import unittest
from pathlib import Path
from copy import deepcopy
from gpos_bakery_preflight_xp_bridge_v1 import evaluate, PreflightHold, verify

HOME = Path(__file__).resolve().parent
BASE = json.loads((HOME/'sample_micrathene_owl_v03_card.json').read_text())
LEDGER = json.loads((HOME/'prior_receipts_lab06_reference.json').read_text())

class Check(unittest.TestCase):
    def test_existing_owl_preflight_holds_release(self):
        res = evaluate(BASE, LEDGER, HOME)
        self.assertEqual(res['preflight'],'HOLD')
        self.assertEqual([x['result'] for x in res['crew_checks']].count('PASS'),2)
        self.assertEqual(res['new_xp_issued'],0)
        self.assertEqual(res['historical_earned_receipts_count'],8)
        self.assertFalse(res['cumulative_global_xp_claimed'])
    def test_bad_target_rejected(self):
        for t in ('RELEASE','ARCHIVE','INSTALL','DELETE','CLEAN',None):
            with self.subTest(t=t):
                c=deepcopy(BASE); c['target']=t
                with self.assertRaises(PreflightHold):evaluate(c,LEDGER,HOME)
    def test_test_target_stays_test(self):
        c=deepcopy(BASE);c['target']='TEST'
        self.assertTrue(evaluate(c,LEDGER,HOME)['no_release'])
    def test_bad_evidence_sha_holds(self):
        c=deepcopy(BASE);c['preflight_lanes'][0]['proof']['sha256']='0'*64
        self.assertIn('HOLD_DIGEST_MISMATCH',[x['result'] for x in evaluate(c,LEDGER,HOME)['crew_checks']])
    def test_missing_crewmember_does_not_fire(self):
        c=deepcopy(BASE);c['preflight_lanes']=[]
        self.assertEqual(evaluate(c,LEDGER,HOME)['preflight'],'HOLD')
    def test_wrong_ledger_pin_rejects(self):
        l=deepcopy(LEDGER);l['source_sha256']='f'*64
        with self.assertRaisesRegex(PreflightHold,'PRIOR_XP_SOURCE_NOT_VERIFIED'):evaluate(BASE,l,HOME)
    def test_duplicates_in_ledger_rejected(self):
        l=deepcopy(LEDGER);l['earned_receipts'].append(deepcopy(l['earned_receipts'][0]))
        with self.assertRaisesRegex(PreflightHold,'DUPLICATE'):evaluate(BASE,l,HOME)
    def test_previous_award_is_not_reminted(self):
        prior=LEDGER['earned_receipts'][0]
        c=deepcopy(BASE);c['job_id']=prior['job_id']
        c['xp_candidates']=[{'seat':prior['seat'],'method_key':prior['method_key'],'effect':'same historical method',
          'proof':{'path':'GPOS_LAB06_CHEF_SUPERVISOR_FINAL_2026-10-24.md','sha256':prior['sha256']},
          'independent_proof':{'path':LEDGER['source'],'sha256':LEDGER['source_sha256']},'real_job_success':True}]
        r=evaluate(c,LEDGER,HOME)
        self.assertEqual(r['xp_review'][0]['result'],'ALREADY_EARNED_PREVIOUS_RECEIPT')
        self.assertEqual(r['new_xp_issued'],0)
    def test_new_candidate_only_eligible_never_minted(self):
        c=deepcopy(BASE);c['xp_candidates']=[{'seat':'Evidence Auditor','method_key':'new-independent-cross-proof',
          'effect':'Verified distinct report','proof':BASE['preflight_lanes'][0]['proof'],
          'independent_proof':BASE['preflight_lanes'][1]['proof'],'real_job_success':True}]
        r=evaluate(c,LEDGER,HOME)
        self.assertEqual(r['xp_review'][0]['result'],'ELIGIBLE_FOR_INDEPENDENT_XP_REVIEW')
        self.assertEqual(r['new_xp_issued'],0)
    def test_repeat_candidate_prevents_farming(self):
        c=deepcopy(BASE);cand={'seat':'Evidence Auditor','method_key':'same-method','effect':'Same proof',
          'proof':BASE['preflight_lanes'][0]['proof'],'independent_proof':BASE['preflight_lanes'][1]['proof'],'real_job_success':True}
        c['xp_candidates']=[cand,deepcopy(cand)]
        self.assertEqual(evaluate(c,LEDGER,HOME)['xp_review'][1]['result'],'HOLD_DUPLICATE_IN_SAME_JOB')
    def test_no_attendance_xp(self):
        c=deepcopy(BASE);c['xp_candidates']=[{'seat':'Observer','method_key':'just-present','real_job_success':True}]
        self.assertEqual(evaluate(c,LEDGER,HOME)['xp_review'][0]['xp'],0)
        self.assertIn('HOLD',evaluate(c,LEDGER,HOME)['xp_review'][0]['result'])
    def test_missing_independent_proof(self):
        c=deepcopy(BASE);c['xp_candidates']=[{'seat':'Gecko','method_key':'texture-inspector','effect':'Checked seam',
          'proof':BASE['preflight_lanes'][0]['proof'],
          'independent_proof':{'path':'missing_witness.json','sha256':'b'*64},'real_job_success':True}]
        self.assertEqual(evaluate(c,LEDGER,HOME)['xp_review'][0]['result'],'HOLD_UNVERIFIED_PROOF_OR_WITNESS')
    def test_path_traversal(self):
        self.assertEqual(verify(HOME,{'path':'../secrets.txt','sha256':'0'*64}),'HOLD_PATH_TRAVERSAL')
    def test_absolute_path(self):
        self.assertEqual(verify(HOME,{'path':'/etc/passwd','sha256':'0'*64}),'HOLD_BAD_RELATIVE_PATH')
    def test_symlink_rejected(self):
        with tempfile.TemporaryDirectory(dir=HOME) as d:
            root=Path(d);(root/'real').write_text('ok');(root/'alias').symlink_to(root/'real')
            self.assertEqual(verify(root,{'path':'alias','sha256':hashlib.sha256(b'ok').hexdigest()}),'HOLD_SYMLINK')
    def test_readonly_source_hash_unchanged(self):
        f=HOME/'GPOS_LAB06_XP_CATCHUP_RECEIPT_2026-10-25.md'
        old=hashlib.sha256(f.read_bytes()).hexdigest()
        evaluate(BASE,LEDGER,HOME)
        self.assertEqual(old,hashlib.sha256(f.read_bytes()).hexdigest())

if __name__=='__main__':unittest.main(verbosity=2)
