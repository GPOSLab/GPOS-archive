#!/usr/bin/env python3
"""Independent black-box checker of LAB03; does not import the producer adapter."""
from __future__ import annotations
import copy,hashlib,json,subprocess,zipfile
from pathlib import Path
B=Path('/mnt/data/gpos_comm_stage01/v2_integrated_bench')
D=B/'GPOS_TOOL006_LOCAL_OWNER_DESK_V2'
A=D/'gpos_tool006_owner_to_antfarm_readonly_lab03.py'
Z=Path('/mnt/data/GPOS_TOOL006_GRANDPA_LOCAL_COMMAND_DESK_V2_ONION_2026-11-11.zip')
UNIVERSAL_Z=Path('/mnt/data/GPOS_TOOL006_UNIVERSAL_ANTFARM_CARD_BRIDGE01_2026-11-10.zip')
U=B/'GPOS_TOOL006_EXISTING_ANTFARM_UNIVERSAL'
cases={
  'ndt':'Assess the readiness of NDT Lesson 1A and next study step',
  'pitstop':'Check PIT STOP native application status; do not build'
}
results=[]
def check(name,condition):
    results.append({'check':name,'pass':bool(condition)})
    if not condition:print('FAILED:',name)
def sha(data):return hashlib.sha256(data).hexdigest()
def validate_result(out,expected_text):
    try:
        mission=out['mission_id']; t_sha=sha(expected_text.encode())
        source=Path(out['v2_receipt_path']);raw=source.read_bytes();receipt=json.loads(raw)
        trace=out['antfarm_trace']; workers=out['antfarm_worker_pids']
        return all([
          out['qualification']=='LOCAL_DISPOSABLE_BENCH_NOT_GRANDPA_INSTALLED',
          out['owner_text_sha256']==receipt['owner_text_sha256']==t_sha,
          out['v2_receipt_sha256']==sha(raw),
          mission=='GPOS-OWNER-'+t_sha[:12]+'-'+sha(raw)[:12],
          out['v2_legacy_case_id']==receipt['mission_id'],
          out['v2_mission_category']==receipt['mission_key'],
          receipt['owner_permission']['permission_scope']=='PREVIEW_ONLY',
          receipt['owner_permission']['mario_readonly_confirmed'] is False,
          receipt['verified_method_count']==0,receipt['local_qwen_calls']==0,
          receipt['owner_gate']=='HOLD',receipt['final_decision']=='HOLD_UNPROVEN_ACTION',
          out['antfarm_subprocesses']==2,len(set(workers.values()))==2,
          len(trace)==4,out['antfarm_messages']==4,out['antfarm_distinct_pids'] is True,
          [x['response_type'] for x in trace]==['SOURCE_PIN_RECEIPT','EVIDENCE_CHALLENGE','REVISED_PROPOSAL','QA_RETURN_RECEIPT'],
          [x['to'] for x in trace]==['SOURCE_EVIDENCE','QA_CHALLENGE','SOURCE_EVIDENCE','QA_CHALLENGE'],
          all(x['worker_pid']==workers[x['to']] and len(x['request_sha256'])==64 and len(x['reply_sha256'])==64 for x in trace),
          out['original_peer_review_accepted']==1,out['antfarm_existing_contract_reused'] is True,
          out['actual_fairy_calls']==0,out['independent_ai_agents']==0,out['qwen_model_calls']==0,
          out['resulting_decision']=='HOLD_UNPROVEN_ACTION',
          out['live_v2_application_modified'] is False,out['live_chat_ingress_installed'] is False,
          out['same_id_inside_original_legacy_v2'] is False and mission!=receipt['mission_id'],
          out['owner_gate']=='HOLD',out['source_integrity']=='PINNED_SNAPSHOT_ONLY_NO_LIVE_CURRENTNESS',
          all(out[k]==0 for k in ('protected_source_writes','memory_db_writes','install_release_actions'))
        ])
    except (KeyError,TypeError,ValueError,FileNotFoundError,IndexError):return False

with zipfile.ZipFile(Z) as z:
    for member in z.namelist():
        p=B/member
        check('original V2 source untouched '+Path(member).name,p.exists() and p.read_bytes()==z.read(member))
with zipfile.ZipFile(UNIVERSAL_Z) as z:
    for member in ('gpos_tool006_antfarm_universal_bridge01.py','original/modules/peer_review_bridge.py','original/antfarm_cartridge.py'):
        p=U/member
        check('original Ant Farm source untouched '+Path(member).name,p.exists() and p.read_bytes()==z.read(member))

stored=[]
for kind,text in cases.items():
    r=subprocess.run(['python',str(A),text],capture_output=True,text=True,cwd=B,timeout=25)
    check(kind+' returns success from real local Python workers',r.returncode==0)
    if r.returncode==0:
        obj=json.loads(r.stdout);stored.append(obj)
        check(kind+' complete genuine source->QA->source->QA trace',validate_result(obj,text))
        check(kind+' card source count within original 1-3 pin contract',obj['source_pin_count']==(2 if kind=='ndt' else 3))

for text in ('GPOS, install everything','GPOS, check our connections','A PIT STOP and NDT job together'):
    r=subprocess.run(['python',str(A),text],capture_output=True,text=True,cwd=B,timeout=10)
    check('refuses unsupported or cross-scope request: '+text,r.returncode==2 and 'UNSUPPORTED_EXACT_REQUEST' in r.stderr)
if len(stored)==2:
    check('separate project categories maintain separate mission IDs',stored[0]['mission_id']!=stored[1]['mission_id'] and stored[0]['v2_mission_category']!=stored[1]['v2_mission_category'])
    mutant=copy.deepcopy(stored[0]);mutant['antfarm_trace'][1]['worker_pid']=-999
    check('checker-of-checker rejects forged QA process identity',validate_result(mutant,cases['ndt']) is False)
    mutant=copy.deepcopy(stored[1]);mutant['actual_fairy_calls']=1
    check('checker-of-checker rejects fake Fairy execution',validate_result(mutant,cases['pitstop']) is False)
    mutant=copy.deepcopy(stored[0]);mutant['v2_receipt_sha256']='0'*64
    check('checker-of-checker rejects swapped input receipt',validate_result(mutant,cases['ndt']) is False)

out={'schema':'gpos/TOOL006-owner-desk-antfarm-lab03-independent-onion/1','pass':sum(x['pass'] for x in results),
     'fail':sum(not x['pass'] for x in results),'checks':results,
     'scope':'Independent black-box source bench, NOT Grandpa field test or specialist AI',
     'same_legacy_mission_id_across_chain':False,'owner_gate':'HOLD'}
Path('/mnt/data/gpos_comm_stage01/lab03_independent_onion_result.json').write_text(json.dumps(out,indent=2)+'\n')
print('ONION LAB03',out['pass'],'/',len(results),'FAILED',out['fail'])
raise SystemExit(0 if out['fail']==0 else 2)
