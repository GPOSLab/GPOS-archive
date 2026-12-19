#!/usr/bin/env python3
"""Disposable additive V2 Owner -> copied TOOL006 -> ORIGINAL universal Ant Farm bridge.

Bounded exact-match NDT/PITSTOP read-only reviews only. No new controller, worker,
AI agent, Fairy or native chat ingress; does NOT change the shipped V2 launcher.
This is a local source-bench qualification, not a Grandpa-installed capability.
"""
from __future__ import annotations
import hashlib, json, sys, uuid
from pathlib import Path

DESK=Path(__file__).resolve().parent
ROOT=DESK.parent
ORIGINAL_BRIDGE=ROOT/'GPOS_TOOL006_EXISTING_ANTFARM_UNIVERSAL'
if not ORIGINAL_BRIDGE.is_dir() or ORIGINAL_BRIDGE.is_symlink():raise SystemExit('HOLD_ORIGINAL_ANTFARM_BRIDGE_MISSING')
sys.path.insert(0,str(ORIGINAL_BRIDGE))
from gpos_tool006_antfarm_universal_bridge01 import exchange, Hold as PeerHold
from gpos_tool006_local_owner_desk_v2 import send_to_frontdoor, Hold as DeskHold

SUPPORTED={
  'Assess the readiness of NDT Lesson 1A and next study step':('ndt','ndt.json'),
  'Check PIT STOP native application status; do not build':('pitstop','pitstop.json')
}
class Hold(ValueError):pass

def digest(b:bytes)->str:return hashlib.sha256(b).hexdigest()

def run(owner_text:str)->dict:
    if owner_text not in SUPPORTED:raise Hold('UNSUPPORTED_EXACT_REQUEST_NOT_GENERAL_AI')
    expected, card_name=SUPPORTED[owner_text]
    # Use actual existing V2 Owner command route; never directly substitute Ant Farm for TOOL006.
    preview=send_to_frontdoor(owner_text,confirmed=False)
    path=Path(preview['receipt_path'])
    if path.is_symlink() or not path.is_file() or not path.resolve().is_relative_to(ROOT.resolve()):
        raise Hold('WRONG_OR_UNTRUSTED_TOOL006_PREVIEW_RECEIPT')
    receipt=json.loads(path.read_text(encoding='utf-8'))
    text_hash=digest(owner_text.encode('utf-8'))
    if (receipt.get('owner_text_sha256')!=text_hash or
        receipt.get('owner_route_verified')!='COPIED_TOOL006_FRONTDOOR_V2_ADDITIVE_ENTRY' or
        receipt.get('owner_permission',{}).get('permission_scope')!='PREVIEW_ONLY' or
        receipt.get('owner_permission',{}).get('mario_readonly_confirmed') is not False or
        receipt.get('mission_key')!=expected or receipt.get('verified_method_count')!=0 or
        receipt.get('local_qwen_calls')!=0 or receipt.get('owner_gate')!='HOLD' or
        receipt.get('final_decision')!='HOLD_UNPROVEN_ACTION'):
        raise Hold('AUSWEISE_TOOL006_PREVIEW_OWNER_OR_SCOPE_MISMATCH')
    # Reuse only one of the existing manual Ant Farm cards that exactly matches the Owner task.
    original_card=ORIGINAL_BRIDGE/'current'/card_name
    if original_card.is_symlink() or not original_card.is_file():raise Hold('CARD_NOT_CURRENT_AND_SAFE')
    card=json.loads(original_card.read_text(encoding='utf8'))
    if card.get('requested_owner_task')!=owner_text or card.get('requested_action')!='LOCAL_REVIEW':
        raise Hold('WRONG_DOOR_CARD_AND_OWNER_TEXT_DISAGREE')
    # A unique outer mission binds *this* Owner request, recorded TOOL006 preview receipt,
    # and the Ant Farm handoff. The legacy V2 case ID remains separately reported.
    mission_id='GPOS-OWNER-'+text_hash[:12]+'-'+digest(path.read_bytes())[:12]
    card['mission_id']=mission_id
    card['owner_text_sha256']=text_hash
    card['outer_owner_mission']='DISPOSABLE_OWNER_PACKET_NOT_NATIVE_INGRESS'
    card['frontdoor_legacy_case_id']=receipt['mission_id']
    # Put a byte-exact evidence copy in the disposable Ant Farm source folder.
    source_name='GPOS_V2_'+expected.upper()+'_'+uuid.uuid4().hex[:12]+'_Preview.json'
    copy=ORIGINAL_BRIDGE/'source'/source_name
    if copy.is_symlink() or copy.exists():raise Hold('SOURCE_EVIDENCE_ALREADY_EXISTS')
    copy.write_bytes(path.read_bytes())
    card['evidence_pins'].append({'file':source_name,'sha256':digest(copy.read_bytes()),
         'literal_anchor':'"owner_text_sha256": "'+text_hash+'"'})
    if len(card['evidence_pins'])>3:raise Hold('ORIGINAL_ANTFARM_PIN_LIMIT_EXCEEDED')
    cpath=ORIGINAL_BRIDGE/'current'/('owner_'+uuid.uuid4().hex[:12]+'.json')
    if cpath.exists() or cpath.is_symlink():raise Hold('CARD_FILENAME_ALREADY_EXISTS')
    cpath.write_text(json.dumps(card,sort_keys=True,indent=2,ensure_ascii=False)+'\n',encoding='utf8')
    peer=exchange(cpath)
    if (peer.get('mission_id')!=mission_id or peer.get('original_job_home')!=card['original_job_home'] or
        peer.get('real_deterministic_worker_processes')!=2 or peer.get('original_peer_review_accepted')!=1 or
        peer.get('actual_character_agent_calls')!=0 or peer.get('actual_fairy_calls')!=0 or
        peer.get('memory_db_writes')!=0 or peer.get('decision')!='HOLD_UNPROVEN_ACTION'):
        raise Hold('TASTE_THE_BATCH_COMMUNICATION_PROOF_FAILED')
    msg=[m['response_type'] for m in peer['trace']]
    if msg!=['SOURCE_PIN_RECEIPT','EVIDENCE_CHALLENGE','REVISED_PROPOSAL','QA_RETURN_RECEIPT']:
        raise Hold('ANTFARM_TWO_WAY_MESSAGES_INCOMPLETE')
    out={
      'schema':'gpos/TOOL006-owner-frontdoor-existing-antfarm-link-lab03/1',
      'qualification':'LOCAL_DISPOSABLE_BENCH_NOT_GRANDPA_INSTALLED',
      'owner_text_sha256':text_hash,'mission_id':mission_id,
      'v2_legacy_case_id':receipt['mission_id'],'v2_mission_category':expected,
      'v2_owner_route':'COPIED_TOOL006_FRONTDOOR_V2_ADDITIVE_ENTRY',
      'v2_permission':'PREVIEW_ONLY','v2_receipt_sha256':digest(path.read_bytes()),
      'v2_receipt_path':str(path),'source_pin_count':peer['source_pin_count'],
      'antfarm_existing_contract_reused':True,'original_peer_review_accepted':1,
      'antfarm_subprocesses':2,'antfarm_distinct_pids':len(set(peer['worker_pids'].values()))==2,
      'antfarm_messages':4,'antfarm_message_types':msg,
      'antfarm_worker_pids':peer['worker_pids'],'antfarm_trace':peer['trace'],
      'resulting_decision':'HOLD_UNPROVEN_ACTION',
      'chosen_method_lenses':peer['selected_methods_NOT_CHARACTERS_EXECUTED'],
      'independent_ai_agents':0,'actual_fairy_calls':0,'qwen_model_calls':0,
      'protected_source_writes':0,'memory_db_writes':0,'install_release_actions':0,
      'owner_gate':'HOLD',
      'source_integrity':'PINNED_SNAPSHOT_ONLY_NO_LIVE_CURRENTNESS',
      'is_general_English_router':False,
      'full_character_roster_loaded':False,
      'live_v2_application_modified':False,
      'same_id_inside_original_legacy_v2':False,
      'communication_uses_outer_mission_id':True,
      'live_chat_ingress_installed':False,
      'notes':'Real local TOOL006 V2 preview + original Ant Farm two deterministic software processes. Peer challenge text is pre-authored, not new independent AI reasoning.',
      'next_action':'Review identity propagation and bounded source freshness before integrating this existing Ant Farm route into the actual V2 command UI',
    }
    return out

if __name__=='__main__':
    text=sys.argv[1] if len(sys.argv)==2 else ''
    try:print(json.dumps(run(text),indent=2,sort_keys=True,ensure_ascii=False))
    except (Hold,PeerHold,DeskHold,OSError,ValueError,KeyError,TypeError) as e:
        print('GPOS_OWNER_TO_ANTFARM_HOLD: '+str(e),file=sys.stderr);raise SystemExit(2)
