#!/usr/bin/env python3
"""TOOL006 Slice03 additive PUMPKIN feedback gate (candidate, isolated only).

Uses the ORIGINAL Learning Runtime v0.5 to store and consult verified lab outcomes.
It does NOT change source zip/binary, intercept chats, install services, or imply an AI.
Only the existing Slice03 run_mission() may dispatch the existing worker chain.
"""
from __future__ import annotations
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import sys
import gpos_tool006_frontdoor_slice03 as s3

sys.path.insert(0, str(s3.RUNTIME_ROOT))
from gpos_learning.engine import Experience, LearningRuntime

LAB_DB = s3.ROOT/'SLICE03_LEARNING'/'learning.db'
RECEIPT = s3.ROOT/'GPOS_TOOL006_LEARNING_GATE_ACTUAL_RECEIPT.json'
MISSION_TYPE = 'slice03_source_handoff_qa'
PROJECT = 'GPOS TOOL006 Interconnection Slice03'
FAULT = 'VERIFICATION_INPUT_HASH_MISMATCH'
ROUTE = 'SOURCE_TO_LOCAL_DELIVERY'
ALLOWED_MISSION = re.compile(r'[A-Z0-9_]{8,72}\Z')

class RepeatHold(s3.Hold): pass

def digest(path: Path) -> str | None:
    return hashlib.sha256(path.read_bytes()).hexdigest() if path.exists() else None

def counted_missions(runtime: LearningRuntime):
    """Count distinct evidence-linked resolved failed attempts, not duplicate events."""
    attempts = set()
    for x in runtime.list_experiences(limit=100000):
        if (x['mission_type']==MISSION_TYPE and x['project_name']==PROJECT
                and x['route_used']==ROUTE and x['outcome_status']=='RESOLVED'
                and x['outcome_score']==-1 and x['failures']==FAULT):
            src = x.get('source_refs','')
            if src.startswith('SLICE03_QA_LAB:'):
                parts = src.split(':', 2)
                if len(parts)==3 and ALLOWED_MISSION.fullmatch(parts[1]) and re.fullmatch(r'[0-9a-f]{64}',parts[2]):
                    attempts.add(parts[1])
    return attempts

def run(text:str,*,mission_key:str, inject_qa_fault=False):
    # First: ordinary, already-qualified scope and intent admission. No learning may grant permission.
    canonical = s3.admit(text)
    if not ALLOWED_MISSION.fullmatch(mission_key):
        raise s3.Hold('HOLD_INVALID_MISSION_ID')
    if inject_qa_fault and os.environ.get('GPOS_LAB_NEGATIVE_TEST')!='1':
        raise s3.Hold('HOLD_NEGATIVE_TEST_NOT_ENABLED')
    runtime = LearningRuntime(LAB_DB)
    prior = counted_missions(runtime)
    if mission_key in prior:
        raise RepeatHold('PUMPKIN_HOLD_DUPLICATE_FAILED_MISSION')
    if inject_qa_fault and len(prior)>=2:
        raise RepeatHold('PUMPKIN_HOLD_TWO_SAME_QA_FAILURES_CHANGE_HYPOTHESIS')
    # Existing Slice03 handles worker dispatch, actual receipts, learning observation and integrity.
    worker = s3.run(canonical,mission_key=mission_key,inject_qa_fault=inject_qa_fault)
    parent_sha = digest(s3.RECEIPT)
    if worker['worker_expected_refusals']:
        # Only the original verified negative-worker receipt may supply the failure evidence.
        parent = json.loads(s3.s2.RECEIPT.read_text())
        confirmed = [r for r in parent['job_receipts'] if r['state']=='HOLD']
        if not (inject_qa_fault and parent['qa_incident_unresolved'] and len(confirmed)==1
                and parent['real_worker_expected_faults']==1):
            raise RuntimeError('QA failure not independently reconcilable: do not learn from unverified claim')
        runtime.add_experience(Experience(
            mission_type=MISSION_TYPE,project_name=PROJECT,learning_target='PROJECT',
            title='Unresolved synthetic local QA mismatch',
            context='Explicit Slice03 isolated local source handoff',
            route_used=ROUTE, outcome_status='RESOLVED', outcome_score=-1,
            outcome_text='Verified synthetic SHA mismatch refused by LAB06; support handoff unresolved',
            failures=FAULT,classification='PROJECT-SPECIFIC FACT',scope='project',
            traffic_light='ORANGE',
            source_refs=f'SLICE03_QA_LAB:{mission_key}:{parent_sha}',
            next_proof='Change failure hypothesis; do not repeat identical negative run',
        ))
    after = counted_missions(runtime)
    receipt = {'scope':'OFFLINE_DISPOSABLE_LAB_ONLY','mission_key':mission_key,
       'route':ROUTE,'before_distinct_verified_qa_failures':len(prior),
       'after_distinct_verified_qa_failures':len(after),
       'worker_successes':worker['worker_successes'],
       'worker_expected_refusals':worker['worker_expected_refusals'],
       'original_learning_runtime_v05_used':True,
       'original_slice03_worker_chain_used':True,
       'source_receipt_sha256':parent_sha,
       'native_chat_hook':False,'autonomous_ai':False,
       'decision':'ACTUAL_WORKER_DISPATCH_WITH_FEEDBACK_CHECK'}
    RECEIPT.write_text(json.dumps(receipt,indent=2,sort_keys=True)+'\n')
    return receipt

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--owner-text',required=True)
    p.add_argument('--mission-key',required=True)
    p.add_argument('--inject-qa-fault',action='store_true')
    a=p.parse_args()
    try:
        r=run(a.owner_text,mission_key=a.mission_key,inject_qa_fault=a.inject_qa_fault)
        print('GPOS_GATE',r['decision'],r['after_distinct_verified_qa_failures'],'recorded repeated QA failures')
    except (RepeatHold,s3.Hold,s3.s2.link.GateHold) as e:
        print('GPOS_GATE_HOLD',str(e));sys.exit(2)
