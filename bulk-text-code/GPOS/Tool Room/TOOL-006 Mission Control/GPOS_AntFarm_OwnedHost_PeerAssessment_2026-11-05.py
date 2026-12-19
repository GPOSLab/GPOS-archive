#!/usr/bin/env python3
"""Disposable add-on to the existing GPOS Ant Farm LAB04 tool-sharing method.
Two real, deterministic processes peer-review GPOS-owned local AI host options.
No model inference, network request, host control, RDC or protected change.
"""
import json, os, pathlib, shutil, subprocess, sys, hashlib, select
from crew_tool_link_local import digest, Hold  # Reuse LAB04 original tool-broker helpers.

ORIGINAL_ZIP_SHA='182b7239fef730265e113e2a89c9d97d93252e0474dc8cc90a6a4b8b67ed1dc9'
ROLES={'HOST_RESEARCH': ['describe_candidate', 'check_local_runtime'], 'HOST_QA': ['challenge_candidate']}
HARDWARE={'host':'Grandpa / Dell Latitude 5300','source_date':'2026-10-28',
 'cpu':'i7-8665U 4-core/8-thread', 'ram_mib':8192, 'os':'Windows 10 Pro 22H2 x64',
 'source':'GPOS Grandpa 2.0 October 28 Owner hardware snapshot (Project Pasted text.txt)',
 'current_machine_reachable_proven':False,'model_server_installed_proven':False,
 'model_weights_installed_proven':False,'current_host_live_benchmark':False}
OFFLINE_MODEL_REFERENCE={'name':'Qwen3-1.7B GGUF Q4_K_M','weight_bytes_published_approx':1280000000,
 'verified_docs':'ggml-org/Qwen3-1.7B-GGUF and ggml-org/llama.cpp/tools/server/README.md',
 'installed_locally':False,'model_speed_qualified':False,'offline_inference_possible_in_principle':True}
CHECK_CMDS=['ollama','llama-server','llama-cli','llamafile','vllm','llama-run']

def inventory():
    roots=[pathlib.Path('/mnt/data'),pathlib.Path.home()/'.cache/huggingface',pathlib.Path('/home/oai/.cache/huggingface')]
    # Bounded pre-existing local files only; no network/download and no secrets.
    paths=[]
    for root in roots:
        if not root.exists():continue
        for p in root.rglob('*'):
            if p.is_file() and p.suffix.lower() in ('.gguf','.ggml','.safetensors'): paths.append(str(p))
            if len(paths)>16:break
    return {'container':'temporary ChatGPT Linux, NOT Grandpa',
      'runner_found':{c:bool(shutil.which(c)) for c in CHECK_CMDS},
      'model_weights_found_in_checked_locations':len(paths)>0,
      'checked_root_count':len(roots), 'reachable_owned_host_proven':False}

def handle(role, req):
    op=req.get('op')
    if op=='CAPABILITIES':return {'type':'CAPABILITIES','tools':ROLES[role]}
    if role=='HOST_RESEARCH':
        if op=='START':
            return {'type':'PEER_REQUEST','from':'HOST_RESEARCH','to':'HOST_QA','tool':'challenge_candidate',
                'question':'Is the existing Grandpa device ready for separate local model calls without RDC or a new service?',
                'payload':{'hardware':HARDWARE,'model_reference':OFFLINE_MODEL_REFERENCE}}
        if op=='EXEC_TOOL' and req.get('tool')=='check_local_runtime':
            return {'type':'TOOL_RESULT','tool':'check_local_runtime','facts':inventory()}
        if op=='INTEGRATE_QA':
            a=req['audit'];
            if a.get('type')!='HOST_AUDIT' or a.get('verdict')!='HOLD_NOT_REACHABLE_OR_NOT_INSTALLED':raise Hold('QA_NOT_ADMITTED')
            return {'type':'REVISED_PLAN','candidate':'Grandpa','verdict':'YELLOW_CANDIDATE_ORANGE_EXECUTION',
                'decision':'DO_NOT_INSTALL_OR_CALL_AI_YET',
                'next':'Identify a permitted non-RDC path to Grandpa and attest its current state, then request the appropriate Owner gate for a small offline local model install and bounded invocation',
                'workflow_improvement':'One local model resident; two separate serial, role-scoped inference calls via existing Ant Farm broker, with isolated histories, hashes, actual responses and Mayya challenge',
                'evidence':a,'return_home':'Existing GPOS TOOL006 Ant Farm / support Froggy v0.2'}
    if role=='HOST_QA':
        if op=='EXEC_TOOL' and req.get('tool')=='challenge_candidate':
            p=req.get('payload',{})
            if p.get('hardware')!=HARDWARE:raise Hold('HARDWARE_PROVENANCE_MISMATCH')
            if p.get('model_reference')!=OFFLINE_MODEL_REFERENCE:raise Hold('MODEL_REFERENCE_MISMATCH')
            return {'type':'PEER_REQUEST','from':'HOST_QA','to':'HOST_RESEARCH','tool':'check_local_runtime',
                'question':'Before claiming an independent AI host, show actual local runners/weights and whether the owned PC is reachable',
                'payload':{'scope':'READ_ONLY_CONTAINER_INVENTORY'}}
        if op=='INTEGRATE_INVENTORY':
            v=req.get('inventory',{})
            if v.get('type')!='TOOL_RESULT' or v.get('tool')!='check_local_runtime':raise Hold('RUNTIME_TOOL_PROOF_MISSING')
            facts=v['facts']
            if facts.get('reachable_owned_host_proven') is not False:raise Hold('HOST_REACHABILITY_UNEXPECTED')
            if any(facts['runner_found'].values()) or facts['model_weights_found_in_checked_locations']:
                raise Hold('CURRENT_ENVIRONMENT_INVENTORY_CHANGED_NEEDS_REASSESSMENT')
            return {'type':'HOST_AUDIT','verdict':'HOLD_NOT_REACHABLE_OR_NOT_INSTALLED',
                'hardware_plausible':True,'model_file_not_present':True,'grandpa_current_status':'UNVERIFIED',
                'chat_container_runtime':facts,'limitation':'No inference calls; documented hardware does not prove live reachable host',
                'constraints':['NO_RDC','NO_OUTSIDE_INFERENCE_SERVICE','NO_UNAPPROVED_INSTALL','NO_PRETEND_AGENTS']}
        if op=='REVIEW_PLAN':
            plan=req.get('plan',{})
            if plan.get('decision')!='DO_NOT_INSTALL_OR_CALL_AI_YET' or plan.get('candidate')!='Grandpa':raise Hold('UNQUALIFIED_PLAN')
            if plan.get('evidence',{}).get('verdict')!='HOLD_NOT_REACHABLE_OR_NOT_INSTALLED':raise Hold('MISSING_PEER_EVIDENCE')
            if 'separate serial' not in plan.get('workflow_improvement',''):raise Hold('RESOURCE_SAFETY_NOT_ADRESSED')
            return {'type':'QA_ACCEPTANCE','accepted':True,'next_actor':'TOOL006 Host Integration / Mario+Luigi; Mayya challenges connection proof',
                'actual_independent_model_calls':0, 'owner_gate':'PURPLE_BEFORE_LOCAL_INSTALL_OR_NEW_HOST_CONNECTION'}
    raise Hold('OPERATION_NOT_ALLOWED')

def worker(role):
    for line in sys.stdin:
        try:
            req=json.loads(line)
            if not isinstance(req,dict) or len(line)>32000:raise Hold('INVALID_REQUEST')
            res=handle(role,req); res.update({'worker_role':role,'worker_pid':os.getpid()})
        except (Hold,ValueError,TypeError,KeyError,PermissionError) as e:
            res={'type':'HOLD','reason':str(e),'worker_role':role,'worker_pid':os.getpid()}
        print(json.dumps(res,sort_keys=True),flush=True)

def run():
    workers={}; trace=[]; caps={}
    try:
        for role in ROLES:
            workers[role]=subprocess.Popen([sys.executable,str(pathlib.Path(__file__).resolve()),'--worker',role],
                cwd=str(pathlib.Path(__file__).resolve().parent),stdin=subprocess.PIPE,stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,text=True,bufsize=1)
        if len({p.pid for p in workers.values()})!=2:raise Hold('PROCESS_ID_COLLISION')
        def ask(sender,recipient,body):
            p=workers[recipient]
            if p.poll() is not None:raise Hold('PEER_NOT_RUNNING')
            p.stdin.write(json.dumps(body,sort_keys=True)+'\n');p.stdin.flush()
            ready,_,_=select.select([p.stdout],[],[],8)
            if not ready:raise Hold('PEER_TIMEOUT')
            reply=json.loads(p.stdout.readline())
            if reply.get('worker_role')!=recipient or reply.get('worker_pid')!=p.pid:raise Hold('PEER_IDENTITY_UNVERIFIED')
            if reply['type']=='HOLD':raise Hold('PEER_REFUSED_'+reply.get('reason',''))
            trace.append({'seq':len(trace)+1,'sender':sender,'recipient':recipient,'request':body,
                'reply':reply,'request_sha256':digest(body),'reply_sha256':digest(reply)})
            return reply
        for role in ROLES:
            cap=ask('TOOL006',role,{'op':'CAPABILITIES'})
            if set(cap['tools'])!=set(ROLES[role]):raise Hold('CAPABILITIES_DIFFER')
            caps[role]=cap['tools']
        first=ask('TOOL006','HOST_RESEARCH',{'op':'START'})
        if first['tool'] not in caps[first['to']]:raise Hold('INVALID_PEER_TOOL')
        challenge=ask('HOST_RESEARCH','HOST_QA',{'op':'EXEC_TOOL','tool':first['tool'],'payload':first['payload']})
        if challenge['tool'] not in caps[challenge['to']]:raise Hold('INVALID_REVERSE_PEER_TOOL')
        facts=ask('HOST_QA','HOST_RESEARCH',{'op':'EXEC_TOOL','tool':challenge['tool']})
        audit=ask('HOST_RESEARCH','HOST_QA',{'op':'INTEGRATE_INVENTORY','inventory':facts})
        plan=ask('HOST_QA','HOST_RESEARCH',{'op':'INTEGRATE_QA','audit':audit})
        verdict=ask('HOST_RESEARCH','HOST_QA',{'op':'REVIEW_PLAN','plan':plan})
        if not verdict.get('accepted'):raise Hold('NO_QA_ACCEPTANCE')
        return {'schema':'gpos.tool006.antfarm.additive-owned-host-peer-check/1',
            'date':'2026-11-05 America/Toronto','kind':'DISPOSABLE_LAB04_METHOD_EXTENSION_NOT_PRODUCTION_CARTRIDGE',
            'original_ant_farm_zip_sha256':ORIGINAL_ZIP_SHA,
            'processes':len(workers),'pids':{k:p.pid for k,p in workers.items()},
            'messages':len(trace),'peer_tool_calls':2,'decision':plan['decision'],'next':plan['next'],
            'workflow_improvement':plan['workflow_improvement'],'qa':verdict,
            'host_verdict':plan['verdict'],'supported_hardware':HARDWARE,
            'source_reference':OFFLINE_MODEL_REFERENCE,'actual_independent_model_calls':0,
            'rdc_calls':0,'outside_inference_services_called':0,'host_writes':0,
            'installs':0,'model_downloads':0,'phone_actions':0,'protected_changes':0,'receipt':trace}
    finally:
        for p in workers.values():
            if p.stdin and not p.stdin.closed:p.stdin.close()
            try:p.wait(timeout=2)
            except subprocess.TimeoutExpired:p.kill();p.wait()
            if p.stdout:p.stdout.close()
            if p.stderr:p.stderr.close()

if __name__=='__main__':
    if len(sys.argv)==3 and sys.argv[1]=='--worker' and sys.argv[2] in ROLES:worker(sys.argv[2]);raise SystemExit(0)
    if len(sys.argv)!=1:raise SystemExit(2)
    try:
        result=run();dest=pathlib.Path('/mnt/data/GPOS_AntFarm_OwnedHost_PeerAssessment_Receipt_2026-11-05.json')
        if dest.exists() or dest.is_symlink():raise Hold('RECEIPT_EXISTS')
        dest.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
        print(json.dumps({'PASS':True,'workers':result['processes'],'messages':result['messages'],
            'peer_tools':result['peer_tool_calls'],'candidate':'Grandpa','host':'UNVERIFIED','llm_calls':0},sort_keys=True))
    except (Hold,ValueError,KeyError,TypeError) as e:
        print('HOST_ASSESSMENT_HOLD='+str(e),file=sys.stderr);raise SystemExit(69)
