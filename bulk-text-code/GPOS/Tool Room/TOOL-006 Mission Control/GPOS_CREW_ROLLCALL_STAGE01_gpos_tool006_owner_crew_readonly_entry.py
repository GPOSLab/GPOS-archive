#!/usr/bin/env python3
"""Additive TOOL006-local crew status admission (source-bench candidate).
Original TOOL006 V2 admission is preserved and pinned, not modified.
"""
from __future__ import annotations
import argparse,hashlib,json,sys
from pathlib import Path

sys.dont_write_bytecode=True
HERE=Path(__file__).resolve().parent
BRIDGE=HERE.parent
LAB=BRIDGE.parent
DESK=LAB/'GPOS_TOOL006_LOCAL_OWNER_DESK_V2'
FRONT=HERE/'gpos_tool006_frontdoor_owner_v2.py'
CREW=DESK/'gpos_tool006_crew_rollcall_readonly.py'
FRONT_PIN='620e6c47073e6887ad73fc05e3b8d131d547d4fc22f57f63020bdb5a5310315a'
CREW_PIN='c74824b3302681bdc01dc0338a31fd31471a4a0e14708f9926f0c7fd4f32fb89'

class Hold(ValueError):pass

def _check(p:Path,base:Path,pin:str):
    if p.is_symlink() or not p.is_file() or p.resolve().parent!=base.resolve():
        raise Hold('HOLD_UNTRUSTED_CREW_SOURCE_PATH:'+p.name)
    if hashlib.sha256(p.read_bytes()).hexdigest()!=pin:
        raise Hold('HOLD_CREW_SOURCE_HASH_CHANGED:'+p.name)

def admit_readonly_crew(text:str)->dict:
    _check(FRONT,HERE,FRONT_PIN)
    _check(CREW,DESK,CREW_PIN)
    for p in (HERE,BRIDGE,LAB,DESK):
        if p.is_symlink():raise Hold('HOLD_SYMLINK_ROOT')
    if str(HERE) not in sys.path:sys.path.insert(0,str(HERE))
    if str(DESK) not in sys.path:sys.path.insert(0,str(DESK))
    import gpos_tool006_frontdoor_owner_v2 as front
    import gpos_tool006_crew_rollcall_readonly as crew
    if (Path(front.__file__).resolve()!=FRONT.resolve() or
        Path(crew.__file__).resolve()!=CREW.resolve()):raise Hold('HOLD_WRONG_TOOL006_ADMISSION_OR_CREW_IMPORT')
    if not crew.accepts(text):raise Hold('HOLD_CREW_REQUEST_NOT_EXACT_READONLY_INTENT')
    # The original V2 gate does not recognize roster queries. Preserve its
    # existing behaviour until this additive read-only route is qualified.
    try:
        accepted=front.admit_owner_request(text)
    except front.Hold as e:
        if str(e)!='HOLD_UNKNOWN_MISSION':raise Hold('HOLD_ORIGINAL_FRONTDOOR_BLOCKED_CREW_REQUEST:'+str(e)) from e
    else:raise Hold('HOLD_ORIGINAL_FRONTDOOR_ROUTE_COLLISION:'+str(accepted))
    outcome=crew.report(BRIDGE/'receipts')
    return {
        'schema':'gpos/tool006-v2-additive-crew-status/1',
        'owner_text_sha256':hashlib.sha256(text.encode('utf-8')).hexdigest(),
        'source':'PINNED_TOOL006_V2_WITH_EXPLICIT_READONLY_CREW_ADMISSION',
        'owner_gate':'HOLD_CONSEQUENTIAL_ACTIONS',
        'permission':'READ_ONLY_LOCAL_RECEIPT_REPORT',
        'crew_result':outcome,
        'worker_calls':0,'model_calls':0,'fairy_calls':0,
        'source_changes':0,'learning_writes':0,'releases':0,
        'live_crew_heartbeat_verified':False,
        'complete_current_character_barrel_verified':False,
    }

def main():
    p=argparse.ArgumentParser()
    p.add_argument('--owner-request',required=True)
    args=p.parse_args()
    try:
        r=admit_readonly_crew(args.owner_request)
        print('GPOS_TOOL006_CREW_RESULT='+json.dumps(r,sort_keys=True,ensure_ascii=False))
        return 0 if r['crew_result']['status']=='BOUNDED_HISTORICAL_CREW_EVIDENCE_ONLY' else 2
    except Exception as e:
        print('GPOS_TOOL006_CREW_HOLD='+type(e).__name__+':'+str(e)[:250])
        return 2
if __name__=='__main__':raise SystemExit(main())
