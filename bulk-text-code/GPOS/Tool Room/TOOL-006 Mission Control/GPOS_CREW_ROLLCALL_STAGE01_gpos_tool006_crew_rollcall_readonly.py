#!/usr/bin/env python3
"""Read-only scoped GPOS crew roll-call from an EXISTING saved V2 field receipt.

Not a live process monitor, complete Character Barrel, new roster or worker.
No new files, no model calls, no device controls or changes are made.
"""
from __future__ import annotations
import hashlib, json, re
from pathlib import Path

QUERY_SET=frozenset({
    'who is here', "who's here", 'who is here?', "who's here?",
    'gpos who is here', 'gpos who is here?', 'gpos, who is here?',
    'who is working', 'who is working?', 'which characters are available',
    'which characters are available?',
})
RECEIPT_PREFIX='GPOS_TOOL006_SHARED_BRIDGE01_UNIVERSE_'
RECEIPT_SUFFIX='_Receipt.json'
MAX_RECEIPT_BYTES=128*1024
# Exact uploaded Grandpa field proof. Do NOT treat an unsigned new JSON as verified crew history.
FIELD_RECEIPT_PINS={
 'GPOS_TOOL006_SHARED_BRIDGE01_UNIVERSE_8c0b7463f1db_Receipt.json':
 'ed82cceebe2e0f5c25d703dd0fb08d36051005c9d29e45783f01daa0ae9f7341',
}
ALLOWED_ROLES=frozenset({'Mario','Jerry','Marusya','Farnsworth'})
ALLOWED_STAGES=frozenset({'EXECUTED_AND_INDEPENDENTLY_EVIDENCE_CHECKED','SELECTED_NOT_EXECUTED'})


def accepts(text:str)->bool:
    """Accept complete natural sentences only; never substring-match mixed requests."""
    if not isinstance(text,str):return False
    normalized=' '.join(text.casefold().strip().split())
    return normalized in QUERY_SET


def sha256(data:bytes)->str:
    return hashlib.sha256(data).hexdigest()


def _candidate_receipts(folder:Path):
    if folder.is_symlink() or not folder.is_dir():return []
    candidates=[]
    for p in folder.iterdir():
        if (p.is_file() and not p.is_symlink() and
            p.name.startswith(RECEIPT_PREFIX) and p.name.endswith(RECEIPT_SUFFIX) and
            re.fullmatch(r'GPOS_TOOL006_SHARED_BRIDGE01_UNIVERSE_[0-9a-f]{12}_Receipt\.json',p.name) and
            p.stat().st_size<=MAX_RECEIPT_BYTES):
            candidates.append(p)
    return sorted(candidates,key=lambda p:(p.stat().st_mtime_ns,p.name),reverse=True)


def _safe_read(p:Path):
    raw=p.read_bytes()
    if sha256(raw)!=FIELD_RECEIPT_PINS.get(p.name):raise ValueError('HOLD_RECEIPT_HASH_UNPINNED_OR_CHANGED')
    if len(raw)>MAX_RECEIPT_BYTES:raise ValueError('HOLD_RECEIPT_OVERSIZE')
    obj=json.loads(raw)
    if not isinstance(obj,dict):raise ValueError('HOLD_RECEIPT_NOT_OBJECT')
    # A receipt is EVIDENCE, not a signed runtime heartbeat. Fail closed on
    # incompatible schemas or impossible claims; do not turn it into authority.
    if (obj.get('schema')!='gpos/tool006-rc1-existing-frontdoor-shared-dispatch-readonly-bridge01/1' or
        obj.get('owner_route_verified')!='COPIED_TOOL006_FRONTDOOR_V2_ADDITIVE_ENTRY' or
        obj.get('scope')!='EXPLICIT_LOCAL_DISPOSABLE_TOOL006_RC1_COPY_NOT_NATIVE_CHAT' or
        obj.get('actual_autonomous_characters')!=0 or obj.get('actual_fairies')!=0 or
        obj.get('owner_gate')!='HOLD' or obj.get('install_or_release_actions')!=0 or
        obj.get('protected_source_writes')!=0 or obj.get('learning_db_writes')!=0 or
        obj.get('full_current_character_barrel_proven') is not False or
        obj.get('verified_method_count')!=1):
        raise ValueError('HOLD_UNEXPECTED_RECEIPT_CLAIMS')
    methods=obj.get('method_details')
    if not isinstance(methods,list) or len(methods)!=4:
        raise ValueError('HOLD_UNEXPECTED_CREW_EVIDENCE')
    if ({m.get('role') for m in methods if isinstance(m,dict)}!=ALLOWED_ROLES or
        any(m.get('stage') not in ALLOWED_STAGES or m.get('actual_agent') is not False
            for m in methods if isinstance(m,dict))):
        raise ValueError('HOLD_CREW_EVIDENCE_NOT_RECOGNIZED')
    executed=[m.get('role') for m in methods if m.get('stage')=='EXECUTED_AND_INDEPENDENTLY_EVIDENCE_CHECKED']
    if executed!=['Mario']:
        raise ValueError('HOLD_UNEXPECTED_METHOD_EXECUTION')
    return obj,sha256(raw)


def report(receipts:Path)->dict:
    """Current answer limited to last bounded field receipt; no live availability claims."""
    result={
        'intent':'CREW_ROLLCALL_READ_ONLY',
        'evidence_scope':'PREVIOUS_BOUNDED_V2_FIELD_RECEIPT_NOT_LIVE_CURRENT_ROSTER',
        'live_crew_status':'UNKNOWN_NOT_MONITORED',
        'complete_character_barrel':'NOT_VERIFIED',
        'current_fairy_execution':'NOT_VERIFIED',
        'new_worker_calls':0, 'protected_writes':0,
        'historical_methods':[], 'receipt':'NONE',
        'status':'HOLD_NO_QUALIFIED_LOCAL_RECEIPT',
    }
    for p in _candidate_receipts(receipts):
        try:body,sha=_safe_read(p)
        except (OSError,ValueError,json.JSONDecodeError):continue
        result['historical_methods']=[{
           'role':m['role'],
           'historical_stage':m['stage'],
           'currently_running':'NOT_PROVEN',
           'autonomous_agent':False,
        } for m in body['method_details']]
        result['receipt']=p.name
        result['receipt_sha256']=sha
        result['reported_fairy_calls_in_receipt']=body['actual_fairies']
        result['status']='BOUNDED_HISTORICAL_CREW_EVIDENCE_ONLY'
        break
    return result


def show(data:dict)->str:
    lines=[
     'GPOS CREW ROLL-CALL — READ ONLY',
     'THIS DESK: accepting your local Owner command',
     'WHO IS RUNNING RIGHT NOW: UNKNOWN (no live crew monitor)',
     'COMPLETE CURRENT CHARACTER BARREL: NOT VERIFIED in this local copy',
    ]
    if data['historical_methods']:
        lines.append('LAST VERIFIED FIELD RECEIPT — HISTORICAL, NOT LIVE:')
        for m in data['historical_methods']:
            wording='method ran in that earlier mission' if m['historical_stage']=='EXECUTED_AND_INDEPENDENTLY_EVIDENCE_CHECKED' else 'selected only, did not execute'
            lines.append('  '+m['role']+': '+wording+'; NOT PROVEN ONLINE NOW')
        lines.append('  FAIRIES: 0 executed in that receipt; current presence UNKNOWN')
        lines.append('  INDEPENDENT CHARACTER AI AGENTS: 0 in that receipt')
        lines.append('EVIDENCE: '+data['receipt']+' sha256='+data['receipt_sha256'][:12]+'...')
    else:
        lines.append('OLDER CREW EXECUTION: UNKNOWN (no matching qualified local receipt)')
    lines.extend([
      'LIMIT: A registered name, selected method or past PID does not prove live presence.',
      'NO ACTIONS: no workers called, no files written, no model or Fairy started.',
    ])
    return '\n'.join(lines)
