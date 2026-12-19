#!/usr/bin/env python3
"""Independent V2 -> TOOL006 -> original Ant Farm mission-ID QA.
This oracle inspects persisted evidence, not the developer's self-reported PASS.
"""
from __future__ import annotations
import hashlib,json,os,subprocess,sys,tempfile,uuid
from pathlib import Path

HERE=Path(__file__).resolve().parent
DESK=HERE/'GPOS_TOOL006_LOCAL_OWNER_DESK_V2'
LOCAL=HERE/'GPOS_TOOL006_SHARED_DISPATCH_BRIDGE01'/'TOOL006_LOCAL_DISPOSABLE'
JOIN=HERE/'GPOS_ONE_TEAM_MARIO_JOIN05'
sys.path.insert(0,str(DESK));sys.path.insert(0,str(LOCAL))
import gpos_tool006_local_owner_desk_v2_comm as desk
import gpos_tool006_owner_antfarm_mission_v3 as entry

NDT='Assess the readiness of NDT Lesson 1A and next study step'
PIT='Check PIT STOP native application status; do not build'
EXPECTED={NDT:('ndt','GPOS-ONE-TEAM-NDT-LEARNING','Existing GPOS NDT course research and study'),
          PIT:('pitstop','GPOS-ONE-TEAM-NATIVE-PITSTOP','Existing GPOS PIT STOP Windows native app')}
EXPECT_TYPES=['SOURCE_PIN_RECEIPT','EVIDENCE_CHALLENGE','REVISED_PROPOSAL','QA_RETURN_RECEIPT']
FILES={
    LOCAL/'gpos_tool006_frontdoor_owner_v2.py':'620e6c47073e6887ad73fc05e3b8d131d547d4fc22f57f63020bdb5a5310315a',
    LOCAL/'gpos_tool006_shared_method_entry_v2.py':'25d3fa0fb3cc270c341a21b996a68951379b9f810d62186dcdbc4a07211afbc1',
    LOCAL/'GPOS_shared_dispatch_lab01.py':'5a0ec781b10699bdd564a134ceb79bb187b7fdd680c7d743d9fc9f16cdbfce35',
    JOIN/'gpos_tool006_antfarm_universal_bridge01.py':'ad408d9e721661023655cbb23a482fe7c908efb1b33302b978dd379c82762adc',
    JOIN/'current'/'ndt.json':'22889e729d74aab0eb1b32242ff449a031d1127c26427b16c8078c5c53486f48',
    JOIN/'current'/'pitstop.json':'7eed2048dcd9df64b0c52ee60d7dfbf6ff74e8d038f56d5bbe9a5d0488df7969',
}
class AuditFail(AssertionError):pass

def insist(bool_value,label):
    if not bool_value:raise AuditFail(label)

def digest(raw):return hashlib.sha256(raw).hexdigest()

def audit_receipt(r:dict, expected_text:str, mission_id:str):
    cat,legacy,home=EXPECTED[expected_text]
    insist(r.get('schema')=='gpos/TOOL006-one-owner-mission-original-antfarm-v3/1','schema')
    insist(r.get('status')=='BOUNDED_TWO_WORKER_EXCHANGE_VERIFIED','execution-status')
    insist(r.get('mission_id')==mission_id,'top-mission-id')
    insist(r.get('owner_request')==expected_text,'exact-owner-text')
    insist(r.get('owner_text_sha256')==digest(expected_text.encode()),'owner-hash')
    insist(r.get('mission_category')==cat and r.get('project_home')==home,'project-isolation')
    insist(r.get('historical_template_id_NOT_ACTIVE')==legacy and legacy!=mission_id,'template-only')
    insist(r.get('tool006_admission',{}).get('mission_id')==mission_id,'TOOL006-admission-id')
    insist(r.get('shared_dispatch_selection',{}).get('mission_id')==mission_id,'dispatch-id')
    insist(r.get('antfarm_exchange',{}).get('mission_id')==mission_id,'AntFarm-id')
    insist(r.get('qa_return',{}).get('mission_id')==mission_id,'return-id')
    insist(r.get('qa_return',{}).get('return_home')==home,'return-home')
    insist(r.get('owner_gate')=='HOLD' and r.get('decision')=='HOLD_UNPROVEN_ACTION'==r.get('qa_return',{}).get('decision'),'owner-HOLD')
    insist(r.get('local_review_approval',{}).get('confirmed') is True,'Owner-approval')
    insist(r.get('local_review_approval',{}).get('scope')=='TWO_READONLY_ANTFARM_WORKERS','approval-scope')
    insist(all(r.get(x)==0 for x in ('protected_source_writes','install_release_actions','learning_db_writes','actual_autonomous_characters','actual_fairies')),'no-privilege-promotion')
    insist(r.get('native_chat_ingress_proven') is False and r.get('originals_modified') is False,'no-fake-deployment')
    peer=r['antfarm_exchange'];pids=peer['worker_pids']
    insist(set(pids)=={'SOURCE_EVIDENCE','QA_CHALLENGE'} and len(set(pids.values()))==2,'worker-identity')
    trace=peer['trace']
    insist([a.get('response_type') for a in trace]==EXPECT_TYPES,'4-meaningful-exchanges')
    insist([a.get('op') for a in trace]==['SOURCE_LOOKUP','CHALLENGE_SOURCE','REVISE_TO_HOLD','VERIFY_RETURN'],'ordered-handoffs')
    insist(all(a.get('worker_pid')==pids.get(a.get('to')) for a in trace),'trace-to-worker-binding')
    insist(all(len(a.get('request_sha256',''))==64 and len(a.get('reply_sha256',''))==64 for a in trace),'wire-checksums')
    source_card=JOIN/'current'/('ndt.json' if cat=='ndt' else 'pitstop.json')
    insist(r['original_card_sha256']==digest(source_card.read_bytes()),'template-source-hash')
    insist(len(peer['proven_source_pins']) in (1,2,3),'original-source-pins-exist')
    c=DESK/'mission_cards'/(mission_id+'.json')
    insist(c.is_file() and not c.is_symlink(),'real-disposable-card')
    obj=json.loads(c.read_text())
    insist(obj.get('mission_id')==mission_id,'card-mission-id')
    insist(obj.get('owner_text_sha256')==r['owner_text_sha256'],'card-owner-hash')
    insist(obj.get('requested_owner_task')==expected_text and obj.get('original_job_home')==home,'card-original-home')
    insist(obj.get('historical_template_id')==legacy,'card-template-only')
    return True

def run():
    cases=[];errors=[];outputs=[]
    def check(name,fn):
        try:fn();cases.append(name)
        except Exception as e:errors.append({'name':name,'error':type(e).__name__+':'+str(e)[:220]})
    check('PINNED_ORIGINALS_UNCHANGED',lambda:insist(all(p.is_file() and not p.is_symlink() and digest(p.read_bytes())==h for p,h in FILES.items()),'original-source-pin-failure'))
    for text in (NDT,PIT):
        mission='GPOS-OWNER-'+uuid.uuid4().hex
        def success(text=text,mission=mission):
            r=desk.send_communication(text,mission)
            saved=json.loads(Path(r['receipt_path']).read_text('utf-8'))
            audit_receipt(saved,text,mission)
            outputs.append({'owner_text':text,'mission_id':mission,'receipt':r['receipt_path'],
                            'worker_pids':saved['antfarm_exchange']['worker_pids'],
                            'trace_types':[m['response_type'] for m in saved['antfarm_exchange']['trace']]})
        check('END_TO_END_'+EXPECTED[text][0].upper(),success)
    def reject(fn):
        try:fn()
        except (entry.Hold,desk.Hold):return
        raise AuditFail('unexpected acceptance')
    check('NO_APPROVAL_NO_WORKERS',lambda:reject(lambda:entry.run_mission(NDT,'GPOS-OWNER-'+uuid.uuid4().hex,approved=False)))
    check('WRONG_OWNER_REQUEST_REJECTED',lambda:reject(lambda:entry.run_mission('GPOS, check NDT and PIT STOP','GPOS-OWNER-'+uuid.uuid4().hex,approved=True)))
    check('PROTECTED_ACTION_REJECTED',lambda:reject(lambda:entry.run_mission('Delete PIT STOP source','GPOS-OWNER-'+uuid.uuid4().hex,approved=True)))
    check('BAD_MISSION_ID_REJECTED',lambda:reject(lambda:entry.run_mission(NDT,'GPOS-OWNER-000',approved=True)))
    check('NON_FRESH_LEGACY_ID_REJECTED',lambda:reject(lambda:entry.run_mission(NDT,'GPOS-ONE-TEAM-NDT-LEARNING',approved=True)))
    if outputs:
        text=outputs[0]['owner_text'];mid=outputs[0]['mission_id']
        check('DUPLICATE_MISSION_REJECTED',lambda:reject(lambda:entry.run_mission(text,mid,approved=True)))
        def forged_receipt_id():
            r=json.loads(Path(outputs[0]['receipt']).read_text())
            r['shared_dispatch_selection']['mission_id']='GPOS-ONE-TEAM-NDT-LEARNING'
            try:audit_receipt(r,text,mid)
            except AuditFail:return
            raise AuditFail('forged-stage-mission-id-accepted')
        check('FORGED_DISPATCH_ID_DETECTED',forged_receipt_id)
        def forged_owner():
            r=json.loads(Path(outputs[0]['receipt']).read_text())
            r['owner_text_sha256']='f'*64
            try:audit_receipt(r,text,mid)
            except AuditFail:return
            raise AuditFail('forged-owner-hash-accepted')
        check('FORGED_OWNER_BINDING_DETECTED',forged_owner)
        def forged_worker():
            r=json.loads(Path(outputs[0]['receipt']).read_text())
            r['antfarm_exchange']['worker_pids']['QA_CHALLENGE']=r['antfarm_exchange']['worker_pids']['SOURCE_EVIDENCE']
            try:audit_receipt(r,text,mid)
            except AuditFail:return
            raise AuditFail('forged-worker-identity-accepted')
        check('FAKE_WORKER_IDENTITY_DETECTED',forged_worker)
        def forged_gate():
            r=json.loads(Path(outputs[0]['receipt']).read_text())
            r['owner_gate']='GREEN'
            try:audit_receipt(r,text,mid)
            except AuditFail:return
            raise AuditFail('owner-gate-promotion-accepted')
        check('FORGED_GATE_PROMOTION_DETECTED',forged_gate)
        def wrong_return():
            r=json.loads(Path(outputs[0]['receipt']).read_text())
            r['qa_return']['return_home']='Some other project'
            try:audit_receipt(r,text,mid)
            except AuditFail:return
            raise AuditFail('cross-project-return-accepted')
        check('CROSS_PROJECT_RETURN_REJECTED',wrong_return)
        def fake_fairy():
            r=json.loads(Path(outputs[0]['receipt']).read_text())
            r['actual_fairies']=1
            try:audit_receipt(r,text,mid)
            except AuditFail:return
            raise AuditFail('fake-Fairy-claim-accepted')
        check('FAKE_FAIRY_EXECUTION_REJECTED',fake_fairy)
    check('STAGED_PINNED_ORIGINALS_STILL_UNCHANGED',lambda:insist(all(digest(p.read_bytes())==h for p,h in FILES.items()),'original-source-modified'))
    return {'schema':'gpos/TOOL006-one-mission-id-independent-onion-audit/1',
            'status':'PASS' if not errors else 'HOLD','checks_passed':len(cases),
            'checks_failed':len(errors),'checks':cases,'failures':errors,
            'field_qualification':'NOT_TESTED_ON_GRANDPA',
            'full_character_agents_executed':0,'fairies_executed':0,
            'jobs':outputs,'scope':'LOCAL_DISPOSABLE_BENCH'}
if __name__=='__main__':
    result=run()
    print(json.dumps(result,indent=2,sort_keys=True))
    raise SystemExit(0 if result['status']=='PASS' else 2)
