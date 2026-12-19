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


# Isolated pre-WORK adapter to existing TOOL006 A05/A06/A07, not a new dispatcher.
SCOPE_REF = ROOT/'SCOPED_CURRENT'/'ANTISKID_SCOPE_CARD_LOCAL.json'
SCOPE_PIN = '13e82da87ded8d7cd4bebd9f682ecc44c50eb49e6cec32cfdc0fbb127f34c47f'
def anti_skid_prework_scope(*,workstream,mission_key,authority,actor,resolved_intent):
    """Check *declared* local job scope plus pinned read-only evidence BEFORE worker work.

    The local CLI lacks an authenticated ChatGPT project identity. Therefore this
    cannot certify true chat ownership or autonomous cross-chat preflight.
    """
    if workstream != 'AntiSKID':
        raise Hold('HOLD_ANTISKID_WRONG_WORKSTREAM')
    if not re.fullmatch(r'ANTISKID_[A-Z0-9_]{8,56}',mission_key):
        raise Hold('HOLD_ANTISKID_WRONG_MISSION_KEY')
    if actor != 'OWNER' or authority!='OFFLINE_DISPOSABLE_LAB_ONLY':
        raise Hold('HOLD_ANTISKID_WRONG_AUTHORITY')
    if resolved_intent!='SOURCE_TO_LOCAL_DELIVERY':
        raise Hold('HOLD_ANTISKID_OUTSIDE_QUALIFIED_LOCAL_INTENT')
    if SCOPE_REF.is_symlink() or not SCOPE_REF.is_file() or sha(SCOPE_REF.read_bytes()) != SCOPE_PIN:
        raise Hold('HOLD_ANTISKID_SCOPE_CARD_INTEGRITY')
    try: card=json.loads(SCOPE_REF.read_text(encoding='utf-8'))
    except (OSError,ValueError) as e: raise Hold('HOLD_ANTISKID_SCOPE_CARD_UNREADABLE') from e
    if card.get('schema')!='gpos.tool006.antis_kid_scope.local_candidate/1' or card.get('workstream')!='AntiSKID' or card.get('only_local_intent')!=resolved_intent or card.get('offline_authority')!=authority or card.get('approved_production_intents')!=[] or card.get('native_chat_message_hook') is not False or card.get('workstream_chat_owner_proven') is not False:
        raise Hold('HOLD_ANTISKID_UNEXPECTED_SCOPE_CLAIMS')
    scope_root=SCOPE_REF.parent.resolve()
    for name,pinned in sorted(card.get('project_lkg_snapshot',{}).items()):
        if not isinstance(name,str) or '/' in name or chr(92) in name or name.startswith('.'):
            raise Hold('HOLD_ANTISKID_UNSAFE_REFERENCE')
        p=scope_root/name
        if p.is_symlink() or not p.is_file() or p.resolve().parent!=scope_root or sha(p.read_bytes())!=pinned:
            raise Hold('HOLD_ANTISKID_CURRENT_REFERENCE_CHANGED')
    if set(card.get('project_lkg_snapshot',{}))!={'GPOS_CREW_RUNTIME_LOCK_CURRENT.md','GPOS_AntiSKID_TOOL006_Slice03_Marusya_2026-10-29.md'}:
        raise Hold('HOLD_ANTISKID_SCOPE_REFERENCES_INCOMPLETE')
    return {'decision':'PASS_PINNED_LOCAL_SCOPE_ONLY','workstream':'AntiSKID',
            'project_ownership':'DECLARED_BY_LOCAL_CALLER_NOT_AUTHENTICATED',
            'mission_key':mission_key,'source_card_sha256':SCOPE_PIN,
            'currentness':'FROZEN_2026_10_29_SNAPSHOT_NOT_LIVE',
            'postconditions_must_be_checked':True,'native_chat_trigger_proven':False}


# Explicit LOCAL receipt intake for the already-executed LAB06 Evidence Fairy.
# This is NOT an autonomous Fairy, a native ChatGPT event, a signature or product QA.
# Pins bind the exact prior observed files and Go-worker receipts; no arbitrary path input.
EVIDENCE_FAIRY_LOCAL_PINS = {
    'sanity': {
        'source_sha':'651469d2857103f77860a5c67271a0010a693f67d87f46e589181c0aae300015',
        'receipt_sha':'fca00fae82e809e0c240644f7dd979dff5f7c52dde0769b7796c7a8e3989782d',
        'bytes':7854,'job_id':'ANTISKID-EVID-20261029-sanity',
    },
    'step5': {
        'source_sha':'940eb539cef849bc3156b21b597956593894891634c5cc3620dc4efad5ef5190',
        'receipt_sha':'c9fbe4b6d4c2535162a6e2714a23662d1209b77aaeb4eaee7498bca2b1c33726',
        'bytes':8005,'job_id':'ANTISKID-EVID-20261029-step5',
    },
}

def anti_skid_existing_evidence_return(handoff_root:Path)->dict:
    """Read previously issued evidence-worker receipts and independently observe bytes.

    Explicit isolated handoff ONLY; no invocation of the Fairy or privilege increase.
    A plain hash receipt cannot authenticate the physical worker/process or chat origin.
    """
    def demand(ok,why):
        if not ok: raise Hold('HOLD_ANTISKID_EVIDENCE_'+why)
    base=handoff_root.resolve(strict=True)
    demand(base.is_dir() and not handoff_root.is_symlink(),'UNSAFE_HANDOFF_DIR')
    checks=[]
    for name,pins in EVIDENCE_FAIRY_LOCAL_PINS.items():
        source=base/(name+'.md')
        receipt=base/('RECEIPT_'+name+'.json')
        for node in (source,receipt):
            demand(not node.is_symlink() and node.is_file() and node.resolve(strict=True).parent==base,
                   'UNSAFE_OR_MISSING_'+name.upper())
        data=source.read_bytes(); raw=receipt.read_bytes()
        demand(len(data)==pins['bytes'] and sha(data)==pins['source_sha'],
               'SOURCE_CHANGED_'+name.upper())
        demand(sha(raw)==pins['receipt_sha'],'RECEIPT_CHANGED_'+name.upper())
        try: record=json.loads(raw)
        except (ValueError,UnicodeDecodeError):raise Hold('HOLD_ANTISKID_EVIDENCE_MALFORMED_'+name.upper())
        result=record.get('result',{})
        demand(record.get('schema')=='gpos-fairy-lab05/receipt' and
               record.get('job_id')==pins['job_id'] and
               record.get('worker')=='evidence' and record.get('supervisor')=='QA' and
               record.get('tool')=='sha256','WRONG_WORKER_OR_JOB_'+name.upper())
        demand(result.get('path')=='data/'+name+'.md' and
               result.get('sha256')==pins['source_sha'] and
               result.get('bytes')==pins['bytes'] and
               result.get('evidence')=='observed_bytes_not_product_pass',
               'RECEIPT_NOT_A_SOURCE_ATTESTATION_'+name.upper())
        checks.append({'job_id':record['job_id'],'worker':'evidence',
                       'sha256':sha(data),'bytes':len(data),'state':'LOCAL_ATTESTATION_RECONCILED'})
    return {'state':'LOCAL_EXISTING_EVIDENCE_FAIRY_RECEIPTS_VERIFIED',
            'method':'EVIDENCE_FAIRY_RECEIPT_INPUT_TO_EXISTING_SANITY',
            'receipt_count':len(checks),'record_checks':checks,
            'actual_worker_invoked_in_this_entrypoint':False,
            'prior_worker_proof':'ISOLATED_LAB06_GO_TEST_2026_10_29',
            'chat_origin_authenticated':False,'product_success_proven':False,
            'proof_layer':'PINNED_PRIOR_WORKER_RECEIPTS_PLUS_CURRENT_LOCAL_BYTES'}


def anti_skid_sanity_connection(entry_scope:dict, effects:dict, worker:dict, *,
                                 inject_qa_fault:bool, evidence_handoff:dict|None=None)->dict:
    """Existing Mission Control delivery reconciliation: evidence and claim sanity.

    Not a new department, Fairy, approval gate, background daemon or autonomous
    character. Runs only inside the already-approved explicit local TOOL006 route.
    Reuses the existing Crew Runtime Lock / Game Manual truth discipline.
    """
    def require(ok, why):
        if not ok: raise Hold('HOLD_ANTISKID_SANITY_'+why)
    require(entry_scope.get('decision')=='PASS_PINNED_LOCAL_SCOPE_ONLY', 'NO_PREWORK_ADMISSION')
    require(entry_scope.get('workstream')=='AntiSKID', 'PROJECT_DRIFT')
    require(entry_scope.get('project_ownership')=='DECLARED_BY_LOCAL_CALLER_NOT_AUTHENTICATED',
            'FALSE_ORIGIN_PROOF')
    require(entry_scope.get('native_chat_trigger_proven') is False, 'FALSE_AUTOMATIC_TRIGGER')
    require(entry_scope.get('currentness')=='FROZEN_2026_10_29_SNAPSHOT_NOT_LIVE',
            'FALSE_CURRENTNESS')
    require(effects.get('state')=='PASS_VERIFIED_LOCAL_EFFECTS' and
            effects.get('receipt_postcondition')=='WORKER_IDENTITY_PARENT_CHAIN_AND_ACTUAL_FILE_SHA256' and
            effects.get('verified_material_effects')==4, 'MISSING_QUALIFIED_EFFECTS')
    require(effects.get('chat_wide_automatic_activation') is False and
            effects.get('lesson_approval_claim') is False, 'FALSE_GLOBAL_OR_LEARNING_CLAIM')
    require(effects.get('scope')=='OFFLINE_DISPOSABLE_LAB_ONLY' and
            worker.get('scope')=='OFFLINE_DISPOSABLE_LAB_ONLY', 'SCOPE_LEAK')
    require(worker.get('real_worker_successes')==4+int(inject_qa_fault) and
            worker.get('real_worker_expected_faults')==int(inject_qa_fault),
            'COUNTS_DO_NOT_MATCH_EVIDENCE')
    require(worker.get('qa_fault_exercised') is inject_qa_fault and
            worker.get('qa_incident_unresolved') is inject_qa_fault and
            effects.get('negative_qa_incident_remains_open') is inject_qa_fault,
            'QA_INCIDENT_CONTRADICTION')
    require(worker.get('global_chat_command_hook_proven') is False and
            worker.get('gpos_production_current_mutated') is False,
            'UNQUALIFIED_AUTONOMY_OR_MUTATION')
    if evidence_handoff is not None:
        require(evidence_handoff.get('state')=='LOCAL_EXISTING_EVIDENCE_FAIRY_RECEIPTS_VERIFIED' and
                evidence_handoff.get('receipt_count')==2 and
                evidence_handoff.get('product_success_proven') is False and
                evidence_handoff.get('chat_origin_authenticated') is False,
                'UNQUALIFIED_EVIDENCE_HANDOFF')
    # One existing mechanism, one verifiable return: no invented Sanity Fairy worker.
    # A deliberate QA failure has an acceptable *test* outcome, not a healthy job.
    state='LOCAL_QA_INCIDENT_UNRESOLVED_HOLD' if inject_qa_fault else 'LOCAL_SANITY_VERIFIED'
    return {
        'schema':'gpos.tool006.antis_kid_sanity_method/1',
        'state':state,
        'method':'EXISTING_MISSION_CONTROL_DELIVERY_RECONCILIATION',
        'distinct_sanity_department_charter_verified':False,
        'new_sanity_fairy_spawned':False,
        'independent_character_processes_run':False,
        'proof_layer':'OFFLINE_LOCAL_EXECUTION_ONLY',
        'identity':'CALLER_DECLARED_UNAUTHENTICATED',
        'freshness':'FROZEN_SCOPE_SNAPSHOT',
        'verified_real_worker_effect_count':4,
        'attached_prior_evidence_fairy':evidence_handoff,
        'reliability_case':'R-014F_OPEN_FOR_NATURAL_REPROOF',
        'outstanding_qa_incident':bool(inject_qa_fault),
        'allowed_success_claim':not inject_qa_fault,
        'checks':[
            'WORKSTREAM_AND_OWNER_BOUNDARY','NO_FAKE_AUTHENTICATED_CHAT_OR_AUTO_HOOK',
            'FROZEN_CURRENTNESS_DISCLOSED','ACTUAL_WORKER_PARENT_IDENTITY_AND_SHA',
            'NO_LESSON_OR_RELEASE_PROMOTION','QA_FAULT_NOT_SILENTLY_GREEN',
            'COUNT_AND_INCIDENT_RECONCILIATION','PRODUCTION_MUTATION_DENIED'
        ],
        'next_route':'SHAUN_R014F_AND_ISSUE_EVIDENCE_HOLD' if inject_qa_fault
                     else 'MARUSYA_LOCAL_RECEIPT_ONLY',
    }

def run(text:str,*,attach_evidence_handoff=False,mission_key='SLICE03_EXPLICIT_LOCAL_001',inject_qa_fault=False,actor='OWNER',authority='OFFLINE_DISPOSABLE_LAB_ONLY',workstream=None):
    canonical=admit(text,actor=actor,authority=authority) # required BEFORE writes/worker
    if not re.fullmatch(r'[A-Z0-9_]{8,72}',mission_key):raise Hold('HOLD_INVALID_MISSION_ID')
    entry_scope=anti_skid_prework_scope(workstream=workstream,mission_key=mission_key,
                                      authority=authority,actor=actor,
                                      resolved_intent=s2.decode_owner_intent(canonical))
    # This is an explicit human-supplied GPOS-controlled entrypoint, NOT native ChatGPT intake.
    before=db_counts()
    worker=s2.run_mission(canonical,simulate_qa_fault=inject_qa_fault)
    effects=anti_skid_effect_check(worker,expected_intent=s2.decode_owner_intent(canonical))
    evidence_handoff=(anti_skid_existing_evidence_return(ROOT/'EVIDENCE_FAIRY_HANDOFF')
                      if attach_evidence_handoff else None)
    sanity=anti_skid_sanity_connection(entry_scope,effects,worker,inject_qa_fault=inject_qa_fault,
                                      evidence_handoff=evidence_handoff)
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
        'antis_kid_effect_check':effects,'antis_kid_prework_scope':entry_scope,
        'antis_kid_sanity_connection':sanity,
        'existing_evidence_fairy_handoff':evidence_handoff,
        'parent_worker_receipt_sha256':sha(s2.RECEIPT.read_bytes()),
        'owner_learning':owner_record,'negative_qa_learning':qa_record,
        'db_before':before,'db_after':after,
        'original_catcher_zip_sha256':sha((ROOT/'original_components'/'original_chat_catcher_v0.2.zip').read_bytes()),
        'original_learning_zip_sha256':sha((ROOT/'original_components'/'original_runtime_v0.5.zip').read_bytes()),
        'real_native_lab06_binary_sha256':sha(s2.link.BIN.read_bytes()),
        'protected_projects_touched':False,'actual_original_source_code_edited':False,
        'decision':('VERIFIED_EXPLICIT_LOCAL_ENTRYPOINT' if sanity['allowed_success_claim']
                    else 'LOCAL_QA_INCIDENT_UNRESOLVED_HOLD'),
    }
    if result['original_catcher_zip_sha256']!='b403aebe8006b07b7334dc74bd85316c0ed79dcd9c5438d7c83dc2818ad43aee':raise AssertionError('unverified source catcher')
    if result['original_learning_zip_sha256']!='edaf72c3f47351bb388763d7e5e60fe79e0c1be1ba313f7ff1a0a13249e53adc':raise AssertionError('unverified learning runtime')
    if after['lessons']!=before['lessons'] or after['pattern_trials']!=before['pattern_trials'] or after['experiences']!=before['experiences']:
        raise AssertionError('unauthorized learning promotion')
    RECEIPT.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n',encoding='utf-8')
    print('SLICE03', ('VERIFIED_LOCAL_ENTRYPOINT' if sanity['allowed_success_claim'] else 'LOCAL_QA_INCIDENT_HOLD'),
         result['worker_successes'],'FAIRY_SUCCESS',
         after['observations']-before['observations'],'NEW_LEARNING_OBSERVATIONS')
    return result


# ONE TEAM Ant Farm Froggy socket v0.1 — strictly local A05/A07/A10/A11 review.
# Extends the disposable TOOL006 front door only; original LAB06 A07 remains unchanged.
def run_antfarm_froggy_preflight():
    import zipfile
    sub=ROOT/'ANTFARM_CARTRIDGE'
    pins={
      'antfarm_cartridge.py':'6fa7736205b2c8a83ea5529093bad021dec9d0ae2e3f42b83b49892a7a52f51d',
      'registry.json':'d349dfacbf63deb9277acb33978769b14afff2ae953853e3bbb9ca1d1d649cbf',
      'data/mission_froggy_v02.json':'ff7317133308dfa1b72eefb598b4dc3517e072c5cf1ef678e1548c7c901f907a',
      'modules/tool006_acceptance_cartridge.py':'35c223c17dbfb9c861b750812a10bb3fb2f51b3428072c577192b62dd5f4a5e5',
      'modules/peer_review_bridge.py':'2659f37b4f55b5f6af7b83490ec8157705226fa01138e4c5df065121cd5d5d50',
    }
    for rel,expected in pins.items():
        p=sub/rel
        if not p.is_file() or p.is_symlink() or sha(p.read_bytes())!=expected:
            raise Hold('HOLD_ANTFARM_FILE_MISMATCH:'+rel)
    sys.path.insert(0,str(sub))
    from antfarm_cartridge import evaluate as antfarm_evaluate
    mission=json.loads((sub/'data/mission_froggy_v02.json').read_text())
    if not (mission.get('kind')=='android_update' and mission.get('requested_action')=='LOCAL_REVIEW' and
            mission.get('mission_id')=='GPOS_FROGGY_V02_ANTFARM_CASE01'):
        raise Hold('HOLD_ANTFARM_WRONG_MISSION')
    auth=mission.get('owner_scope',{})
    if any(auth.get(f) is not False for f in ('allow_install','allow_live_deploy','allow_protected_replace')):
        raise Hold('HOLD_ANTFARM_PROTECTED_SCOPE')
    result=antfarm_evaluate(mission,sub/'data')
    if (result.get('worker_calls_made')!=0 or result.get('fairy_calls_made')!=0 or
        result.get('independent_ai_agent_calls_made')!=0 or result.get('live_chat_dispatch')!='ORANGE_UNPROVEN'):
        raise Hold('HOLD_ANTFARM_FALSE_WORKER_OR_LIVE_CLAIM')
    gate=result.get('crew_communication_gate',{})
    if gate.get('status')!='METHOD_REVIEW_PASS' or gate.get('number_of_completed_exchanges',0)<1:
        raise Hold('HOLD_CREW_CHALLENGE_RESPONSE_NOT_PROVED')
    if result.get('overall') not in ('ORANGE','RED'):
        raise Hold('HOLD_ANTFARM_FROGGY_FALSE_GREEN')
    if result.get('overall')=='RED':
        raise Hold('HOLD_ANTFARM_SOURCE_OR_CONTRACT_REJECTION')
    decision={
      'schema':'gpos-tool006/slice03-antfarm-froggy-local-bridge-v0.1',
      'entrypoint':'EXPLICIT_LOCAL_TOOL006_CLI_NO_NATIVE_CHAT_HOOK',
      'mission_id':mission['mission_id'],
      'source':'TOOL006_Slice03_DISPOSABLE_2026-10-29 + OneTeam_AntFarm_v0.1',
      'worker_calls_made':0,'fairy_calls_made':0,'independent_ai_agent_calls_made':0,
      'slice02_LAB06_worker_invoked':False,
      'learning_ingestion_done':False,
      'owner_install_gate':'PURPLE',
      'frozen_relay_snapshot_not_live_check':True,
      'status':'REVIEW_COMPLETED_JOB_ORANGE_HOLD',
      'overall':result['overall'],
      'source_verdict':result['existing_acceptance']['source']['verdict'],
      'delivery_verdict':result['existing_acceptance']['delivery']['verdict'],
      'selected_methods':[s.get('id') for s in result['selected_methods']],
      'stage_loadout':result['stage_loadout'],
      'peer_challenges':result['peer_challenges'],
      'crew_communication_gate':result['crew_communication_gate'],
      'peer_review_intake':result['peer_review_intake'],
      'revised_plan':result['challenge_driven_plan'],
      'factory_improvement_findings':result['factory_improvement_findings'],
      'errors':result['problems'],
      'input_cartridge_sha256':'cc42aa78e8fac8f4d530fa4a949c8f93e4c5cb0688bb0b98ca09f7919824c80f',
      'original_TOOL006_Slice03_archive_sha256':'611bc27d8f816dee24fa185f51fd2dd4a4f91e05822f1c5df8f21a83ff96b769',
      'protected_onebatch_frontdoor_sha256':'372d4eb70c31275ffd93ed62c973efc35f690a8c0b72c9639796d60f11688fe2',
      'gpos_system_changed':False,
      'receipt_scoped_to':'TOOL006_LOCAL_DISPOSABLE/ANTFARM_LINK',
    }
    target=ROOT/'ANTFARM_LINK'/'GPOS_TOOL006_ANTFARM_FROGGY_REVIEW_RECEIPT.json'
    target.parent.mkdir(exist_ok=True)
    if target.exists():
        raise Hold('HOLD_ANTFARM_EXISTING_RECEIPT_NO_OVERWRITE')
    target.write_text(json.dumps(decision,indent=2,sort_keys=True)+'\n',encoding='utf-8')
    print('TOOL006 ANTFARM FROGGY',decision['status'],'OVERALL',decision['overall'],
          'SOURCE',decision['source_verdict'],'DELIVERY',decision['delivery_verdict'],
          'WORKERS',decision['worker_calls_made'])
    return decision


# LAB02: additional bounded, read-only real SOFTWARE process exchange, not AI agents.
# Only in this disposable copied TOOL006 front door. Original SOURCE and LAB06 CLI untouched.
def run_antfarm_real_process_exchange():
    import importlib.util
    sub=ROOT/'ANTFARM_CARTRIDGE'
    link=sub/'crew_link.py'
    if (not link.is_file() or link.is_symlink() or sha(link.read_bytes())!='effd4467b8cf880b7365f5dd1f015e2b345a2be42c62ffbb71dc3fc87bf975a6'):
        raise Hold('HOLD_CREW_LINK_SOURCE_PIN_MISMATCH')
    spec=importlib.util.spec_from_file_location('gpos_existing_antfarm_crew_link',link)
    if not spec or not spec.loader:raise Hold('HOLD_NO_CREW_LINK_MODULE')
    worker=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(worker)
    target=ROOT/'ANTFARM_LINK'/'REAL_TOOL006_PROCESS_EXCHANGE_RECEIPT.json'
    result=worker.run_exchange(target)
    if (result.get('status')!='LOCAL_TWO_PROCESS_EXCHANGE_PASS' or
        result.get('independent_AI_workers_executed')!=0 or
        result.get('real_software_workers_executed')!=2 or
        len(result.get('messages',[]))!=4 or
        result.get('overall_froggy')!='ORANGE' or
        result.get('owner_install_gate')!='PURPLE'):
        raise Hold('HOLD_CREW_RECEIPT_FAILED')
    print('TOOL006 ANTFARM TWO_PROCESS EXCHANGE=PASS / NOT_INDEPENDENT_AI / FROGGY=ORANGE')
    return result

if __name__=='__main__':
    p=argparse.ArgumentParser(description='GPOS TOOL006 frozen LAB06 front door + narrow Ant Farm Froggy local preflight')
    p.add_argument('--owner-text')
    p.add_argument('--mission-key',default='SLICE03_EXPLICIT_LOCAL_001')
    p.add_argument('--inject-qa-fault',action='store_true')
    p.add_argument('--attach-evidence-handoff',action='store_true',
                   help='Only pinned prior LAB06 receipts staged in this local lab')
    p.add_argument('--workstream',help='Caller-supplied workstream: not authenticated chat identity')
    p.add_argument('--antfarm-froggy-preflight',action='store_true',
                   help='Narrow offline Froggy case from pinned Ant Farm cartridge; does not execute LAB06')
    p.add_argument('--antfarm-realcrew-froggy',action='store_true',
                   help='Only disposable real two-Python-process Froggy communication; NO AI or phone dispatch')
    p.add_argument('--android-route-check',help='Existing GPOS pre-WORK Termux-first route guard; source-only no execution')
    p.add_argument('--gpos-intent-packet',help='Untrusted intent proposal, never automatic authenticated ingress')
    p.add_argument('--gpos-shared-mission',choices=['universe','pitstop','ndt','fairy'],
                   help='Explicit local GPOS shared-method mission; not native ChatGPT ingress')
    p.add_argument('--gpos-execute-readonly',action='store_true',
                   help='Run an existing qualified read-only method where available; never bypass Owner HOLD')
    a=p.parse_args()
    # Additive explicit local packet admission; ALWAYS HOLD unverified origin.
    # This is deliberately NOT a chat event callback or production ingress.
    if a.gpos_intent_packet is not None:
        if (a.owner_text is not None or a.gpos_shared_mission is not None or a.gpos_execute_readonly
            or a.android_route_check is not None or a.antfarm_realcrew_froggy or a.antfarm_froggy_preflight
            or a.attach_evidence_handoff or a.inject_qa_fault or a.workstream is not None
            or a.mission_key != 'SLICE03_EXPLICIT_LOCAL_001'):
            print('TOOL006_INGRESS_HOLD=HOLD_MIXED_COMMAND_MODES')
            raise SystemExit(2)
        try:
            from gpos_tool006_owner_intent_guard import inspect, Hold, MAX_BYTES
            path=Path(a.gpos_intent_packet)
            if path.is_symlink() or not path.is_file() or path.stat().st_size > MAX_BYTES:
                raise Hold('HOLD_UNSAFE_PACKET_SOURCE')
            result=inspect(path.read_bytes())
            print('TOOL006_INGRESS_DECISION='+result['decision'])
            print('TOOL006_MISSION_PROPOSAL='+result['mission'])
            print('AUTHENTICATED_ORIGIN=NOT_PROVEN')
            print('WORKER_EXECUTION=0')
        except (OSError, ValueError) as e:
            print('TOOL006_INGRESS_HOLD='+str(e)[:180])
        raise SystemExit(2)
    if a.gpos_shared_mission is not None or a.gpos_execute_readonly:
        if (a.gpos_shared_mission is None or a.owner_text is not None or a.android_route_check is not None
            or a.antfarm_realcrew_froggy or a.antfarm_froggy_preflight or a.inject_qa_fault
            or a.attach_evidence_handoff or a.workstream is not None
            or a.mission_key!='SLICE03_EXPLICIT_LOCAL_001'):
            print('TOOL006 HOLD MIXED_OR_INVALID_SHARED_METHOD_MODE');raise SystemExit(2)
        try:
            from gpos_tool006_shared_method_entry import run_shared
            result=run_shared(a.gpos_shared_mission,execute=a.gpos_execute_readonly)
            print('TOOL006_SHARED_DISPATCH='+('BOUNDED_READONLY_METHOD_EXECUTION_PASS' if result['verified_method_count'] else 'SOURCE_GROUNDED_PREVIEW_ONLY'))
            print('MISSION='+result['mission_id'])
            print('METHOD_EXECUTED='+str(result['verified_method_count']))
            print('LOCAL_QWEN_CALLS='+str(result['local_qwen_calls']))
            print('TOOL006_ENTRY=EXPLICIT_LOCAL_COPIED_RC1_FRONTDOOR')
            print('NATIVE_CHAT_INGRESS=NOT_PROVEN')
            print('OWNER_GATE=HOLD')
            print('RECEIPT='+str(result['receipt_path']))
            return_code=0
        except Exception as e:
            print('TOOL006_SHARED_HOLD='+type(e).__name__+':'+str(e)[:240]);return_code=2
        raise SystemExit(return_code)
    if a.android_route_check is not None:
        if (a.owner_text is not None or a.antfarm_realcrew_froggy or a.antfarm_froggy_preflight
            or a.inject_qa_fault or a.attach_evidence_handoff or a.workstream is not None
            or a.mission_key!='SLICE03_EXPLICIT_LOCAL_001'):
            print('TOOL006 HOLD MIXED_ROUTE_CHECK_MODE');raise SystemExit(2)
        try:
            import production_route_guard as route_guard
            result=route_guard.review(route_guard.read_work_card(Path(a.android_route_check)))
            print(json.dumps(result,indent=2,sort_keys=True))
            raise SystemExit(0 if result['decision']=='ROUTE_MATCHES_EXISTING_POLICY' else 2)
        except (ValueError,OSError,KeyError) as e:
            print('TOOL006 HOLD ROUTE_CHECK_INVALID',e);raise SystemExit(2)
    if a.antfarm_realcrew_froggy:
        if a.antfarm_froggy_preflight or a.owner_text is not None or a.inject_qa_fault or a.attach_evidence_handoff or a.workstream is not None or a.mission_key!='SLICE03_EXPLICIT_LOCAL_001':
            print('TOOL006 HOLD MIXED_OR_NONLOCAL_REALCREW_MODE');raise SystemExit(2)
        try:run_antfarm_real_process_exchange()
        except (Hold,ValueError,KeyError,AssertionError) as e:
            print('TOOL006 HOLD',str(e));raise SystemExit(2)
        raise SystemExit(0)
    if a.antfarm_froggy_preflight:
        if a.owner_text is not None or a.inject_qa_fault or a.attach_evidence_handoff or a.workstream is not None or a.mission_key!='SLICE03_EXPLICIT_LOCAL_001':
            print('TOOL006 HOLD MIXED_OR_NONLOCAL_ANTFARM_MODE')
            raise SystemExit(2)
        try:run_antfarm_froggy_preflight()
        except (Hold,ValueError,KeyError,AssertionError) as e:
            print('TOOL006 HOLD',str(e));raise SystemExit(2)
    else:
        if a.owner_text is None:p.error('existing Slice03 source handoff requires --owner-text')
        try:run(a.owner_text,mission_key=a.mission_key,inject_qa_fault=a.inject_qa_fault,
                attach_evidence_handoff=a.attach_evidence_handoff,workstream=a.workstream)
        except (Hold,s2.link.GateHold) as e:
            print('SLICE03 HOLD',e);raise SystemExit(2)
