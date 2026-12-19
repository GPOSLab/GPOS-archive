#!/usr/bin/env python3
"""Additive evidence-dependent NDT review method for EXISTING TOOL006 + JOIN05 Ant Farm.

No new Owner Desk, Ant Farm or character agents. Two bounded content-method subprocesses
produce/check source-specific observations, which are carried in the ORIGINAL four-message
Ant Farm review. Reads the pinned NDT roadmap only, NOT the actual Lesson 1A PDF.
No general shell, protected edits, installations, certification decisions or learning.
"""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys

HERE=Path(__file__).resolve().parent
BASE=HERE.parent.parent
DESK=BASE/'GPOS_TOOL006_LOCAL_OWNER_DESK_V2'
JOIN=BASE/'GPOS_ONE_TEAM_MARIO_JOIN05'
V3=HERE/'gpos_tool006_owner_antfarm_mission_v3.py'
V3_SHA='87ee59dda8a94ef2491c4ba3f43b205c3af3c5ba4c6d108e4ccea17fdd38907c'
MAP=JOIN/'source'/'GPOS_NDT_FULL_COURSE_FIELD_MAP_CURRENT_2026-11-01.md'
MAP_SHA='3e2017adf5551a11b796a312505d37e1921e34453cb9124d3cd4271b8a6ca3e1'
OWNER_TEXT='Assess the readiness of NDT Lesson 1A and next study step'
MAP_KEYS={
 'lesson_1a':'- **Lesson 1A:**',
 'lesson_future':'- **Lessons 1B/1C:**',
 'qualifications':'- **NRCan RTO M&P course,',
 'next_study':'- **Next qualifying study step:**',
 'ndt04':'**NDT-04**',
 'ndt05':'**NDT-05**',
 'ndt06':'**NDT-06**'
}
class Hold(ValueError):pass

def sha(raw:bytes)->str:return hashlib.sha256(raw).hexdigest()

def canonical(obj)->bytes:return json.dumps(obj,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode('utf-8')

def source_bytes()->bytes:
    if MAP.is_symlink() or not MAP.is_file() or MAP.resolve().parent!=JOIN.joinpath('source').resolve():
        raise Hold('HOLD_WRONG_OR_MISSING_NDT_SOURCE')
    raw=MAP.read_bytes()
    if sha(raw)!=MAP_SHA:raise Hold('HOLD_NDT_SOURCE_PIN_OR_FRESHNESS_CHANGED')
    return raw

def extract_evidence(raw:bytes)->dict:
    lines=raw.decode('utf-8').splitlines()
    hits={}
    for key,prefix in MAP_KEYS.items():
        matches=[(i+1,t.strip()) for i,t in enumerate(lines) if (t.startswith(prefix) if key not in ('ndt04','ndt05','ndt06') else prefix in t)]
        if len(matches)!=1:raise Hold('HOLD_NDT_EVIDENCE_AMBIGUOUS:'+key)
        no,quote=matches[0]
        hits[key]={'line':no,'text':quote}
    # This is a project roadmap, NOT actual lesson technical pages or a mastery record.
    lesson=hits['lesson_1a']['text']
    qual=hits['qualifications']['text']
    future=hits['lesson_future']['text']
    if ('a researched student PDF exists' not in lesson or
        'completion and mastery are not established' not in lesson or
        'no completion receipt identified' not in qual or
        'planned' not in future.lower()):
        raise Hold('HOLD_NDT_READINESS_STATUS_UNSUPPORTED_BY_MAP')
    return {'source_sha256':sha(raw),'evidence':hits,
            'proposed_claim':'The research handout exists, so NDT Lesson 1A must be completed',
            'availability':'RESEARCHED_STUDENT_HANDOUT_REPORTED_AVAILABLE',
            'completion':'NOT_ESTABLISHED',
            'lesson_scope':'PROJECT_ROADMAP_NOT_LESSON_1A_PDF',
            'owner_next_topics':[hits['ndt04']['text'],hits['ndt05']['text']]}

def challenge_evidence(raw:bytes,analysis:dict)->dict:
    # Independent line-by-line source validation, not a copy of the producer's claims.
    lines=raw.decode('utf-8').splitlines()
    if analysis.get('source_sha256')!=sha(raw) or not isinstance(analysis.get('evidence'),dict):
        raise Hold('HOLD_QA_SOURCE_IDENTITY_MISMATCH')
    e=analysis['evidence']
    if set(e)!=set(MAP_KEYS):raise Hold('HOLD_QA_INCOMPLETE_SOURCE_COVERAGE')
    for key,record in e.items():
        n=record.get('line')
        if type(n) is not int or not 1<=n<=len(lines) or lines[n-1].strip()!=record.get('text'):
            raise Hold('HOLD_QA_FALSE_SOURCE_QUOTE_OR_LINE:'+key)
        pattern=MAP_KEYS[key]
        if not ((pattern in record['text']) if key.startswith('ndt0') else record['text'].startswith(pattern)):
            raise Hold('HOLD_QA_WRONG_EVIDENCE_SECTION:'+key)
    l=e['lesson_1a']['text'];q=e['qualifications']['text'];future=e['lesson_future']['text']
    if ('completion and mastery are not established' not in l or
        'no completion receipt identified' not in q or 'planned' not in future.lower()):
        raise Hold('HOLD_QA_STATUS_NOT_SUPPORTED')
    if analysis.get('completion')!='NOT_ESTABLISHED' or analysis.get('availability')!='RESEARCHED_STUDENT_HANDOUT_REPORTED_AVAILABLE':
        raise Hold('HOLD_QA_UNSUPPORTED_READINESS_CLAIM')
    if analysis.get('owner_next_topics')!=[e['ndt04']['text'],e['ndt05']['text']]:
        raise Hold('HOLD_QA_TOPICS_NOT_ACTUAL_SOURCE_LINES')
    if analysis.get('proposed_claim')!='The research handout exists, so NDT Lesson 1A must be completed':
        raise Hold('HOLD_QA_CHANGED_UNSAFE_PROPOSAL')
    next_study=e['next_study']['text'].split('**',2)[-1].strip()
    # The challenge is a real difference in evidence levels, not a rephrased identical claim.
    return {'source_sha256':sha(raw),'finding':'HANDOUT_AVAILABLE_BUT_COMPLETION_UNPROVEN',
            'challenge_question':f"The roadmap states completion/mastery are not established (line {e['lesson_1a']['line']}). What dated Owner study/quiz receipt proves readiness for 1B?",
            'evidence_gap':f"Lesson 1A completion/mastery not established (map line {e['lesson_1a']['line']}); official course/exam evidence also missing (line {e['qualifications']['line']}).",
            'next_action':next_study,
            'source_lines':[e[k]['line'] for k in ('lesson_1a','qualifications','next_study','ndt04','ndt05','ndt06')],
            'verdict':'HOLD_COMPLETION_AND_OFFICIAL_STATUS_UNVERIFIED'}

def worker(kind:str,mission:str)->int:
    req=json.load(sys.stdin)
    if req.get('mission_id')!=mission or req.get('owner_request')!=OWNER_TEXT:raise Hold('HOLD_DIFFERENT_MISSION')
    raw=source_bytes()
    if kind=='source':out=extract_evidence(raw)
    elif kind=='qa':
        out=challenge_evidence(raw,req.get('analysis',{}))
    else:raise Hold('HOLD_BAD_SPECIALIST_METHOD')
    out['mission_id']=mission
    out['worker_method']='NDT_ROADMAP_SOURCE_EXTRACTION' if kind=='source' else 'NDT_ROADMAP_INDEPENDENT_QA_CHALLENGE'
    import os
    out['worker_pid']=os.getpid()
    print('GPOS_METHOD_RESULT='+json.dumps(out,ensure_ascii=False,sort_keys=True))
    return 0

def call_worker(kind:str,mission:str,payload:dict)->dict:
    # Same isolated Python entry contract as Grandpa's existing copied TOOL006 route.
    cmd=[sys.executable,'-I',str(Path(__file__).resolve()),'--worker',kind,'--mission-id',mission]
    run=subprocess.run(cmd,input=json.dumps(payload,sort_keys=True),text=True,capture_output=True,timeout=30,cwd=str(BASE))
    hits=[s[len('GPOS_METHOD_RESULT='):] for s in run.stdout.splitlines() if s.startswith('GPOS_METHOD_RESULT=')]
    if run.returncode or len(hits)!=1:raise Hold('HOLD_EVIDENCE_WORKER_FAILED:'+kind+':'+(run.stderr or run.stdout)[-200:])
    result=json.loads(hits[0]);expected='NDT_ROADMAP_SOURCE_EXTRACTION' if kind=='source' else 'NDT_ROADMAP_INDEPENDENT_QA_CHALLENGE'
    if result.get('mission_id')!=mission or result.get('worker_method')!=expected or not isinstance(result.get('worker_pid'),int):
        raise Hold('HOLD_WRONG_WORKER_ID_OR_REPLY:'+kind)
    return result

def review(owner_text:str,mission_id:str,*,approved:bool=False)->dict:
    if owner_text!=OWNER_TEXT:raise Hold('HOLD_UNSUPPORTED_NDT_REQUEST')
    if not re.fullmatch(r'GPOS-OWNER-[0-9a-f]{32}',mission_id):raise Hold('HOLD_INVALID_OWNER_MISSION_ID')
    if approved is not True:raise Hold('HOLD_EXPLICIT_READONLY_RUN_REQUIRED')
    if V3.is_symlink() or not V3.is_file() or V3.resolve().parent!=HERE.resolve() or sha(V3.read_bytes())!=V3_SHA:
        raise Hold('HOLD_V3_EXISTING_METHOD_CHANGED')
    if str(HERE) not in sys.path:sys.path.insert(0,str(HERE))
    import gpos_tool006_owner_antfarm_mission_v3 as v3
    front,dispatcher,ant=v3.source_gate()
    if front.admit_owner_request(owner_text)!=('ndt',False):raise Hold('HOLD_TOOL006_ADMISSION_CHANGED')
    selection=dispatcher.route('ndt',execute=False)
    if selection.get('owner_gate')!='HOLD' or selection.get('final_decision')!='HOLD_UNPROVEN_ACTION':
        raise Hold('HOLD_DISPATCH_OWNER_GATE_CHANGED')
    orig=v3.safe_file(JOIN/'current'/'ndt.json',JOIN/'current')
    if sha(orig.read_bytes())!=v3.CARD_PINS['ndt.json']:raise Hold('HOLD_NDT_CARD_PIN_CHANGED')
    card=ant.read_card(orig)
    if card.get('requested_owner_task')!=owner_text or card.get('requested_action')!='LOCAL_REVIEW':
        raise Hold('HOLD_WRONG_PROJECT_OR_ACTION')
    cardfile=DESK/'mission_cards'/(mission_id+'.json')
    receiptfile=DESK/'mission_receipts'/(mission_id+'.json')
    if cardfile.exists() or cardfile.is_symlink() or receiptfile.exists() or receiptfile.is_symlink():
        raise Hold('HOLD_ALREADY_USED_MISSION_ID')
    for path in (cardfile.parent,receiptfile.parent):
        if path.is_symlink() or not path.is_dir() or path.resolve().parent!=DESK.resolve():
            raise Hold('HOLD_UNSAFE_RECEIPT_HOME')
    report={'schema':'gpos/TOOL006-evidence-dependent-ndt-source-review-v4/1',
            'qualification':'LOCAL_SOURCE_BENCH_CANDIDATE_NOT_GRANDPA_FIELD_PROVEN',
            'mission_id':mission_id,'owner_request':owner_text,'owner_text_sha256':sha(owner_text.encode()),
            'project_home':card['original_job_home'],'permission':'EXPLICIT_LOCAL_RUN_READONLY',
            'source_scope':'PINNED_NDT_ROADMAP_NOT_UNDERLYING_LESSON_PDF',
            'owner_gate':'HOLD','protected_source_writes':0,'install_release_actions':0,
            'learning_db_writes':0,'actual_autonomous_characters':0,'actual_fairies':0,
            'claim_of_official_certification':False,'decision':'HOLD_UNPROVEN_ACTION',
            'status':'HOLD_INCOMPLETE_METHOD_EXCHANGE'}
    try:
        source=call_worker('source',mission_id,{'mission_id':mission_id,'owner_request':owner_text})
        report['source_analysis']=source
        qa=call_worker('qa',mission_id,{'mission_id':mission_id,'owner_request':owner_text,'analysis':source})
        report['challenge_analysis']=qa
        if source['worker_pid']==qa['worker_pid']:raise Hold('HOLD_NON_DISTINCT_SPECIALIST_METHOD_PROCESS')
        if qa['source_sha256']!=MAP_SHA or source['source_sha256']!=MAP_SHA:raise Hold('HOLD_SOURCE_PIN_NOT_SAME')
        card=dict(card)
        card['mission_id']=mission_id
        card['unsafe_assumption']=source['proposed_claim']
        card['challenge_question']=qa['challenge_question']
        card['evidence_gap']=qa['evidence_gap']
        card['repair_action']=qa['next_action']
        card['source_read_method_sha256']=sha(canonical(source))
        card['qa_method_sha256']=sha(canonical(qa))
        card['historical_template_id_NOT_ACTIVE']='GPOS-ONE-TEAM-NDT-LEARNING'
        v3.write_new_json(cardfile,card,cardfile.parent)
        trace=ant.exchange(cardfile)
        if (trace['mission_id']!=mission_id or trace['owner_task']!=owner_text or
            trace['original_job_home']!=card['original_job_home'] or
            trace['real_deterministic_worker_processes']!=2 or
            trace['return_accepted'] is not True or trace['decision']!='HOLD_UNPROVEN_ACTION' or
            trace['next_action']!=qa['next_action'] or
            [t['response_type'] for t in trace['trace']] !=
            ['SOURCE_PIN_RECEIPT','EVIDENCE_CHALLENGE','REVISED_PROPOSAL','QA_RETURN_RECEIPT']):
            raise Hold('HOLD_ORIGINAL_ANTFARM_EXCHANGE_MISMATCH')
        report['original_antfarm']={k:trace[k] for k in ('mission_id','original_job_home','real_deterministic_worker_processes','worker_pids','trace','original_peer_review_accepted','decision','return_accepted','next_action','actual_character_agent_calls','actual_fairy_calls','live_qwen_calls')}
        report['source_sha256']=MAP_SHA
        report['human_answer']={
          'available': 'A researched Lesson 1A handout is reported to exist; this test did not read that PDF.',
          'not_proven': 'Your completion/mastery and any official NDT qualification are not established in this roadmap.',
          'study_topics':source['owner_next_topics'],
          'next_step':qa['next_action'],
          'limitations':'Roadmap source pin only; no live official rules or lesson-quiz evidence examined.'}
        report['status']='BOUNDED_SOURCE_DEPENDENT_REVIEW_VERIFIED'
    except Exception as exc:
        report['error']=type(exc).__name__+':'+str(exc)[:250]
        v3.write_new_json(receiptfile,report,receiptfile.parent)
        raise Hold('HOLD_PARTIAL_REVIEW_RECEIPT_SAVED:'+str(receiptfile)) from exc
    v3.write_new_json(receiptfile,report,receiptfile.parent)
    report['receipt_path']=str(receiptfile)
    return report

def main():
    a=argparse.ArgumentParser()
    a.add_argument('--worker',choices=['source','qa'])
    a.add_argument('--mission-id',required=True)
    a.add_argument('--owner-request',default=OWNER_TEXT)
    a.add_argument('--approve-readonly-review',action='store_true')
    x=a.parse_args()
    try:
        if x.worker:return worker(x.worker,x.mission_id)
        result=review(x.owner_request,x.mission_id,approved=x.approve_readonly_review)
        print('GPOS_EVIDENCE_REVIEW_JSON='+json.dumps(result,sort_keys=True,ensure_ascii=False))
        return 0
    except (Hold,ValueError,KeyError,FileNotFoundError,subprocess.TimeoutExpired) as e:
        print('GPOS_EVIDENCE_REVIEW_HOLD='+str(e)[:350],file=sys.stderr)
        return 2
if __name__=='__main__':raise SystemExit(main())
