#!/usr/bin/env python3
"""Deliberately mutate an *independent disposable copy* of candidate to break an ID hop.
Then require independently written Onion receipt validator to reject the resulting output.
"""
from __future__ import annotations
import hashlib,json,shutil,subprocess,sys,tempfile,uuid
from pathlib import Path
HERE=Path(__file__).resolve().parent
SOURCE=HERE/'GPOS_TOOL006_SHARED_DISPATCH_BRIDGE01'/'TOOL006_LOCAL_DISPOSABLE'/'gpos_tool006_owner_antfarm_mission_v3.py'
TEXT='Assess the readiness of NDT Lesson 1A and next study step'
ORIGINAL_SHA=hashlib.sha256(SOURCE.read_bytes()).hexdigest()
with tempfile.TemporaryDirectory(prefix='gpos_onion_mutation_') as t:
  trial=Path(t)/'bench'
  shutil.copytree(HERE/'GPOS_ONE_TEAM_MARIO_JOIN05',trial/'GPOS_ONE_TEAM_MARIO_JOIN05',ignore=shutil.ignore_patterns('__pycache__','*.pyc','receipts'))
  shutil.copytree(HERE/'GPOS_TOOL006_SHARED_DISPATCH_BRIDGE01',trial/'GPOS_TOOL006_SHARED_DISPATCH_BRIDGE01',ignore=shutil.ignore_patterns('__pycache__','*.pyc','receipts'))
  shutil.copytree(HERE/'GPOS_TOOL006_LOCAL_OWNER_DESK_V2',trial/'GPOS_TOOL006_LOCAL_OWNER_DESK_V2',ignore=shutil.ignore_patterns('__pycache__','*.pyc','mission_cards','mission_receipts'))
  (trial/'GPOS_TOOL006_LOCAL_OWNER_DESK_V2'/'mission_cards').mkdir()
  (trial/'GPOS_TOOL006_LOCAL_OWNER_DESK_V2'/'mission_receipts').mkdir()
  shutil.copy2(HERE/'QA_INDEPENDENT_MISSION_ID_ONION.py',trial/'QA_INDEPENDENT_MISSION_ID_ONION.py')
  target=trial/'GPOS_TOOL006_SHARED_DISPATCH_BRIDGE01'/'TOOL006_LOCAL_DISPOSABLE'/'gpos_tool006_owner_antfarm_mission_v3.py'
  raw=target.read_text('utf8')
  before="'shared_dispatch_selection':{'mission_id':mission_id"
  after="'shared_dispatch_selection':{'mission_id':legacy_template"
  if raw.count(before)!=1:raise SystemExit('HOLD_MUTATION_NOT_APPLIED_EXACTLY_ONCE')
  target.write_text(raw.replace(before,after),'utf8')
  mid='GPOS-OWNER-'+uuid.uuid4().hex
  run=subprocess.run([sys.executable,str(target),'--owner-request',TEXT,'--owner-mission-id',mid,'--approve-readonly-review'],
      capture_output=True,text=True,timeout=60)
  if run.returncode!=0:
    raise SystemExit('HOLD_MUTANT_DID_NOT_RUN_THROUGH_REAL_ANTFARM:'+run.stdout[-400:]+run.stderr[-300:])
  receipt=trial/'GPOS_TOOL006_LOCAL_OWNER_DESK_V2'/'mission_receipts'/(mid+'.json')
  if not receipt.exists():raise SystemExit('HOLD_MUTANT_RECEIPT_ABSENT')
  checker='''import json,sys
from pathlib import Path
import QA_INDEPENDENT_MISSION_ID_ONION as checker
r=json.loads(Path(sys.argv[1]).read_text())
try:
 checker.audit_receipt(r,sys.argv[2],sys.argv[3])
except checker.AuditFail as exc:
 print('CHECKER_REJECTED:'+str(exc));raise SystemExit(0)
print('CHECKER_MISSED_REGRESSION');raise SystemExit(2)
'''
  independent=subprocess.run([sys.executable,'-c',checker,str(receipt),TEXT,mid],cwd=str(trial),capture_output=True,text=True,timeout=30)
  unchanged=hashlib.sha256(SOURCE.read_bytes()).hexdigest()==ORIGINAL_SHA
  record={'schema':'gpos/TOOL006-mission-id-checker-of-checker-mutation/1',
          'status':'PASS' if independent.returncode==0 and unchanged else 'HOLD',
          'real_original_antfarm_worker_exchange_in_mutant':run.returncode==0,
          'mutated_only_disposable_source':True,'mutation':'shared_dispatch_selection mission_id reverted to historical template',
          'independent_checker_result':independent.stdout.strip(),
          'original_candidate_unmodified':unchanged,
          'grandpa_field_tested':False}
  (HERE/'QA_MUTATION_RESULT.json').write_text(json.dumps(record,indent=2,sort_keys=True)+'\n',encoding='utf8')
  print(json.dumps(record,indent=2))
  raise SystemExit(0 if record['status']=='PASS' else 2)
