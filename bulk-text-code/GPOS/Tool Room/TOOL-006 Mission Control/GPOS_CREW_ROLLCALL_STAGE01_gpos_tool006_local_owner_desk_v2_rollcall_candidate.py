#!/usr/bin/env python3
"""Additive crew-status entry beside the existing V2 + Ant Farm desk (source bench).

Never replaces the old command desk. Only the roll-call is new; all other
commands pass to the pinned original V2 communication module unchanged.
"""
from __future__ import annotations
import argparse,hashlib,json,subprocess,sys
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parent
ENTRY=ROOT/'GPOS_TOOL006_SHARED_DISPATCH_BRIDGE01'/'TOOL006_LOCAL_DISPOSABLE'/'gpos_tool006_owner_crew_readonly_entry.py'
OLD=HERE/'gpos_tool006_local_owner_desk_v2_comm.py'
CREW=HERE/'gpos_tool006_crew_rollcall_readonly.py'
OLD_PIN='2a79de5e68c1ed97ab2c329ece406bd50fc64aa97d830ad66c179d52a50f977a'
ENTRY_PIN='5f64b2a4fe86f0e57a8510d833e768ab3477666795886c078ab8399d074e72e6'
CREW_PIN='c74824b3302681bdc01dc0338a31fd31471a4a0e14708f9926f0c7fd4f32fb89'

def _check(path,expect):
    if path.is_symlink() or not path.is_file() or path.resolve().parent!=HERE.resolve():
        raise ValueError('HOLD_UNSAFE_DESK_SOURCE:'+path.name)
    if hashlib.sha256(path.read_bytes()).hexdigest()!=expect:
        raise ValueError('HOLD_SOURCE_CHANGED:'+path.name)

def _imports():
    _check(OLD,OLD_PIN)
    _check(CREW,CREW_PIN)
    if str(HERE) not in sys.path:sys.path.insert(0,str(HERE))
    import gpos_tool006_local_owner_desk_v2_comm as existing
    import gpos_tool006_crew_rollcall_readonly as crew
    if Path(existing.__file__).resolve()!=OLD.resolve() or Path(crew.__file__).resolve()!=CREW.resolve():
        raise ValueError('HOLD_WRONG_DESK_IMPORT')
    return existing,crew

def handle(text:str,approve:bool=False)->int:
    try:
        existing,crew=_imports()
        if crew.accepts(text):
            if ENTRY.is_symlink() or not ENTRY.is_file() or ENTRY.resolve().parent != ENTRY.parent.resolve():
                raise ValueError('HOLD_MISSING_TOOL006_CREW_ENTRY')
            if hashlib.sha256(ENTRY.read_bytes()).hexdigest() != ENTRY_PIN:
                raise ValueError('HOLD_TOOL006_CREW_ENTRY_HASH_CHANGED')
            boot='import sys,runpy;sys.dont_write_bytecode=True;sys.path.insert(0,sys.argv[1]);sys.argv=sys.argv[2:];runpy.run_path(sys.argv[0],run_name="__main__")'
            cmd=[sys.executable,'-I','-B','-c',boot,str(ENTRY.parent),str(ENTRY),'--owner-request',text]
            proc=subprocess.run(cmd,cwd=str(ROOT),capture_output=True,text=True,timeout=20)
            lines=[l[len('GPOS_TOOL006_CREW_RESULT='):] for l in proc.stdout.splitlines() if l.startswith('GPOS_TOOL006_CREW_RESULT=')]
            if len(lines)!=1:
                raise ValueError('HOLD_TOOL006_CREW_ENTRY: '+(proc.stdout or proc.stderr)[-240:])
            data=json.loads(lines[0]); report=data['crew_result']
            if (data.get('permission')!='READ_ONLY_LOCAL_RECEIPT_REPORT' or
                data.get('owner_text_sha256')!=hashlib.sha256(text.encode('utf-8')).hexdigest() or
                data.get('worker_calls')!=0 or data.get('model_calls')!=0 or
                data.get('fairy_calls')!=0 or data.get('learning_writes')!=0 or
                data.get('source_changes')!=0 or data.get('releases')!=0 or
                data.get('live_crew_heartbeat_verified') is not False or
                data.get('complete_current_character_barrel_verified') is not False):
                raise ValueError('HOLD_CREW_REPORT_PROVENANCE_OR_PERMISSION')
            print(crew.show(report))
            return 0 if proc.returncode==0 and report.get('status')=='BOUNDED_HISTORICAL_CREW_EVIDENCE_ONLY' else 2
        return existing.handle(text,approve=approve)
    except (OSError,ValueError,ImportError,json.JSONDecodeError,subprocess.TimeoutExpired) as e:
        print('GPOS HOLD: '+str(e)[:300]);return 2

def main():
    ap=argparse.ArgumentParser(description='GPOS V2 existing desk + source-backed crew roll-call')
    ap.add_argument('--once')
    ap.add_argument('--approve-readonly',action='store_true')
    args=ap.parse_args()
    print('=== GPOS LOCAL COMMAND DESK V2 + ORIGINAL ANT FARM + CREW STATUS (CANDIDATE) ===')
    print('Crew roll-call is READ ONLY, field-receipt historical, not a live roster.')
    print('Other commands continue through the existing V2 Ant Farm desk. Type EXIT to quit.\n')
    if args.once is not None:return handle(args.once,approve=args.approve_readonly)
    has_hold=False
    while True:
        try:line=input('OWNER > ').strip()
        except (EOFError,KeyboardInterrupt):break
        if line.casefold() in ('exit','quit','bye'):break
        if line and handle(line)!=0:has_hold=True
    return 2 if has_hold else 0

if __name__=='__main__':raise SystemExit(main())
