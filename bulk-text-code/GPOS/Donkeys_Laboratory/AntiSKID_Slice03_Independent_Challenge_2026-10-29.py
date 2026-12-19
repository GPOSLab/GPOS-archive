#!/usr/bin/env python3
"""Independent bounded tester of the SURGICAL Slice03 verifier, real child outputs.
Reads actual LAB06 results. No new worker calls, no ChatGPT hooks, no network.
The sole byte-tamper on disposable output is restored in a finally block.
"""
import copy,hashlib,json,pathlib,zipfile,sys
import gpos_tool006_frontdoor_slice03 as f
ROOT=pathlib.Path(__file__).resolve().parent
PARENT=ROOT/'GPOS_TOOL006_SLICE02_ACTUAL_RECEIPT.json'
original_bytes=PARENT.read_bytes()
parent=json.loads(original_bytes)
expected='SOURCE_TO_LOCAL_DELIVERY'
assert f.anti_skid_effect_check(copy.deepcopy(parent),expected_intent=expected)['verified_material_effects']==4
cases={
 'wrong_project_intent':lambda x:x.update(resolved_intent='SIGN_KEYGEN_APK'),
 'wrong_scope':lambda x:x.update(scope='PRODUCTION_SIGN'),
 'fake_chat_hook':lambda x:x.update(global_chat_command_hook_proven=True),
 'fake_no_mutation':lambda x:x.update(gpos_production_current_mutated=True),
 'stale_schema':lambda x:x.update(schema='gpos-tool006/connection-slice01'),
 'wrong_route':lambda x:x.update(selected_existing_commands=['PRESERVE']),
 'named_not_fired':lambda x:x['job_receipts'][0].update(state='FIRED_WITHOUT_EVIDENCE'),
 'wrong_supervisor':lambda x:x['job_receipts'][0].update(target_supervisor='Engineering'),
 'broken_parent_handoff':lambda x:next(v for v in x['job_receipts'] if v['job_id']=='LS02_QA_001').update(parent_job_id='WRONG'),
 'fake_worker':lambda x:next(v for v in x['job_receipts'] if v['job_id']=='LS02_DELIVERY_001').update(worker='auto-release'),
 'missing_receipt':lambda x:x['job_receipts'].pop(),
 'duplicate_receipt':lambda x:x['job_receipts'].append(copy.deepcopy(x['job_receipts'][0])),
 'fake_file_hash':lambda x:next(v for v in x['job_receipts'] if v['job_id']=='LS02_ARCHIVE_001').update(evidence_sha256='0'*64),
 'fabricated_success_count':lambda x:x.update(real_worker_successes=500),
 'fake_source_crossref':lambda x:x.update(source_zip_sha256='f'*64),
 'fake_delivery_crossref':lambda x:x.update(delivered_archive_sha256='f'*64),
 'missing_safety_hold':lambda x:next(v for v in x['job_receipts'] if v['job_id']=='LS02_QA_NEGATIVE').update(state='FIRED'),
 'faked_resolution':lambda x:next(v for v in x['job_receipts'] if v['job_id']=='LS02_SUPPORT_001')['response'].update(status='RESOLVED'),
 'fake_no_incident':lambda x:x.update(qa_incident_unresolved=False),
 'false_role_listing':lambda x:x.update(selected_actual_worker_methods=['source','evidence','archive','delivery']),
 'unsafe_evidence_path':lambda x:next(v for v in x['job_receipts'] if v['job_id']=='LS02_SOURCE_001').update(evidence_path='../../outside'),
}
receipts=[]
for label,mutate in cases.items():
 x=copy.deepcopy(parent);mutate(x)
 try:f.anti_skid_effect_check(x,expected_intent=expected)
 except f.Hold as e:
  assert str(e).startswith('HOLD_ANTISKID_'),(label,e)
  receipts.append({'case':label,'result':'REJECTED','reason':str(e)})
 else:raise AssertionError('UNSAFE RESULT ACCEPTED '+label)
# Prove actual file byte postcondition, instead of trusting the receipt's claimed hash.
path=ROOT/'SLICE02_CHILD'/'delivered'/'archive.zip';orig=path.read_bytes()
try:
 path.write_bytes(orig+b'TAMPER')
 try:f.anti_skid_effect_check(copy.deepcopy(parent),expected_intent=expected)
 except f.Hold as e:
  assert str(e)=='HOLD_ANTISKID_BAD_EFFECT_HASH_DELIVERY',str(e)
  receipts.append({'case':'actual_disposable_file_tamper','result':'REJECTED','reason':str(e)})
 else:raise AssertionError('PHYSICAL TAMPER ACCEPTED')
finally:path.write_bytes(orig)
assert hashlib.sha256(path.read_bytes()).hexdigest()==hashlib.sha256(orig).hexdigest()
assert PARENT.read_bytes()==original_bytes
# Check archive/payload witness independently of f.anti_skid_effect_check.
with zipfile.ZipFile(ROOT/'SLICE02_CHILD'/'delivered'/'archive.zip') as z:
 assert z.testzip() is None
 assert hashlib.sha256(z.read('payload')).hexdigest()==parent['source_zip_sha256']
assert hashlib.sha256(orig).hexdigest()==parent['delivered_archive_sha256']
# Original learning remains pending in candidate local copied DB (new observations only).
import sqlite3
with sqlite3.connect(ROOT/'SLICE03_LEARNING'/'learning.db') as db:
 counts={t:db.execute('select count(*) from '+t).fetchone()[0] for t in ['observations','lessons','pattern_trials','experiences']}
assert counts['lessons']==counts['pattern_trials']==counts['experiences']==0,counts
original_archive=ROOT.parent/'GPOS_TOOL006_Interconnection_Slice03_2026-10-25.zip'
with zipfile.ZipFile(original_archive) as z:
 assert z.testzip() is None
 src=z.read('gpos_tool006_frontdoor_slice03.py')
 assert hashlib.sha256(src).hexdigest()=='dd5ed1ed393450eb04a793835e46ea9d03948159fd9d4adf527bc60b063833e6'
result={'schema':'gpos.antis_kid.slice03_independent_challenge/1',
 'real_negative_worker_job_counts':{'successes':parent['real_worker_successes'],'expected_qa_hold':parent['real_worker_expected_faults']},
 'baseline_real_effects':4,'tested_adversarial_cases':len(receipts),
 'all_rejected':True,'cases':receipts,'original_source_sha256':hashlib.sha256(src).hexdigest(),
 'learning_db_copied_counts_after_two_real_local_runs':counts,
 'original_package_sha256':hashlib.sha256(original_archive.read_bytes()).hexdigest(),
 'note':'local copied original machinery; not installed automatic dispatch'}
(ROOT.parent/'AntiSKID_Slice03_Independent_Challenge_2026-10-29.json').write_text(json.dumps(result,sort_keys=True,indent=2)+'\n')
print('ANTISKID_INDEPENDENT_CHALLENGE_PASS',len(receipts),'MUTATIONS, REAL ARCHIVE WITNESS PASS, ZERO LEARNED LESSON PROMOTIONS')
