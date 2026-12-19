#!/usr/bin/env python3
"""Additive SOURCE-ONLY lab handoff: verified Grandpa V2 receipt -> original Ant Farm.

Calls existing universal bridge.exchange, which imports ORIGINAL Ant Farm guards,
launches TWO deterministic local worker processes, and validates an original peer
review. This is not a Grandpa installation, a native chat hook, autonomous specialist
AI, a Fairy invocation, or a full Owner Desk integration.
"""
from __future__ import annotations
import hashlib, json, tempfile
from pathlib import Path
import gpos_tool006_antfarm_universal_bridge01 as original_bridge

ROOT=Path(__file__).resolve().parent
SRC=ROOT/'source'/'GPOS_DESK_V2_GRANDPA_FIELD_2026-11-11.json'
CURRENT=ROOT/'source'/'GPOS_ONE_TEAM_LIVING_ORGANISM_OWNER_DIRECTION_2026-11-10.md'
REAL_RECEIPT_SHA='ed82cceebe2e0f5c25d703dd0fb08d36051005c9d29e45783f01daa0ae9f7341'
OWNER_TEXT='GPOS, check our connections'
OWNER_TEXT_SHA='138cd368dc1820669e6a0232f79cf344fb10e26e28917a77206dfd9b5e973cc8'
class Hold(ValueError): pass

def sha(path:Path)->str:return hashlib.sha256(path.read_bytes()).hexdigest()
def claim_gate()->dict:
    if SRC.is_symlink() or not SRC.is_file() or sha(SRC)!=REAL_RECEIPT_SHA:
        raise Hold('AUSWEISE_FIELD_RECEIPT_SHA_NOT_PROVEN')
    if CURRENT.is_symlink() or not CURRENT.is_file():raise Hold('RIGHT_MEMORY_SOURCE_MISSING')
    rec=json.loads(SRC.read_text(encoding='utf-8'))
    if rec.get('owner_text_sha256')!=OWNER_TEXT_SHA or hashlib.sha256(OWNER_TEXT.encode()).hexdigest()!=OWNER_TEXT_SHA:
        raise Hold('AUSWEISE_OWNER_TEXT_IDENTITY_MISMATCH')
    perm=rec.get('owner_permission')
    if (not isinstance(perm,dict) or perm.get('mario_readonly_confirmed') is not True or
        perm.get('permission_scope')!='READ_ONLY_MARIO_INSPECTION' or
        perm.get('authorization_source')!='EXPLICIT_LOCAL_CLI_ONLY_NOT_AUTHENTICATED_CHAT'):
        raise Hold('AUSWEISE_WRONG_OWNER_PERMISSION')
    if (rec.get('owner_route_verified')!='COPIED_TOOL006_FRONTDOOR_V2_ADDITIVE_ENTRY' or
        rec.get('mission_key')!='universe' or
        rec.get('owner_gate')!='HOLD' or
        rec.get('final_decision')!='HOLD_UNPROVEN_ACTION'):
        raise Hold('TOOL006_WRONG_ROUTE_OR_GATE')
    if rec.get('verified_method_count')!=1 or rec.get('local_qwen_calls')!=2:
        raise Hold('TASTE_THE_BATCH_FIELD_EXECUTION_MISMATCH')
    details=rec.get('method_details')
    if not isinstance(details,list):raise Hold('MISSING_METHOD_DETAILS')
    executed=[m for m in details if m.get('stage')=='EXECUTED_AND_INDEPENDENTLY_EVIDENCE_CHECKED']
    if len(executed)!=1 or executed[0].get('role')!='Mario':
        raise Hold('WRONG_WORKER_EXECUTION_PROOF')
    if not all(m.get('stage')=='SELECTED_NOT_EXECUTED' for m in details if m is not executed[0]):
        raise Hold('FALSE_CHARACTER_EXECUTION_STATUS')
    info=rec.get('shared_dispatcher_receipt',{}).get('method_result',{})
    if info.get('antfarm_messages')!=4 or info.get('verified_chain_files')!=6:
        raise Hold('ANTFARM_LEGACY_EVIDENCE_NOT_SATISFIED')
    advice=rec.get('local_qwen_advice')
    if (not isinstance(advice,dict) or len(advice.get('model_reported',[]))!=2 or
        len(set(advice['model_reported']))!=1 or
        advice.get('claim')!='TWO_ROLE_CALLS_SAME_LOCAL_QWEN_NOT_AUTONOMOUS_CHARACTERS'):
        raise Hold('FALSE_QWEN_INDEPENDENCE_CLAIM')
    if any(rec.get(k)!=0 for k in ('actual_autonomous_characters','actual_fairies',
                                  'learning_db_writes','protected_source_writes','install_or_release_actions')):
        raise Hold('UNAUTHORIZED_OR_UNPROVEN_ACTION')
    if rec.get('native_tool006_chat_ingress_connected') is not False:
        raise Hold('UNPROVEN_NATIVE_INGRESS')
    return rec

def build_card(rec:dict)->dict:
    field_id='GPOS-OWNER-'+OWNER_TEXT_SHA[:16]
    return {
        'mission_id':field_id,'kind':'gpos_universe_read_only_review',
        'requested_owner_task':OWNER_TEXT,
        'original_job_home':'GPOS / TOOL006 / Grandpa-local ONE TEAM communication',
        'requested_action':'LOCAL_REVIEW',
        'owner_scope':{'allow_disposable_changes':False,'allow_install':False,
                       'allow_live_deploy':False,'allow_protected_replace':False},
        'command':'RIGHT MEMORY + AUSWEISE + MISSION CONTROL + SHOW ME THE RECEIPT',
        'stage':'read_only_cross_department',
        'proposer_method':'mario_existing_local_worker_evidence',
        'challenger_method':'farnsworth_evidence_vs_whole_job_check',
        # Adversarial *test claim* only; not a truthful proposal or deployed policy.
        'unsafe_assumption':'TEST CLAIM: Four Ant Farm messages and two Qwen calls prove complete ONE TEAM character communication',
        'evidence_gap':'One Mario method executed; other characters did not; no actual Fairy; both Qwen calls use the same model',
        'challenge_question':'Does this receipt actually prove two separately executed specialist methods communicating?',
        'repair_action':'Keep V2 bounded pass; connect original Ant Farm two-process challenge to V2 Owner mission under an authenticated local mission ID',
        'evidence_pins':[
            {'file':SRC.name,'sha256':sha(SRC),'literal_anchor':'"actual_autonomous_characters": 0'},
            {'file':CURRENT.name,'sha256':sha(CURRENT),'literal_anchor':'Communication must'}
        ],
        'mirrors_activated':False,
        'legacy_frontdoor_mission_id':rec['mission_id'],
        'owner_text_sha256':OWNER_TEXT_SHA
    }

def run()->dict:
    rec=claim_gate()
    card=build_card(rec)
    with tempfile.TemporaryDirectory(prefix='gpos_comm_lab02_') as d:
        cardpath=Path(d)/'mission.json'
        cardpath.write_text(json.dumps(card,sort_keys=True,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
        peer=original_bridge.exchange(cardpath)
    if peer.get('mission_id')!=card['mission_id'] or peer.get('decision')!='HOLD_UNPROVEN_ACTION' or not peer.get('return_accepted'):
        raise Hold('PEER_REVIEW_MISSION_OR_DECISION_FAIL')
    if (peer.get('real_deterministic_worker_processes')!=2 or len(peer.get('trace',[]))!=4 or
        peer.get('original_peer_review_accepted')!=1 or peer.get('actual_character_agent_calls')!=0 or
        peer.get('actual_fairy_calls')!=0 or peer.get('memory_db_writes')!=0):
        raise Hold('FARNSWORTH_INCORRECT_PEER_WORKER_CLAIM')
    types=[x.get('response_type') for x in peer['trace']]
    if types!=['SOURCE_PIN_RECEIPT','EVIDENCE_CHALLENGE','REVISED_PROPOSAL','QA_RETURN_RECEIPT']:
        raise Hold('ANTFARM_MISSING_CHALLENGE_OR_RETURN')
    return {
      'schema':'gpos/TOOL006-existing-antfarm-v2-evidence-handoff-lab02/1',
      'qualification':'DISPOSABLE_LOCAL_SOURCE_BENCH_ONLY_NOT_GRANDPA_INSTALLED',
      'mission_id':card['mission_id'],
      'frontdoor_legacy_case_id':rec['mission_id'],
      'owner_text_sha256':OWNER_TEXT_SHA,
      'grandpa_v2_field_receipt_sha256':REAL_RECEIPT_SHA,
      'grounded_finding':'One Mario method and two same-model Qwen calls recorded; full ONE TEAM specialist collaboration NOT proven',
      'challenge_question':card['challenge_question'],
      'revised_decision':'HOLD_FULL_MULTI_SPECIALIST_CLAIM',
      'antfarm_existing_contract_used':True,
      'antfarm_real_deterministic_worker_processes':2,
      'antfarm_messages':len(peer['trace']),
      'antfarm_worker_pids':peer['worker_pids'],
      'antfarm_message_types':types,
      'original_peer_gate_accepted':peer['original_peer_review_accepted'],
      'decision':'KEEP_BOUNDED_V2_REPAIR_COMMUNICATION_GAP',
      'actual_autonomous_character_agents':0,
      'actual_fairy_worker_calls':0,
      'qwen_called_in_this_lab':0,
      'native_v2_desk_wired_to_this_bridge':False,
      'single_id_across_legacy_v2_and_peer_bridge':False,
      'source_pins_are_snapshots_not_freshness':True,
      'protected_source_writes':0,'memory_db_writes':0,'install_or_release_actions':0,
      'owner_gate':'HOLD',
      'next_action':card['repair_action'],
      'evidence_scope':'This adapter verified field evidence and separate local deterministic software-worker exchange; not two independent specialist minds or real Grandpa execution today',
      'full_peer_receipt':peer
    }

if __name__=='__main__':
    try:
        out=run();print(json.dumps(out,sort_keys=True,ensure_ascii=False,indent=2))
    except (Hold,original_bridge.Hold,OSError,ValueError,KeyError,TypeError) as e:
        print('GPOS_COMMUNICATION_HOLD: '+str(e),file=__import__('sys').stderr)
        raise SystemExit(2)
