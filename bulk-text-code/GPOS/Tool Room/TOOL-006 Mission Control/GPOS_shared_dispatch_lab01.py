#!/usr/bin/env python3
"""GPOS shared specialist dispatcher - disposable read-only LAB01.

ONE router, data-backed candidates, method adapters only where actually proven.
Existing JOIN05 module remains unchanged. Not a native TOOL006 installation.
"""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path

PROVEN = Path(__file__).resolve().parent/'GPOS_ONE_TEAM_MARIO_JOIN05'
# Resolve the preserved adjoining JOIN05 package; do not alter it.
if not PROVEN.is_dir() or PROVEN.is_symlink():
    raise RuntimeError('GPOS_SHARED_DISPATCH_HOLD_EXISTING_JOIN05_NOT_FOUND')
import sys
if str(PROVEN) not in sys.path: sys.path.insert(0, str(PROVEN))
import gpos_tool006_specialist_join04 as selection
import gpos_tool006_librarian_join03 as librarian
import gpos_tool006_mario_method_join05 as mario

class Hold(ValueError): pass

# This is a CAPABILITY registry, not 30 actor executables. Explicit qualification,
# input contract and bounded host action are required before enabling a method.
CAPABILITIES = {
    'TRACE_EXISTING_LOCAL_DEPENDENCY_AND_ANTFARM_ROUTE': {
        'role': 'Mario',
        'mission_keys': ('universe',),
        'allowed_scope': 'READ_ONLY_UNIVERSE',
        'adapter': mario.dispatch_mario,
        'claim': 'DETERMINISTIC_SPECIALIST_METHOD_NOT_AGENT',
    }
}

ALLOWED_MISSIONS=frozenset(librarian.prior.ALLOWED_CARDS)

def route(key: str, execute: bool=False) -> dict:
    if key not in ALLOWED_MISSIONS:
        raise Hold('UNKNOWN_MISSION')
    ant = librarian.prior.antfarm
    card_file = PROVEN/'current'/(key+'.json')
    card=ant.read_card(card_file)
    knowledge=librarian.choose(key,card['requested_owner_task'])
    selected=selection.select(key,card['requested_owner_task'])
    if selected['qualified_full_roster_loaded'] or selected['owner_gate']!='HOLD':
        raise Hold('UNEXPECTED_CURRENTNESS_OR_OWNER_GATE')
    if knowledge['selected_source_ids'] != [d['id'] for d in knowledge['documents']]:
        raise Hold('LIBRARIAN_DOCUMENT_IDS_MISMATCH')
    if knowledge['selected_source_ids'] != selected['librarian_source_ids']:
        raise Hold('LIBRARIAN_AND_CREW_SOURCE_MISMATCH')
    if len(set(knowledge['selected_source_ids']))!=len(knowledge['selected_source_ids']):
        raise Hold('DUPLICATE_SOURCE_SELECTION')
    roles=[]
    for proposal in selected['selected_methods']:
        role=proposal['name']
        if proposal['selection_status'] not in ('SELECTED_METHOD_PREVIEW_NOT_FIRED','CONSULTATION_ONLY_NO_FAIRY_WORKER_INVOCATION'):
            raise Hold('UNEXPECTED_SELECTION_STATUS')
        available=[(id,entry) for id,entry in CAPABILITIES.items()
                   if entry['role']==role and key in entry['mission_keys']]
        roles.append({'role':role,'candidate_method':proposal['method'],
                      'stage':'SELECTED_NOT_EXECUTED','qualified_adapter_ids':[a[0] for a in available],
                      'actual_agent':False})
    out={'schema':'gpos/TOOL006-shared-character-method-dispatch-LAB01/1',
         'scope':'DISPOSABLE_READONLY_NOT_NATIVE_TOOL006_INGRESS',
         'mission_key':key,'mission_id':card['mission_id'],
         'source_ids':knowledge['selected_source_ids'],
         'source_integrity':'PINNED_SNAPSHOT_NOT_LIVE_FRESHNESS',
         'methods':roles,'current_full_barrel_proven':False,
         'live_tool006_ingress':False,'owner_gate':'HOLD',
         'model_calls':0,'memory_writes':0,'install_or_release_actions':0,
         'named_autonomous_agent_calls':0,'actual_fairy_worker_calls':0,
         'final_decision':'HOLD_UNPROVEN_ACTION'}
    if not execute:
        return out
    # Dispatcher never substitutes an arbitrary role when no verified adapter fits.
    ready=[x for x in roles if x['qualified_adapter_ids']]
    if len(ready)!=1 or ready[0]['role']!='Mario' or key!='universe':
        out['execution_status']='HOLD_NO_QUALIFIED_EXECUTOR_FOR_MISSION'
        return out
    exchange=ant.exchange(card_file)
    if exchange.get('mission_id')!=card['mission_id']:
        raise Hold('ORIGINAL_ANTFARM_MISSION_CHANGED')
    evidence=CAPABILITIES['TRACE_EXISTING_LOCAL_DEPENDENCY_AND_ANTFARM_ROUTE']['adapter'](
        exchange,card['mission_id'])
    if evidence['state']!='EXECUTED_AND_INDEPENDENTLY_EVIDENCE_CHECKED':
        raise Hold('METHOD_RESULT_NOT_VERIFIED')
    ready[0]['stage']='EXECUTED_AND_INDEPENDENTLY_EVIDENCE_CHECKED'
    out['execution_status']='BOUNDED_METHOD_EXECUTION_VERIFIED'
    out['executed_method_id']='TRACE_EXISTING_LOCAL_DEPENDENCY_AND_ANTFARM_ROUTE'
    out['method_result']={
        'worker_pid':evidence['worker']['worker_pid'],
        'static_import_edges':evidence['worker']['static_import_edges_verified'],
        'verified_chain_files':len(evidence['worker']['chain_files_sha256']),
        'antfarm_messages':evidence['worker']['existing_antfarm_exchange']['steps_verified'],
        'independent_parent_review':evidence['parent_review'],
        'native_ingress':evidence['worker']['gap'],
    }
    return out

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--mission',choices=sorted(ALLOWED_MISSIONS),default='universe')
    p.add_argument('--execute-readonly',action='store_true')
    args=p.parse_args()
    print(json.dumps(route(args.mission,execute=args.execute_readonly),indent=2,sort_keys=True))
