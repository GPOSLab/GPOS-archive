#!/usr/bin/env python3
"""Deliberately weaken query semantic guard IN A DISPOSABLE COPY, then
re-pin its internal source hashes so the independent checker must detect the
behavioural regression, not merely detect changed source bytes.
"""
from pathlib import Path
import hashlib,json,re,shutil,subprocess,sys
BASE=Path(__file__).resolve().parent
MUT=BASE/'mutation_disposable'
if MUT.exists():shutil.rmtree(MUT)
MUT.mkdir()
shutil.copytree(BASE/'lab',MUT/'lab')
shutil.copy2(BASE/'QA_INDEPENDENT_ROLLCALL_ONION.py',MUT/'QA_INDEPENDENT_ROLLCALL_ONION.py')
DESK=MUT/'lab'/'GPOS_TOOL006_LOCAL_OWNER_DESK_V2'
ENTRY=MUT/'lab'/'GPOS_TOOL006_SHARED_DISPATCH_BRIDGE01'/'TOOL006_LOCAL_DISPOSABLE'/'gpos_tool006_owner_crew_readonly_entry.py'
CREW=DESK/'gpos_tool006_crew_rollcall_readonly.py'
WRAP=DESK/'gpos_tool006_local_owner_desk_v2_rollcall_candidate.py'
s=CREW.read_text()
assert 'return normalized in QUERY_SET' in s
CREW.write_text(s.replace('return normalized in QUERY_SET',"return 'who is here' in normalized"))
crew_sha=hashlib.sha256(CREW.read_bytes()).hexdigest()
entry=ENTRY.read_text()
entry=re.sub(r"CREW_PIN='[a-f0-9]{64}'",f"CREW_PIN='{crew_sha}'",entry)
ENTRY.write_text(entry)
entry_sha=hashlib.sha256(ENTRY.read_bytes()).hexdigest()
wrap=WRAP.read_text()
wrap=re.sub(r"CREW_PIN='[a-f0-9]{64}'",f"CREW_PIN='{crew_sha}'",wrap)
wrap=re.sub(r"ENTRY_PIN='[a-f0-9]{64}'",f"ENTRY_PIN='{entry_sha}'",wrap)
WRAP.write_text(wrap)
# The behaviour should now be wrong: it accepts a mixed unrelated request.
p=subprocess.run([sys.executable,'-I','-B',str(WRAP),'--once','who is here and check the weather'],capture_output=True,text=True,timeout=30)
mutation_is_real=(p.returncode==0 and 'CREW ROLL-CALL — READ ONLY' in p.stdout)
# Run same independently authored black-box checks against mutated assembly.
q=subprocess.run([sys.executable,'-I','-B',str(MUT/'QA_INDEPENDENT_ROLLCALL_ONION.py')],capture_output=True,text=True,timeout=60)
try:results=json.loads(q.stdout)
except json.JSONDecodeError:results={}
caught=any(x.get('pass') is False and 'who is here and check the weather' in x.get('name','') for x in results.get('checks',[]))
report={'schema':'gpos/checker-of-checker-crew-rollcall/1',
        'mutation_copies_originals':False,
        'source_pins_recomputed_for_mutation':True,
        'deliberately_incorrect_intent_accepted':mutation_is_real,
        'independent_checker_failed_mutant':q.returncode!=0,
        'independent_checker_caught_target_condition':caught,
        'pass':mutation_is_real and q.returncode!=0 and caught}
print(json.dumps(report,indent=2))
if not report['pass']:raise SystemExit(1)
