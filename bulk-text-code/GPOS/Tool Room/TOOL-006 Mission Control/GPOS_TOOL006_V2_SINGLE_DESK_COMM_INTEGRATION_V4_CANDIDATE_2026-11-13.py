#!/usr/bin/env python3
"""Additive V2 console with one Owner-ID -> original Ant Farm read-only lane.

This replaces no V2 files. NDT / PIT STOP exact requests use TOOL006 v3 ID handoff;
other currently supported V2 requests retain their existing, separately qualified route.
"""
from __future__ import annotations
import argparse, hashlib, json, subprocess, sys, uuid
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parent
LOCAL=ROOT/'GPOS_TOOL006_SHARED_DISPATCH_BRIDGE01'/'TOOL006_LOCAL_DISPOSABLE'
ENTRY=LOCAL/'gpos_tool006_owner_antfarm_mission_v3.py'
V2=HERE/'gpos_tool006_local_owner_desk_v2.py'
V4=LOCAL/'gpos_tool006_ndt_evidence_review_v4.py'
V4_PIN='2a313c8bd6f119018a0b26d65537ca9cbd909e375863df13a9fab4e1ced44302'
# Pinned original frontend; V2 source remains untouched.
V2_PIN='1fbdaa569bb62453001a1cd6a5cb32e8dee1dd6aee968ea05f54bfb94db57487'
V3_PIN='87ee59dda8a94ef2491c4ba3f43b205c3af3c5ba4c6d108e4ccea17fdd38907c'
EXACT={
  'Assess the readiness of NDT Lesson 1A and next study step': 'NDT',
  'Check PIT STOP native application status; do not build': 'PIT STOP',
}
class Hold(ValueError):pass

def sha(b:bytes)->str:return hashlib.sha256(b).hexdigest()

def verified():
    for p,expected,parent in ((V2,V2_PIN,HERE),(ENTRY,V3_PIN,LOCAL)):
        if p.is_symlink() or not p.is_file() or p.resolve().parent!=parent.resolve() or sha(p.read_bytes())!=expected:
            raise Hold('HOLD_SOURCE_INTEGRITY_OR_LOCATION:'+p.name)
    if str(HERE) not in sys.path:sys.path.insert(0,str(HERE))
    import gpos_tool006_local_owner_desk_v2 as prior
    if Path(prior.__file__).resolve()!=V2.resolve():raise Hold('HOLD_WRONG_ORIGINAL_V2_CONSOLE')
    return prior

def send_communication(text:str,mission_id:str)->dict:
    prior=verified()
    if text not in EXACT or not isinstance(mission_id,str) or len(mission_id)!=43 or not mission_id.startswith('GPOS-OWNER-'):
        raise Hold('HOLD_UNQUALIFIED_COMMUNICATION_ENTRY')
    prior.verified_files()
    target=HERE/'mission_receipts'/(mission_id+'.json')
    card=HERE/'mission_cards'/(mission_id+'.json')
    if target.exists() or target.is_symlink() or card.exists() or card.is_symlink():
        raise Hold('HOLD_MISSION_ALREADY_USED')
    boot='import sys,runpy;sys.path.insert(0,sys.argv[1]);sys.argv=sys.argv[2:];runpy.run_path(sys.argv[0],run_name="__main__")'
    argv=[sys.executable,'-I','-c',boot,str(LOCAL),str(ENTRY),
          '--owner-request',text,'--owner-mission-id',mission_id,'--approve-readonly-review']
    child=subprocess.run(argv,cwd=str(ROOT),capture_output=True,text=True,timeout=180)
    marker=[l[len('GPOS_OWNER_MISSION_JSON='):] for l in child.stdout.splitlines() if l.startswith('GPOS_OWNER_MISSION_JSON=')]
    if child.returncode!=0 or len(marker)!=1:
        lines=[l for l in child.stdout.splitlines() if l.startswith('GPOS_OWNER_MISSION_HOLD=')]
        raise Hold('HOLD_FROM_COPIED_TOOL006: '+(lines[-1] if lines else (child.stderr or child.stdout)[-260:]))
    try:result=json.loads(marker[0])
    except (TypeError,ValueError) as e:raise Hold('HOLD_BAD_FRONTDOOR_RESPONSE') from e
    if target.is_symlink() or not target.is_file() or target.resolve().parent!=(HERE/'mission_receipts').resolve():
        raise Hold('HOLD_NO_SAFE_MISSION_RECEIPT')
    from_file=json.loads(target.read_text('utf-8'))
    if from_file.get('status')!='BOUNDED_TWO_WORKER_EXCHANGE_VERIFIED':raise Hold('HOLD_MISSION_NOT_COMPLETED')
    result.pop('receipt_path',None)
    if result!=from_file:raise Hold('HOLD_ENTRY_AND_RECEIPT_DISAGREE')
    if (result.get('mission_id')!=mission_id or
        result.get('owner_text_sha256')!=sha(text.encode('utf-8')) or
        result.get('owner_request')!=text or
        result.get('tool006_admission',{}).get('mission_id')!=mission_id or
        result.get('shared_dispatch_selection',{}).get('mission_id')!=mission_id or
        result.get('antfarm_exchange',{}).get('mission_id')!=mission_id or
        result.get('qa_return',{}).get('mission_id')!=mission_id or
        result.get('owner_gate')!='HOLD' or
        result.get('actual_autonomous_characters')!=0 or result.get('actual_fairies')!=0 or
        result.get('protected_source_writes')!=0 or result.get('install_release_actions')!=0 or
        result.get('learning_db_writes')!=0 or result.get('decision')!='HOLD_UNPROVEN_ACTION' or
        len(result.get('antfarm_exchange',{}).get('trace',[]))!=4):
        raise Hold('HOLD_MISSION_ID_OR_PERMISSION_CHANGED_IN_HANDOFF')
    # The old template ID is historical only; confirm it cannot silently become live ID.
    if result.get('historical_template_id_NOT_ACTIVE')==mission_id:raise Hold('HOLD_LEGACY_ID_PROMOTED')
    result['receipt_path']=str(target)
    return result


def send_source_review(text:str,mission_id:str)->dict:
    verified()
    if text!='Assess the readiness of NDT Lesson 1A and next study step':
        raise Hold('HOLD_NOT_QUALIFIED_SOURCE_REVIEW')
    if V4.is_symlink() or not V4.is_file() or V4.resolve().parent!=LOCAL.resolve() or sha(V4.read_bytes())!=V4_PIN:
        raise Hold('HOLD_SOURCE_REVIEW_MODULE_INTEGRITY_OR_LOCATION')
    target=HERE/'mission_receipts'/(mission_id+'.json')
    if target.exists() or target.is_symlink():raise Hold('HOLD_MISSION_ALREADY_USED')
    boot='import sys,runpy;sys.path.insert(0,sys.argv[1]);sys.argv=sys.argv[2:];runpy.run_path(sys.argv[0],run_name="__main__")'
    argv=[sys.executable,'-I','-c',boot,str(LOCAL),str(V4),'--owner-request',text,
          '--mission-id',mission_id,'--approve-readonly-review']
    child=subprocess.run(argv,cwd=str(ROOT),capture_output=True,text=True,timeout=180)
    marker=[l[len('GPOS_EVIDENCE_REVIEW_JSON='):] for l in child.stdout.splitlines() if l.startswith('GPOS_EVIDENCE_REVIEW_JSON=')]
    if child.returncode or len(marker)!=1:
        raise Hold('HOLD_FROM_COPIED_TOOL006_EVIDENCE_REVIEW:'+(child.stderr or child.stdout)[-260:])
    result=json.loads(marker[0])
    if target.is_symlink() or not target.is_file() or target.resolve().parent!=(HERE/'mission_receipts').resolve():
        raise Hold('HOLD_NO_SOURCE_REVIEW_RECEIPT')
    rec=json.loads(target.read_text('utf-8'))
    result.pop('receipt_path',None)
    if result!=rec:raise Hold('HOLD_SOURCE_REVIEW_RECEIPT_DISAGREES')
    if (rec.get('status')!='BOUNDED_SOURCE_DEPENDENT_REVIEW_VERIFIED' or
        rec.get('mission_id')!=mission_id or rec.get('owner_text_sha256')!=sha(text.encode()) or
        rec.get('owner_gate')!='HOLD' or rec.get('actual_autonomous_characters')!=0 or
        rec.get('actual_fairies')!=0 or rec.get('decision')!='HOLD_UNPROVEN_ACTION' or
        rec.get('protected_source_writes')!=0 or rec.get('install_release_actions')!=0 or
        rec.get('learning_db_writes')!=0 or rec.get('claim_of_official_certification') is not False or
        rec.get('source_analysis',{}).get('mission_id')!=mission_id or
        rec.get('challenge_analysis',{}).get('mission_id')!=mission_id or
        rec.get('original_antfarm',{}).get('mission_id')!=mission_id):
        raise Hold('HOLD_SOURCE_REVIEW_MISSION_OR_GATE_CONFLICT')
    result['receipt_path']=str(target)
    return result

def show_source_review(out:dict):
    answer=out['human_answer']
    print('\nGPOS NDT COURSE-MAP REVIEW — SOURCE-BACKED, READ ONLY')
    print('MISSION ID: '+out['mission_id'])
    print('MATERIAL AVAILABLE: '+answer['available'])
    print('NOT PROVEN: '+answer['not_proven'])
    print('STUDY TOPICS FROM THE MAP:')
    for topic in answer['study_topics']:print('  '+topic)
    print('NEXT PRACTICAL STEP: '+answer['next_step'])
    print('QA CHALLENGE: '+out['challenge_analysis']['challenge_question'])
    print('ACTUAL WORK: two source/QA method processes + original Ant Farm communication')
    print('LIMIT: '+answer['limitations'])
    print('OWNER GATE: HOLD for certification/release/installation/learning')
    print('RECEIPT: '+out['receipt_path'])

def show_comm(out):
    print('\nMISSION ID: '+out['mission_id'])
    print('PROJECT: '+out['mission_category'].upper())
    print('ENTRY: original V2 admission, copied TOOL006 + shared source selector')
    print('ANT FARM: 2 deterministic processes, 4 meaningful read-only messages')
    methods=[m for m in out['shared_dispatch_selection']['method_stages'] if m.get('stage')=='EXECUTED_AND_INDEPENDENTLY_EVIDENCE_CHECKED']
    print('DYNAMIC CHARACTER AGENTS: 0; FAIRIES EXECUTED: 0')
    print('EXECUTED SPECIALIST METHODS IN SHARED DISPATCHER: '+str(len(methods)))
    print('CHALLENGE: '+out['qa_return']['decision']+' (broader work remains HOLD)')
    print('RECEIPT: '+out['receipt_path'])
    print('LIMIT: only two exact read-only review cards are enabled for this communication lane')

def handle(text:str,*,approve:bool=False)->int:
    try:
        prior=verified()
        if text=='Assess the readiness of NDT Lesson 1A and next study step':
            print('SELECTED: source-backed NDT roadmap evidence + independent QA + ORIGINAL Ant Farm.')
            print('SCOPE: read-only; NOT a review of the underlying Lesson 1A PDF or certification.')
            if not approve:
                try:reply=input('Type run to approve this READ-ONLY study-map review (or HOLD): ')
                except EOFError:reply=''
                if reply.strip().casefold()!='run':
                    print('HOLD: review not authorized.');return 2
            mission_id='GPOS-OWNER-'+uuid.uuid4().hex
            show_source_review(send_source_review(text,mission_id))
            return 0
        if text in EXACT:
            print('SELECTED: '+EXACT[text]+' read-only source review + two-process Ant Farm challenge.')
            print('SCOPE: no builds, releases, files replaced, Fairy execution or permanent learning.')
            if not approve:
                try:reply=input('Type RUN to authorize these two READ-ONLY Ant Farm workers (or HOLD): ')
                except EOFError:reply=''
                if reply.strip().casefold()!='run':
                    print('HOLD: review not authorized.');return 2
            mission_id='GPOS-OWNER-'+uuid.uuid4().hex
            show_comm(send_communication(text,mission_id))
            return 0
        # Keep V2's previously field-proven bounded request path, unchanged.
        print('Using original V2 route: not yet mission-ID-propagated in this category.')
        try:
            out=prior.send_to_frontdoor(text,confirmed=False)
        except prior.Hold as e:
            if 'HOLD_MARIO_READONLY_PERMISSION_REQUIRED' in str(e) and not approve:
                print('TOOL006 requests a bounded Mario read-only inspection.')
                try:ans=input('Type RUN to approve this exact inspection (or HOLD): ')
                except EOFError:ans=''
                if ans.strip().casefold()!='run':print('HOLD: inspection not authorized.');return 2
                out=prior.send_to_frontdoor(text,confirmed=True)
            else:raise
        prior.show(out)
        return 0
    except (Hold,ValueError,OSError,RuntimeError,subprocess.TimeoutExpired) as e:
        print('GPOS HOLD: '+str(e)[:400]);return 2

def main():
    ap=argparse.ArgumentParser(description='Existing V2 Owner desk with bounded Ant Farm mission-ID handoff')
    ap.add_argument('--once')
    ap.add_argument('--approve-readonly',action='store_true')
    args=ap.parse_args()
    print('=== GPOS LOCAL COMMAND DESK V2 + ANT FARM HANDOFF (ADDITIVE) ===')
    print('Mission-ID communication qualified for exact NDT/PIT STOP review texts only.')
    print('Other V2 commands retain their existing routes. No native ChatGPT message hook.')
    print('Type EXIT to finish.\n')
    if args.once is not None:return handle(args.once,approve=args.approve_readonly)
    any_hold=False
    while True:
        try: text=input('\nOWNER > ').strip()
        except (EOFError,KeyboardInterrupt):break
        if text.casefold() in ('exit','quit','bye'):break
        if text and handle(text)!=0:any_hold=True
    print('GPOS desk closed; no background process started.')
    return 2 if any_hold else 0
if __name__=='__main__':raise SystemExit(main())
