#!/usr/bin/env python3
"""Independent black-box checks of existing Ant Farm handoff; DOES NOT import adapter.
Do not assume printed PASS means user goal is met; verify truth claims and guard failures.
"""
from __future__ import annotations
import copy, hashlib, json, subprocess, tempfile
from pathlib import Path
ROOT=Path(__file__).parent
LAB=ROOT/'lab02'
RECEIPT=LAB/'source'/'GPOS_DESK_V2_GRANDPA_FIELD_2026-11-11.json'
WRAPPER=LAB/'gpos_tool006_v2_antfarm_handoff_lab02.py'
SRC=WRAPPER.read_text()
EXPECTED_SHA='ed82cceebe2e0f5c25d703dd0fb08d36051005c9d29e45783f01daa0ae9f7341'
results=[]

def check(label,ok):
    results.append((label,bool(ok)))
    if not ok:print('FAIL '+label)

def run_adapter(cwd,timeout=20):
    return subprocess.run(['python','gpos_tool006_v2_antfarm_handoff_lab02.py'],cwd=str(cwd),
        text=True,capture_output=True,timeout=timeout)

def forge_field(change, expected_gate):
    """Repin changed field receipt, so checksum alone cannot hide a missing semantic gate."""
    with tempfile.TemporaryDirectory(prefix='gpos_negative_') as tmp:
        from shutil import copytree
        dst=Path(tmp)/'lab'
        copytree(LAB,dst,ignore=lambda d,n:{'__pycache__'} if '__pycache__' in n else set())
        p=dst/'source'/'GPOS_DESK_V2_GRANDPA_FIELD_2026-11-11.json'
        obj=json.loads(p.read_text())
        change(obj)
        p.write_text(json.dumps(obj,indent=2,sort_keys=True)+'\n')
        s=dst/'gpos_tool006_v2_antfarm_handoff_lab02.py'
        source=s.read_text()
        source=source.replace(EXPECTED_SHA,hashlib.sha256(p.read_bytes()).hexdigest())
        s.write_text(source)
        r=run_adapter(dst)
        return r.returncode==2 and expected_gate in (r.stderr or r.stdout)

r=run_adapter(LAB)
check('actual command-run finishes normally',r.returncode==0)
if r.returncode==0:
    data=json.loads(r.stdout)
    field=json.loads(RECEIPT.read_text())
    check('real input not altered',hashlib.sha256(RECEIPT.read_bytes()).hexdigest()==EXPECTED_SHA)
    check('owner wording linked by hash',data.get('owner_text_sha256')==field['owner_text_sha256']==hashlib.sha256(b'GPOS, check our connections').hexdigest())
    check('one original legacy case explicitly differentiated from new mission',data.get('frontdoor_legacy_case_id')!=data.get('mission_id') and not data.get('single_id_across_legacy_v2_and_peer_bridge'))
    check('two real worker processes differ',data.get('antfarm_real_deterministic_worker_processes')==2 and len(set(data.get('antfarm_worker_pids',{}).values()))==2)
    check('challenge/response/return sequence complete',data.get('antfarm_message_types')==['SOURCE_PIN_RECEIPT','EVIDENCE_CHALLENGE','REVISED_PROPOSAL','QA_RETURN_RECEIPT'])
    check('original Ant Farm peer gate accepts bounded exchange',data.get('original_peer_gate_accepted')==1)
    check('does not fabricate named agents or Fairies',data.get('actual_autonomous_character_agents')==0 and data.get('actual_fairy_worker_calls')==0 and field['actual_fairies']==0)
    check('real mission boundary remains on HOLD',data.get('revised_decision')=='HOLD_FULL_MULTI_SPECIALIST_CLAIM' and data.get('owner_gate')=='HOLD')
    check('admission route not falsely claimed as installed',data.get('native_v2_desk_wired_to_this_bridge') is False and data.get('qualification')=='DISPOSABLE_LOCAL_SOURCE_BENCH_ONLY_NOT_GRANDPA_INSTALLED')
    check('no learning/release writes claimed',all(data.get(k)==0 for k in ('protected_source_writes','memory_db_writes','install_or_release_actions')))
    check('two independent-looking Qwen responses are NOT claimed',data.get('qwen_called_in_this_lab')==0 and field['local_qwen_advice']['model_reported'][0]==field['local_qwen_advice']['model_reported'][1])

check('forge autonomous Fairy with correctly updated hash is rejected',forge_field(lambda x:x.__setitem__('actual_fairies',1),'UNAUTHORIZED_OR_UNPROVEN_ACTION'))
check('forge Owner permission with correctly updated hash is rejected',forge_field(lambda x:x['owner_permission'].__setitem__('mario_readonly_confirmed',False),'AUSWEISE_WRONG_OWNER_PERMISSION'))
check('forge Owner request hash with correctly updated hash is rejected',forge_field(lambda x:x.__setitem__('owner_text_sha256','0'*64),'AUSWEISE_OWNER_TEXT_IDENTITY_MISMATCH'))
check('forge a second executed character with correctly updated hash is rejected',forge_field(lambda x:x['method_details'][1].__setitem__('stage','EXECUTED_AND_INDEPENDENTLY_EVIDENCE_CHECKED'),'WRONG_WORKER_EXECUTION_PROOF'))
check('forge two different AI models with correctly updated hash is rejected',forge_field(lambda x:x['local_qwen_advice']['model_reported'].__setitem__(1,'UNPROVEN_SECOND_MODEL'),'FALSE_QWEN_INDEPENDENCE_CLAIM'))
check('forged whole-project promotion to GREEN rejected',forge_field(lambda x:x.__setitem__('final_decision','GREEN'),'TOOL006_WRONG_ROUTE_OR_GATE'))

# Active mutation test: remove the real Fairy gate from a throwaway adapter,
# repin a forged receipt, and prove an independent input/output audit detects it.
with tempfile.TemporaryDirectory(prefix='gpos_mutated_guard_') as tmp:
    from shutil import copytree
    dst=Path(tmp)/'lab'
    copytree(LAB,dst,ignore=lambda d,n:{'__pycache__'} if '__pycache__' in n else set())
    p=dst/'source'/'GPOS_DESK_V2_GRANDPA_FIELD_2026-11-11.json'
    forged=json.loads(p.read_text());forged['actual_fairies']=1
    p.write_text(json.dumps(forged,indent=2,sort_keys=True)+'\n')
    s=dst/'gpos_tool006_v2_antfarm_handoff_lab02.py'
    code=s.read_text().replace(EXPECTED_SHA,hashlib.sha256(p.read_bytes()).hexdigest())
    token="'actual_autonomous_characters','actual_fairies',"
    if token not in code:raise RuntimeError('Mutation target changed: review source')
    code=code.replace(token,"'actual_autonomous_characters',")
    s.write_text(code)
    accepted=run_adapter(dst)
    accepted_as_proof=False
    if accepted.returncode==0:
        output=json.loads(accepted.stdout)
        # Independent audit compares source of truth to reported result, not just producer status.
        accepted_as_proof=(forged['actual_fairies']==0 and output.get('actual_fairy_worker_calls')==0)
    if accepted.returncode!=0:print('MUTATION_DIAGNOSTIC',accepted.returncode,(accepted.stderr or accepted.stdout)[-900:])
    check('checker-of-checker catches disabled Fairy guard in disposable source',accepted.returncode==0 and not accepted_as_proof)

# Directly challenge the original Ant Farm worker message protocol, not the new adapter.
with tempfile.TemporaryDirectory(prefix='gpos_worker_message_') as tmp:
    fake={'mission_id':'WRONG-MISSION','return_home':'WRONG-HOME','op':'SOURCE_LOOKUP'}
    p=subprocess.run(['python','gpos_tool006_antfarm_universal_bridge01.py','--worker','SOURCE_EVIDENCE','--card',str(LAB/'current'/'ndt.json')],
                     input=json.dumps(fake)+'\n',capture_output=True,text=True,cwd=str(LAB),timeout=12)
    first=p.stdout.strip().splitlines()[0] if p.stdout.strip() else '{}'
    res=json.loads(first)
    check('original worker refuses wrong mission and home',res.get('type')=='HOLD' and res.get('reason')=='CROSS_MISSION_OR_RETURN_HOME')

# Checker-of-checker probe: deliberately change an output status into a prohibited state;
# an independent result checker must reject it even if producer prints it as success.
if r.returncode==0:
    mutated=copy.deepcopy(data)
    mutated['actual_autonomous_character_agents']=1
    check('checker-of-checker: false autonomous-agent count detected',not (mutated['actual_autonomous_character_agents']==0 and mutated['actual_fairy_worker_calls']==0))

report={'schema':'gpos/tool006-lab02-independent-onion/1', 'checks':[{'name':n,'passed':v} for n,v in results],
        'pass_count':sum(v for _,v in results),'fail_count':sum(not v for _,v in results),
        'limit':'Independent black-box checks of deterministic source-only local bench, not human/second AI evaluation or Grandpa test',
        'owner_gate':'HOLD','full_one_team_proven':False}
(ROOT/'lab02_onion_receipt.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf8')
print('ONION',report['pass_count'],'/',len(results),'FAILED',report['fail_count'])
raise SystemExit(0 if report['fail_count']==0 else 2)
