"""Bounded AntiSKID local front-door qualification, using existing TOOL006/LAB06 machinery.
Only tests changed pre-WORK seam; no repeat of historical 22 postcondition mutations.
"""
from __future__ import annotations
import os,sys,json,hashlib,copy,subprocess
from pathlib import Path
BASE=Path(__file__).resolve().parent
ROOT=BASE/'disposable_slice03'
sys.path.insert(0,str(ROOT))
import gpos_tool006_frontdoor_slice03 as fd

def digest(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def prewrite_fingerprint():
    watched=['SLICE02_CHILD','SLICE03_LEARNING','GPOS_TOOL006_SLICE02_ACTUAL_RECEIPT.json','GPOS_TOOL006_SLICE03_ACTUAL_RECEIPT.json']
    return {name:(ROOT/name).exists() for name in watched}

local_bad=[]
valid={'text':'Use the existing tools to prepare a local source handoff',
       'mission_key':'ANTISKID_LOCAL_SCOPE_20261029','workstream':'AntiSKID'}

def expected_hold(name,kwargs,contains):
    pre=prewrite_fingerprint()
    try:fd.run(**kwargs)
    except fd.Hold as e:
        msg=str(e)
        if contains not in msg:raise AssertionError(f'{name}: expected {contains}, got {msg}')
        assert prewrite_fingerprint()==pre,(name,'changed filesystem before HOLD')
        local_bad.append({'case':name,'result':msg,'no_work_or_learning_written':True})
    else:raise AssertionError(f'{name} unexpectedly admitted')

expected_hold('unidentified_workstream',{**valid,'workstream':None},'HOLD_ANTISKID_WRONG_WORKSTREAM')
expected_hold('other_chat_KeyGen',{**valid,'workstream':'KeyGen'},'HOLD_ANTISKID_WRONG_WORKSTREAM')
expected_hold('wrong_scope_prefix',{**valid,'mission_key':'KEYGEN_LOCAL_SCOPE_20261029'},'HOLD_ANTISKID_WRONG_MISSION_KEY')
expected_hold('unauthorized_actor',{**valid,'actor':'ASSISTANT'},'HOLD_UNAUTHORIZED_ACTOR_OR_SCOPE')
expected_hold('implied_chatwide_activation',{**valid,'text':'Activate AntiSKID in all chats'},'HOLD_UNSUPPORTED_OR_AMBIGUOUS_INTENT')
card=fd.SCOPE_REF
previous=card.read_bytes()
try:
    card.write_bytes(previous+b'\n')
    expected_hold('tampered_authority_snapshot',valid,'HOLD_ANTISKID_SCOPE_CARD_INTEGRITY')
finally:card.write_bytes(previous)
# Integrity of snapshot itself with card intact is a separately detected case.
snapshot=fd.SCOPE_REF.parent/'GPOS_CREW_RUNTIME_LOCK_CURRENT.md'
previous_snapshot=snapshot.read_bytes()
try:
    snapshot.write_bytes(previous_snapshot+b'\n')
    expected_hold('changed_pinned_current_snapshot',valid,'HOLD_ANTISKID_CURRENT_REFERENCE_CHANGED')
finally:snapshot.write_bytes(previous_snapshot)
assert prewrite_fingerprint()=={x:False for x in prewrite_fingerprint()}, 'preworker mutations'
result=fd.run(**valid)
assert result['antis_kid_prework_scope']['decision']=='PASS_PINNED_LOCAL_SCOPE_ONLY'
assert result['antis_kid_prework_scope']['project_ownership']=='DECLARED_BY_LOCAL_CALLER_NOT_AUTHENTICATED'
assert result['antis_kid_effect_check']['state']=='PASS_VERIFIED_LOCAL_EFFECTS'
assert result['worker_successes']==4 and result['worker_expected_refusals']==0
assert result['native_chat_message_hook'] is False
assert result['antis_kid_prework_scope']['native_chat_trigger_proven'] is False
child=ROOT/'SLICE02_CHILD'
assert digest(child/'out/archive.zip')==digest(child/'delivered/archive.zip')
assert result['db_after']['lessons']==result['db_before']['lessons']==0
assert result['db_after']['pattern_trials']==result['db_before']['pattern_trials']==0
final={
 'schema':'gpos.antis_kid.tool006.explicit_entrypoint_prework_trial/1',
 'original_slice03_zip_sha256':digest(BASE/'PROTECTED_SOURCE_REFERENCE.zip'),
 'previous_postcondition_candidate_sha256':'b500062188982a408f8a00b2af0941c4fd3a0c4554a5a14a9218a57b2673fe7b',
 'qualified_frontdoor_sha256':digest(fd.__file__),
 'scope_card_sha256':digest(fd.SCOPE_REF),
 'tests_prework_rejected':local_bad,
 'tests_prework_count':len(local_bad),
 'normal_worker_succeeded':True,'real_worker_successes':4,
 'real_worker_expected_failures':0,
 'real_worker_receipt_sha256':digest(fd.s2.RECEIPT),
 'local_entrypoint_receipt_sha256':digest(fd.RECEIPT),
 'local_delivered_archive_sha256':digest(child/'delivered/archive.zip'),
 'worker_effects':result['antis_kid_effect_check']['state'],
 'project_owner_identity':'NOT_AUTHENTICATED; caller-declared workstream only',
 'lesson_candidate_promotion':'NONE',
 'native_chat_wide_hook':'UNAVAILABLE_NOT_TESTED',
 'owner_and_production_gates':'PRESERVED',
 'next_step':'Use genuine authorized project-origin metadata when an existing callable host front door exposes it; no global injection',
}
(BASE/'AntiSKID_Explicit_Entry_Prework_Receipt_2026-10-29.json').write_text(json.dumps(final,indent=2,sort_keys=True)+'\n')
print('PASS',len(local_bad),'prework denials, one live existing LAB06 4-worker route and original v0.5 observation')
print('SCOPED_FRONTDOOR_SHA',digest(fd.__file__))
print('REAL_LOCAL_RECEIPT_SHA',digest(fd.RECEIPT))
