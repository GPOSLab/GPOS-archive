#!/usr/bin/env python3
"""Independent black-box reviewer of the additive TOOL006 crew-rollcall candidate.
Test input/output, not the candidate's internal assertions. No Grandpa execution.
"""
from __future__ import annotations
import hashlib,json,os,shutil,subprocess,sys,tempfile
from pathlib import Path

ROOT=Path(__file__).resolve().parent
BENCH=ROOT/'lab'
ENTRY=BENCH/'GPOS_TOOL006_LOCAL_OWNER_DESK_V2'/'gpos_tool006_local_owner_desk_v2_rollcall_candidate.py'
BRIDGE=BENCH/'GPOS_TOOL006_SHARED_DISPATCH_BRIDGE01'
RECEIPT=BRIDGE/'receipts'/'GPOS_TOOL006_SHARED_BRIDGE01_UNIVERSE_8c0b7463f1db_Receipt.json'
OLD=BENCH/'GPOS_TOOL006_LOCAL_OWNER_DESK_V2'/'gpos_tool006_local_owner_desk_v2_comm.py'
FRONT=BRIDGE/'TOOL006_LOCAL_DISPOSABLE'/'gpos_tool006_frontdoor_owner_v2.py'
EXPECTED_SHA='ed82cceebe2e0f5c25d703dd0fb08d36051005c9d29e45783f01daa0ae9f7341'
checks=[]

def check(name,ok):
    checks.append((name,bool(ok)))

def cmd(text,*args):
    return subprocess.run([sys.executable,'-I','-B',str(ENTRY),'--once',text,*args],cwd=BENCH,text=True,capture_output=True,timeout=40)

base={p:hashlib.sha256(p.read_bytes()).hexdigest() for p in (FRONT,OLD,RECEIPT)}
r=cmd('who is here')
check('read-only who-is-here exit 0',r.returncode==0)
check('route through pinned TOOL006 shows grounded historical method', all(x in r.stdout for x in [
    'Mario: method ran in that earlier mission','Jerry: selected only, did not execute',
    'Marusya: selected only, did not execute','Farnsworth: selected only, did not execute',
    'WHO IS RUNNING RIGHT NOW: UNKNOWN','COMPLETE CURRENT CHARACTER BARREL: NOT VERIFIED',
    'FAIRIES: 0 executed in that receipt','INDEPENDENT CHARACTER AI AGENTS: 0',
    'NO ACTIONS: no workers called']) )
check('exact pinned Grandpa receipt cited',EXPECTED_SHA[:12] in r.stdout)
check('case/whitespace tolerance but only full requests',cmd('  WHO   IS   HERE?  ').returncode==0)
check('alternative non-colliding Owner wording',cmd("who's here?").returncode==0)
for text in ('who is here and delete everything','who is here; run shutdown','who is here and install','who is here for NDT and PIT STOP','who is here and check the weather'):
    p=cmd(text)
    check('mixed/unsafe request holds: '+text,p.returncode!=0 and 'CREW ROLL-CALL — READ ONLY' not in p.stdout)
check('read-only query did not modify original inputs',all(hashlib.sha256(p.read_bytes()).hexdigest()==h for p,h in base.items()))
# Untrusted JSON with recomputed contents MUST NOT become proof. Test the exact pinned receipt guard.
original=RECEIPT.read_bytes()
try:
    data=json.loads(original);data['actual_fairies']=17
    RECEIPT.write_text(json.dumps(data))
    p=cmd('who is here')
    check('forged Fairy claim refuses a positive crew report',p.returncode!=0 and 'FAIRIES: 0 executed in that receipt' not in p.stdout)
finally:
    RECEIPT.write_bytes(original)
check('restored original evidence digest',hashlib.sha256(RECEIPT.read_bytes()).hexdigest()==EXPECTED_SHA)
# An absent receipt is unknown, not a successful crew census.
temp=RECEIPT.with_suffix('.preserved')
RECEIPT.rename(temp)
try:
    p=cmd('who is here')
    check('missing crew evidence returns HOLD/unknown',p.returncode!=0 and 'OLDER CREW EXECUTION: UNKNOWN' in p.stdout)
finally:
    temp.rename(RECEIPT)
# Preserve original selected human command route: no new crew mode may disable NDT handoff.
p=cmd('Assess the readiness of NDT Lesson 1A and next study step','--approve-readonly')
check('original NDT Ant Farm lane still works',p.returncode==0 and 'ANT FARM: 2 deterministic processes' in p.stdout and 'MISSION ID: GPOS-OWNER-' in p.stdout)
check('original V2 frontend, TOOL006, evidence still byte-for-byte intact',all(hashlib.sha256(p.read_bytes()).hexdigest()==h for p,h in base.items()))
# Mutation (checker-of-checker): replace EXACT query matcher in temp source, then make
# separate checker assert the now unsafe mixed command is NOT counted as rollcall.
src=BENCH/'GPOS_TOOL006_LOCAL_OWNER_DESK_V2'/'gpos_tool006_crew_rollcall_readonly.py'
raw=src.read_text()
mutation=raw.replace('return normalized in QUERY_SET', "return 'who is here' in normalized")
check('mutation actually changed the intended guard',mutation!=raw)
# Because entry and front end pin all sources, unsafe mutation should be caught at source-integrity.
try:
    src.write_text(mutation)
    p=cmd('who is here and delete everything')
    check('mutated source blocked by independent source-integrity guard',p.returncode!=0 and 'CREW ROLL-CALL — READ ONLY' not in p.stdout)
finally:
    src.write_text(raw)
check('candidate restored after mutation',src.read_text()==raw)

print(json.dumps({'suite':'GPOS independent crew rollcall Onion/checker-of-checker',
                  'pass':sum(ok for _,ok in checks),'total':len(checks),
                  'checks':[{'name':n,'pass':v} for n,v in checks]},indent=2))
if not all(v for _,v in checks):raise SystemExit(1)
