#!/usr/bin/env python3
"""GPOS existing Ant Farm: disposable, local, bidirectional TOOL-SHARING proof.

Two actual deterministic worker processes exchange evidence-backed tool requests.
No external service, independent LLM, Fairy worker, phone/production work or TOOL006 live ingress.
This is an ADDITIVE experiment in a disposable copy of the existing LAB02 cartridge.
"""
from __future__ import annotations
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import uuid
import crew_link as lab02

ROOT=Path(__file__).resolve().parent
CAPS={"SOURCE_CHECK":("source_report",),"QA_CHALLENGE":("audit_delivery",)}
MAX_BYTES=32768

class Hold(Exception): pass

def digest(x:dict)->str:
    return hashlib.sha256(json.dumps(x,sort_keys=True,separators=(',',':')).encode()).hexdigest()

def decide(facts:dict,audit:dict)->str:
    if facts.get('version_code')!=2 or facts.get('scope')!='SOURCE_ONLY_VERIFIED':
        raise Hold('SOURCE_NOT_VERIFIED')
    if audit.get('source_sha256')!=facts.get('source_sha256'):
        raise Hold('SOURCE_AUDIT_MISMATCH')
    if audit.get('fresh_delivery_proof') is not True:
        return 'HOLD__OBTAIN_FRESH_AUTHENTICATED_DELIVERY_PROOF'
    if audit.get('delivered_version_code')!=facts['version_code']:
        return 'HOLD__REPAIR_MATCHED_SOURCE_DELIVERY'
    if audit.get('native_apk_receipt') is None:
        return 'NEXT__QUALIFIED_LIL_BAKER_NATIVE_TEST_BAKE'
    return 'HOLD__NATIVE_RECEIPT_REQUIRES_SEPARATE_QA'

def handle(role:str,request:dict)->dict:
    op=request.get('op')
    if op=='CAPABILITIES':
        return {'type':'CAPABILITIES','role':role,'pid':os.getpid(),'tools':list(CAPS[role])}
    mission=lab02.inputs()
    if role=='SOURCE_CHECK':
        if op=='START':
            facts=lab02.verify_source(mission)
            return {'type':'PEER_TOOL_REQUEST','from':role,'to':'QA_CHALLENGE','tool':'audit_delivery',
                    'question':'Is the authenticated v0.2 payload actually delivered with fresh evidence?',
                    'payload':{'facts':facts}}
        if op=='EXEC_TOOL' and request.get('tool')=='source_report':
            facts=lab02.verify_source(mission)
            return {'type':'TOOL_RESULT','from':role,'tool':'source_report','facts':facts}
        if op=='INTEGRATE_AUDIT':
            result=request.get('audit',{})
            facts=lab02.verify_source(mission)
            action=decide(facts,result)
            return {'type':'REVISED_PLAN','from':role,'action':action,
                    'facts':facts,'audit':result,'return_home':mission['original_job_home'],
                    'reason':'Peer tool evidence gates actions; source-only PASS is not native build PASS'}
    if role=='QA_CHALLENGE':
        if op=='EXEC_TOOL' and request.get('tool')=='audit_delivery':
            facts=request.get('payload',{}).get('facts',{})
            spec=mission['existing_acceptance_case']['source']
            if facts.get('source_sha256')!=spec['sha256'] or facts.get('version_code')!=2:
                raise Hold('QA_REFUSED_UNPINNED_SOURCE_FACTS')
            return {'type':'PEER_TOOL_REQUEST','from':role,'to':'SOURCE_CHECK','tool':'source_report',
                    'question':'Can Source independently re-run exact zip/manifest/feature verification?',
                    'payload':{'expected_source_sha256':spec['sha256']}}
        if op=='INTEGRATE_SOURCE_PROOF':
            facts=request.get('initial_facts',{})
            source=request.get('source_result',{})
            if source.get('tool')!='source_report' or source.get('facts')!=facts:
                raise Hold('QA_SOURCE_PROOF_MISMATCH')
            observation=mission['existing_acceptance_case']['relay_observation']
            # Historical recorded observations are ALWAYS stale to present job.
            # No live authenticated delivery probe was performed in this lab.
            return {'type':'TOOL_RESULT','from':role,'tool':'audit_delivery',
                    'source_sha256':facts['source_sha256'],
                    'delivered_version_code':observation.get('served_version_code'),
                    'fresh_delivery_proof':False,'native_apk_receipt':mission['observations'].get('native_apk_receipt'),
                    'evidence_age':mission['observations'].get('relay_evidence_age'),
                    'objection':'Historical relay observations cannot qualify today\'s source delivery'}
        if op=='REVIEW_PLAN':
            plan=request.get('plan',{})
            facts=lab02.verify_source(mission)
            if plan.get('facts')!=facts or plan.get('return_home')!=mission['original_job_home']:
                raise Hold('QA_PLAN_EVIDENCE_OR_HOME_WRONG')
            expected=decide(facts,plan.get('audit',{}))
            if plan.get('action')!=expected:raise Hold('QA_PLAN_ACTION_WRONG')
            return {'type':'QA_DECISION','from':role,'status':'ACCEPTED',
                    'action':expected,'original_job_home':mission['original_job_home'],
                    'actual_AI_agents':0,'actual_Fairy_workers':0}
    raise Hold('UNADMITTED_WORKER_OPERATION')

def child_main(role):
    for line in sys.stdin:
        if len(line)>MAX_BYTES:
            print(json.dumps({'type':'HOLD','reason':'MESSAGE_TOO_LARGE','pid':os.getpid()}),flush=True);continue
        try:
            msg=json.loads(line)
            if not isinstance(msg,dict):raise Hold('JSON_MESSAGE_REQUIRED')
            res=handle(role,msg)
            res['role']=role;res['pid']=os.getpid()
        except (lab02.Hold,Hold,ValueError,KeyError,TypeError,OSError) as e:
            res={'type':'HOLD','reason':str(e),'role':role,'pid':os.getpid()}
        print(json.dumps(res,sort_keys=True),flush=True)

def run_exchange(out:Path|None=None)->dict:
    # This is local read-only in the original specimen; candidate experiment gets its own receipt.
    lab02.inputs()
    workers={};trace=[];caps={}
    try:
        for role in CAPS:
            workers[role]=subprocess.Popen([sys.executable,str(Path(__file__).resolve()),'--worker',role],
                 cwd=str(ROOT),stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.PIPE,
                 encoding='utf-8',bufsize=1)
        assert len({p.pid for p in workers.values()})==len(workers)
        def call(sender,recipient,payload):
            if recipient not in workers:raise Hold('UNKNOWN_RECIPIENT')
            p=workers[recipient]
            line=json.dumps(payload,sort_keys=True)
            if len(line)>MAX_BYTES:raise Hold('MESSAGE_TOO_LARGE')
            p.stdin.write(line+'\n');p.stdin.flush()
            result=p.stdout.readline()
            if not result:raise Hold('NO_REPLY:'+recipient)
            reply=json.loads(result)
            if reply.get('role')!=recipient or reply.get('pid')!=p.pid:raise Hold('WORKER_IDENTITY_MISMATCH')
            if reply.get('type')=='HOLD':raise Hold('WORKER_HOLD:'+recipient+':'+reply.get('reason',''))
            trace.append({'seq':len(trace)+1,'from':sender,'to':recipient,'request_op':payload['op'],
                          'reply_type':reply['type'],'request_sha256':digest(payload),'reply_sha256':digest(reply),
                          'worker_pid':p.pid,'reply':reply})
            return reply
        def peer_call(req):
            to=req.get('to');tool=req.get('tool');sender=req.get('from')
            if tool not in caps.get(to,[]):raise Hold('PEER_TOOL_NOT_ADVERTISED')
            return call(sender,to,{'op':'EXEC_TOOL','tool':tool,'payload':req.get('payload',{})})
        for role in CAPS:
            advertised=call('TOOL006',role,{'op':'CAPABILITIES'})
            if set(advertised.get('tools',[]))!=set(CAPS[role]):raise Hold('CAPABILITY_AD_MISMATCH')
            caps[role]=advertised['tools']
        initial=call('TOOL006','SOURCE_CHECK',{'op':'START'})
        if initial.get('type')!='PEER_TOOL_REQUEST':raise Hold('NO_PEER_REQUEST')
        challenge=peer_call(initial)
        if challenge.get('type')!='PEER_TOOL_REQUEST':raise Hold('NO_REVERSE_PEER_REQUEST')
        proof=peer_call(challenge)
        if proof.get('type')!='TOOL_RESULT':raise Hold('NO_SOURCE_TOOL_RESULT')
        audit=call('SOURCE_CHECK','QA_CHALLENGE',{'op':'INTEGRATE_SOURCE_PROOF',
                'initial_facts':initial['payload']['facts'],'source_result':proof})
        if audit.get('type')!='TOOL_RESULT':raise Hold('NO_QA_TOOL_RESULT')
        plan=call('QA_CHALLENGE','SOURCE_CHECK',{'op':'INTEGRATE_AUDIT','audit':audit})
        if plan.get('type')!='REVISED_PLAN':raise Hold('NO_PLAN_REVISION')
        final=call('SOURCE_CHECK','QA_CHALLENGE',{'op':'REVIEW_PLAN','plan':plan})
        if final.get('status')!='ACCEPTED':raise Hold('NO_QA_ACCEPTANCE')
        receipt={'schema':'gpos/tool006/antfarm-additive-local-tool-link-proof/1',
                 'scope':'DISPOSABLE_LOCAL_NOT_ACTIVE_CARTRIDGE','real_os_processes':len(workers),
                 'process_ids':{k:p.pid for k,p in workers.items()},'worker_messages':len(trace),
                 'peer_tool_calls':2,'two_way_peer_requests':True,'source_sha256':plan['facts']['source_sha256'],
                 'final_plan':final['action'],'return_home':final['original_job_home'],
                 'actual_independent_ai_agents':0,'external_services':0,'rdc_calls':0,
                 'fairy_worker_calls':0,'phone_builds':0,'cloud_deployments':0,
                 'unverified_delivery':True,'messages':trace}
        if out is not None:
            if out.exists() or out.is_symlink():raise Hold('RECEIPT_ALREADY_EXISTS')
            out.parent.mkdir(parents=True,exist_ok=True)
            out.write_text(json.dumps(receipt,sort_keys=True,indent=2)+'\n',encoding='utf-8')
        return receipt
    finally:
        for p in workers.values():
            if p.stdin and not p.stdin.closed:p.stdin.close()
            if p.poll() is None:
                try:p.wait(timeout=2)
                except subprocess.TimeoutExpired:p.kill();p.wait()
            if p.stdout:p.stdout.close()
            if p.stderr:p.stderr.close()

def main():
    p=argparse.ArgumentParser()
    p.add_argument('--worker',choices=list(CAPS));p.add_argument('--output',type=Path)
    a=p.parse_args()
    if a.worker:child_main(a.worker);return 0
    try:
        receipt=run_exchange(a.output)
        print(json.dumps({'status':'PASS','processes':receipt['real_os_processes'],
              'messages':receipt['worker_messages'],'peer_tools':receipt['peer_tool_calls'],
              'plan':receipt['final_plan'],'independent_ai':0},sort_keys=True))
        return 0
    except (Hold,lab02.Hold,ValueError,KeyError,TypeError) as e:
        print('GPOS_TOOL_LINK_HOLD='+str(e),file=sys.stderr);return 69

if __name__=='__main__':raise SystemExit(main())
