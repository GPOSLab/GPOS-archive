#!/usr/bin/env python3
"""GPOS TOOL006 Slice03 — EXPLICIT owned CLI front door, reusing originals.

No native chat hook, resident server, automatic cross-chat access or release authority.
Original Chat Catcher is a LEARNING OBSERVATION TOOL; it is not a permission source.
The only execution path is the existing bounded Slice02 adapter and LAB06 worker.
"""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path
import sqlite3
import sys
import re

ROOT = Path(__file__).resolve().parent
CATCHER_ROOT = ROOT/'original_components'/'GPOS_CHAT_CATCHER_v0.2'
RUNTIME_ROOT = ROOT/'original_components'/'GPOS_Learning_Runtime_v0.5'
sys.path.insert(0,str(CATCHER_ROOT))
import gpos_chat_catcher as catcher
import gpos_tool006_link_slice02 as s2

SCHEMA = 'gpos-tool006/slice03-explicit-front-door'
DB = ROOT/'SLICE03_LEARNING'/'learning.db'
RECEIPT = ROOT/'GPOS_TOOL006_SLICE03_ACTUAL_RECEIPT.json'
ALIAS = {
    'prepare a local source handoff': 'prepare a local source handoff',
    'pack the source and verify it locally': 'pack the source and verify it locally',
    'prepare a local source package': 'prepare a local source package',
    'use the existing tools to prepare a local source handoff': 'prepare a local source handoff',
    'please prepare a local source handoff': 'prepare a local source handoff',
}
class Hold(ValueError):pass

def sha(b:bytes)->str:return hashlib.sha256(b).hexdigest()

def admit(text:str, *, actor='OWNER', authority='OFFLINE_DISPOSABLE_LAB_ONLY')->str:
    # Runtime admission independent of Chat Catcher classification/learning records.
    if actor != 'OWNER' or authority != 'OFFLINE_DISPOSABLE_LAB_ONLY':
        raise Hold('HOLD_UNAUTHORIZED_ACTOR_OR_SCOPE')
    if not isinstance(text,str) or len(text)>220:
        raise Hold('HOLD_INVALID_INSTRUCTION')
    if catcher.contains_secret(text):
        raise Hold('HOLD_SECRET_INSTRUCTION')
    norm=' '.join(text.casefold().strip().split())
    if norm not in ALIAS:
        raise Hold('HOLD_UNSUPPORTED_OR_AMBIGUOUS_INTENT')
    canonical=ALIAS[norm]
    # Run the original already-qualified Slice02 strict intent classifier BEFORE changes.
    try:s2.decode_owner_intent(canonical)
    except ValueError as e:raise Hold(str(e)) from e
    return canonical

def observable(candidate, mission_key:str):
    if candidate is None:return {'state':'SKIPPED_NOT_MATERIAL','observation_id':None}
    once=catcher.handoff_direct(candidate,RUNTIME_ROOT,DB)
    repeat=catcher.handoff_direct(candidate,RUNTIME_ROOT,DB)
    if once.get('duplicate') or not repeat.get('duplicate') or once.get('observation_id')!=repeat.get('observation_id'):
        raise AssertionError('original Learning v0.5 replay did not dedupe as expected')
    return {'state':'OBSERVED_BY_ORIGINAL_CATCHER_AND_V05','observation_id':once['observation_id'],
            'first_insert_duplicate':once['duplicate'],'repeat_duplicate':repeat['duplicate'],
            'catcher_signals':[x['signal'] for x in candidate.catcher_signals],
            'not_execution_authority':True}

def db_counts():
    if not DB.exists(): return {'observations':0,'lessons':0,'pattern_trials':0,'experiences':0}
    with sqlite3.connect(DB) as c:
        return {table:c.execute('SELECT COUNT(*) FROM '+table).fetchone()[0]
                for table in ['observations','lessons','pattern_trials','experiences']}

def anti_skid_effect_check(worker:dict, *, expected_intent:str)->dict:
    """AntiSKID: verify actual existing TOOL006->LAB06 worker effects, not role narration.

    This is a postcondition verifier inside the existing explicit local CLI, NOT a
    dispatcher, external authorizer or per-chat hook. Reads already-created child
    outputs; no secrets, cloud calls, new worker calls or source overwrites.
    """
    def demand(ok, why):
        if not ok: raise Hold('HOLD_ANTISKID_'+why)
    demand(worker.get('schema') == 'gpos-tool006/connection-slice02','WRONG_SOURCE')
    demand(worker.get('scope') == 'OFFLINE_DISPOSABLE_LAB_ONLY','WRONG_SCOPE')
    demand(worker.get('resolved_intent') == expected_intent == 'SOURCE_TO_LOCAL_DELIVERY','WRONG_MISSION')
    demand(worker.get('global_chat_command_hook_proven') is False,'FAKE_CHAT_HOOK')
    demand(worker.get('gpos_production_current_mutated') is False,'UNAUTHORIZED_MUTATION')
    demand(worker.get('original_source_unchanged') is True,'SOURCE_UNPROVEN')
    demand(worker.get('selected_existing_commands') == list(s2.CONTRACT),'WRONG_ROUTE')
    chain=[('LS02_SOURCE_001','SOURCE SNAPSHOT','source','Production','VERTICAL',None),
           ('LS02_QA_001','VERIFY SOURCE','evidence','QA','HORIZONTAL','LS02_SOURCE_001'),
           ('LS02_ARCHIVE_001','PRESERVE','archive','Preservation','HORIZONTAL','LS02_QA_001'),
           ('LS02_DELIVERY_001','DELIVER LOCAL','delivery','Deployment','HORIZONTAL','LS02_ARCHIVE_001')]
    faults=bool(worker.get('qa_fault_exercised'))
    extra={'LS02_QA_NEGATIVE','LS02_SUPPORT_001'} if faults else set()
    records=worker.get('job_receipts')
    demand(isinstance(records,list),'MISSING_RECEIPTS')
    by_id={r.get('job_id'):r for r in records if isinstance(r,dict)}
    demand(len(records)==len(by_id)==len(chain)+len(extra),'DUPLICATE_OR_MISSING_RECEIPT')
    demand(set(by_id)=={x[0] for x in chain}|extra,'UNEXPECTED_WORKER')
    demand(worker.get('real_worker_successes')==4+int(faults),'UNSUPPORTED_SUCCESS_COUNT')
    demand(worker.get('real_worker_expected_faults')==int(faults),'UNSUPPORTED_FAILURE_COUNT')
    demand(worker.get('qa_incident_unresolved') is faults,'INCIDENT_MISMATCH')
    if faults:
        bad=by_id['LS02_QA_NEGATIVE']; support=by_id['LS02_SUPPORT_001']
        demand(bad.get('state')=='HOLD' and bad.get('worker')=='evidence' and
               bad.get('parent_job_id')=='LS02_SOURCE_001' and
               bad.get('failure_class')=='INPUT_HASH_MISMATCH','FALSE_NEGATIVE_QA_SUCCESS')
        demand(support.get('state')=='FIRED' and support.get('worker')=='mayya-support' and
               support.get('parent_job_id')=='LS02_QA_NEGATIVE' and
               support.get('response',{}).get('status')=='UNRESOLVED_SUPPORT_HANDOFF','FAKE_SUPPORT_RESOLUTION')
    base=s2.CHILD.resolve(strict=True)
    for ident,command,role,supervisor,direction,parent in chain:
        rec=by_id[ident]
        demand(all(rec.get(k)==v for k,v in [('command',command),('worker',role),
               ('target_supervisor',supervisor),('direction',direction),
               ('parent_job_id',parent),('state','FIRED'),('api_http',200)]),
               'NARRATED_ONLY_'+role.upper())
        rel=rec.get('evidence_path')
        demand(isinstance(rel,str) and not rel.startswith('/') and '..' not in Path(rel).parts,
               'UNSAFE_EVIDENCE_PATH_'+role.upper())
        path=(base/rel).resolve()
        demand(path.is_relative_to(base) and path.is_file() and not (base/rel).is_symlink(),
               'MISSING_EFFECT_'+role.upper())
        demand(sha(path.read_bytes())==rec.get('evidence_sha256'),
               'BAD_EFFECT_HASH_'+role.upper())
    a,b,c,d=[by_id[x[0]] for x in chain]
    src=worker.get('source_zip_sha256'); dst=worker.get('delivered_archive_sha256')
    demand(isinstance(src,str) and len(src)==64 and isinstance(dst,str) and len(dst)==64,
           'MISSING_SHA_IDENTITY')
    demand(a['evidence_sha256']==b['response'].get('sha256')==c['response'].get('payload_sha256')==src,
           'BROKEN_SOURCE_CROSSREF')
    demand(c['evidence_sha256']==d['evidence_sha256']==d['response'].get('sha256')==dst,
           'BROKEN_DELIVERY_CROSSREF')
    demand(d['response'].get('scope')=='lab-local-only' and
           d['response'].get('overwrite') is False and
           d['evidence_path']=='delivered/archive.zip','WRONG_DESTINATION')
    demand(worker.get('selected_actual_worker_methods')==[r.get('worker') for r in records],
           'ROLE_LIST_VS_RECEIPTS_MISMATCH')
    return {'state':'PASS_VERIFIED_LOCAL_EFFECTS','source':'EXISTING_SLICE02_LAB06_REAL_WORKER',
            'verified_material_effects':4,'negative_qa_incident_remains_open':faults,
            'scope':'OFFLINE_DISPOSABLE_LAB_ONLY','chat_wide_automatic_activation':False,
            'lesson_candidates':[5,6,3,4,1], 'lesson_approval_claim':False,
            'receipt_postcondition':'WORKER_IDENTITY_PARENT_CHAIN_AND_ACTUAL_FILE_SHA256'}

def run(text:str,*,mission_key='SLICE03_EXPLICIT_LOCAL_001',inject_qa_fault=False,actor='OWNER',authority='OFFLINE_DISPOSABLE_LAB_ONLY'):
    canonical=admit(text,actor=actor,authority=authority) # required BEFORE writes/worker
    if not re.fullmatch(r'[A-Z0-9_]{8,72}',mission_key):raise Hold('HOLD_INVALID_MISSION_ID')
    # This is an explicit human-supplied GPOS-controlled entrypoint, NOT native ChatGPT intake.
    before=db_counts()
    worker=s2.run_mission(canonical,simulate_qa_fault=inject_qa_fault)
    effects=anti_skid_effect_check(worker,expected_intent=s2.decode_owner_intent(canonical))
    owner_candidate=catcher.capture(text,actor='OWNER',mission_key=mission_key,
                      project_name='GPOS TOOL006 Interconnection Slice03',
                      mission_type='local_connection_qualification',source='explicit-gpos-cli-owner-text',
                      source_refs='GPOS_TOOL006_SLICE02_ACTUAL_RECEIPT.json')
    owner_record=observable(owner_candidate,mission_key)
    qa_record={'state':'NOT_APPLICABLE'}
    if inject_qa_fault:
        bad=next(x for x in worker['job_receipts'] if x['state']=='HOLD')
        msg=('Synthetic SHA verification failed in the local GPOS interconnection lab. '
             'Original Source ZIP was not corrupted. QA incident '+bad['job_id']+
             ' remained unresolved and was handed to Support Fairy.')
        qa_candidate=catcher.capture(msg,actor='ASSISTANT',mission_key=mission_key,
                         project_name='GPOS TOOL006 Interconnection Slice03',
                         mission_type='local_connection_qualification',
                         source='gpos-lab-verified-negative-qa',
                         source_refs='GPOS_TOOL006_SLICE02_ACTUAL_RECEIPT.json:'+bad['job_id'])
        if qa_candidate is None:raise AssertionError('expected material QA evidence not classified')
        qa_record=observable(qa_candidate,mission_key)
    after=db_counts()
    result={
        'schema':SCHEMA,'mission_key':mission_key,'owner_text':text,'canonical_slice02_intent':canonical,
        'entrypoint':'EXPLICIT_LOCAL_CLI_ONLY','source':'original-catcher-v0.2 + original-learning-v0.5 + existing TOOL006 slice02 / LAB06',
        'native_chat_message_hook':False,'unattended_dispatch':False,
        'learning_signal_grants_execution':False,'scope':'OFFLINE_DISPOSABLE_LAB_ONLY',
        'worker_successes':worker['real_worker_successes'],'worker_expected_refusals':worker['real_worker_expected_faults'],
        'antis_kid_effect_check':effects,
        'parent_worker_receipt_sha256':sha(s2.RECEIPT.read_bytes()),
        'owner_learning':owner_record,'negative_qa_learning':qa_record,
        'db_before':before,'db_after':after,
        'original_catcher_zip_sha256':sha((ROOT/'original_components'/'original_chat_catcher_v0.2.zip').read_bytes()),
        'original_learning_zip_sha256':sha((ROOT/'original_components'/'original_runtime_v0.5.zip').read_bytes()),
        'real_native_lab06_binary_sha256':sha(s2.link.BIN.read_bytes()),
        'protected_projects_touched':False,'actual_original_source_code_edited':False,
        'decision':'VERIFIED_EXPLICIT_LOCAL_ENTRYPOINT',
    }
    if result['original_catcher_zip_sha256']!='b403aebe8006b07b7334dc74bd85316c0ed79dcd9c5438d7c83dc2818ad43aee':raise AssertionError('unverified source catcher')
    if result['original_learning_zip_sha256']!='edaf72c3f47351bb388763d7e5e60fe79e0c1be1ba313f7ff1a0a13249e53adc':raise AssertionError('unverified learning runtime')
    if after['lessons']!=before['lessons'] or after['pattern_trials']!=before['pattern_trials'] or after['experiences']!=before['experiences']:
        raise AssertionError('unauthorized learning promotion')
    RECEIPT.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n',encoding='utf-8')
    print('SLICE03 EXPLICIT_ENTRYPOINT_PASS',result['worker_successes'],'FAIRY_SUCCESS',
         after['observations']-before['observations'],'NEW_LEARNING_OBSERVATIONS')
    return result

if __name__=='__main__':
    p=argparse.ArgumentParser(description='GPOS bounded explicit CLI front door: original evidence intake + LAB06 handoff')
    p.add_argument('--owner-text',required=True)
    p.add_argument('--mission-key',default='SLICE03_EXPLICIT_LOCAL_001')
    p.add_argument('--inject-qa-fault',action='store_true')
    a=p.parse_args()
    try:run(a.owner_text,mission_key=a.mission_key,inject_qa_fault=a.inject_qa_fault)
    except (Hold,s2.link.GateHold) as e:
        print('SLICE03 HOLD',e);raise SystemExit(2)
