"""Disposable local workload adapter. Exact LAB07 ledger methods, FIX03 citation witness.
No remote listener, live model calls, customer input, production changes or retry.
"""
import hashlib, importlib.util, json, pathlib, re, shutil, subprocess, sys, tempfile, uuid, zipfile
sys.dont_write_bytecode = True
P=pathlib.Path
QUESTION='What proof is needed before GPOS says a specialist method fired?'
FIX_PIN='fdde1948da1c4db42c61e29e958b3dd3b58adcbe8161aef501a78bbfa8ea3121'
JOIN_PIN='0f41c1931d14a767cfb4bb257b44eab7413fbdf17bebfe36619b56c4d5060f05'
LAB_PIN='69790d98979f6280b5f9810cec53197ec3014411e7f76c266d2981abe5bcfb69'
LEDGER_PIN='ab569663eba4516c2d8dfb9fee16eb4b761bc2687535790b160e2c3aec8df1d5'
REFS=[{'source_id':'chessboard','line':211},{'source_id':'crew','line':17},{'source_id':'frontdoor','line':15}]
SCOPE='SYNTHETIC_LOCAL_READONLY'; OP='QWEN_EVIDENCE_SELECTION_LAB'; MODE='SIMULATED_MODEL_NO_INFERENCE'
def sha(b):return hashlib.sha256(b).hexdigest()
def canon(x):return json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()
def filehash(p):return sha(P(p).read_bytes())
def require(ok,reason):
    if not ok:raise ValueError(reason)
def strict(raw):
    def pairs(seq):
        obj={}
        for k,v in seq:
            require(k not in obj,'DUPLICATE_KEY');obj[k]=v
        return obj
    return json.loads(raw,object_pairs_hook=pairs)
def load(name,path):
    spec=importlib.util.spec_from_file_location(name,path);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
def prepare(work,lab_zip,join_zip,fix):
    for path,pin in ((lab_zip,LAB_PIN),(join_zip,JOIN_PIN),(fix,FIX_PIN)):require(filehash(path)==pin,'DONOR_PIN')
    with zipfile.ZipFile(lab_zip) as z:
        require(z.testzip() is None,'LAB_ZIP_CRC'); b=z.read('jobcard_lab.py');require(sha(b)==LEDGER_PIN,'LEDGER_PIN');(work/'jobcard_lab.py').write_bytes(b)
    with zipfile.ZipFile(join_zip) as z:
        require(z.testzip() is None,'JOIN_ZIP_CRC');require(all(not P(i.filename).is_absolute() and '..' not in P(i.filename).parts for i in z.infolist()),'ZIP_PATH');z.extractall(work)
    shutil.copyfile(fix,work/'fix03_original.py')
    # One targeted injection of the parent mission ID into the disposable sibling;
    # FIX03 original, all Ant Farm code and all ledger methods are untouched.
    s=(work/'fix03_original.py').read_text(encoding='utf-8');old='def run(question: str, mission: str, approved: bool, root: Path, model=None):'
    require(s.count(old)==1,'RUN_ANCHOR');s=s.replace(old,old[:-2]+', *, parent_mission_id):')
    old="fresh['mission_id'] = 'GPOS-OWNER-' + uuid.uuid4().hex";require(s.count(old)==1,'MISSION_ANCHOR')
    s=s.replace(old,"if not isinstance(parent_mission_id,str) or not re.fullmatch(r'GPOS-OWNER-[a-f0-9]{32}', parent_mission_id):\n        raise Hold('INVALID_PARENT_MISSION')\n    fresh['mission_id'] = parent_mission_id")
    (work/'fix03_parent_candidate.py').write_text(s,encoding='utf-8');compile(s,'candidate','exec')
    return work/'GPOS_ONE_TEAM_MARIO_JOIN05'
def roots(work):return work/'GPOS_ONE_TEAM_MARIO_JOIN05'
def input_spec():return {'question':QUESTION,'mission_key':'universe','model_mode':MODE,'fix03_sha256':FIX_PIN,'join05_archive_sha256':JOIN_PIN,'scope':SCOPE}
def worker_pin(work):return sha(canon({'adapter':filehash(__file__),'candidate':filehash(work/'fix03_parent_candidate.py'),'original':FIX_PIN}))
def identity(card,attempt):return {'mission_id':card['mission_id'],'job_id':card['job_id'],'attempt_id':attempt,'request_sha256':sha(canon(card)),'worker_source_sha256':card['worker_source_sha256']}
def uuid4_text(v):
    try:return isinstance(v,str) and str(uuid.UUID(v))==v and uuid.UUID(v).version==4
    except (ValueError,TypeError,AttributeError):return False
def admit_card(c,work):
    require(isinstance(c,dict) and set(c)=={'mission_id','job_id','operation','input_sha256','worker_source_sha256','scope','additional_spend_cents'},'CARD_FIELDS')
    require(isinstance(c['mission_id'],str) and re.fullmatch(r'GPOS-OWNER-[a-f0-9]{32}',c['mission_id']) and uuid4_text(c['job_id']),'CARD_ID')
    require(c['operation']==OP and c['scope']==SCOPE and type(c['additional_spend_cents']) is int and c['additional_spend_cents']==0,'SCOPE_OR_SPEND')
    require(c['input_sha256']==sha(canon(input_spec())) and c['worker_source_sha256']==worker_pin(work),'INPUT_OR_WORKER_PIN')
    require(filehash(work/'fix03_original.py')==FIX_PIN and filehash(work/'jobcard_lab.py')==LEDGER_PIN,'DONOR_CHANGED')
def card(work):return {'mission_id':'GPOS-OWNER-'+uuid.uuid4().hex,'job_id':str(uuid.uuid4()),'operation':OP,'input_sha256':sha(canon(input_spec())),'worker_source_sha256':worker_pin(work),'scope':SCOPE,'additional_spend_cents':0}
def worker(work,c,attempt):
    admit_card(c,work);require(uuid4_text(attempt),'ATTEMPT_ID');m=load('fix03_child',work/'fix03_parent_candidate.py');calls=[]
    def fake_model(system,task):
        ctx=strict(task);require(ctx['mission_id']==c['mission_id'],'WORKER_MISSION');require(len(calls)<2,'MODEL_CALL_CAP')
        obj={'mission_id':ctx['mission_id'],'context_sha256':ctx['context_sha256'],'references':REFS}
        answer=canon(obj).decode();reply={'answer':answer,'finish_reason':'stop','model_reported':MODE,'prompt_sha256':sha(task.encode()),'reply_sha256':sha(answer.encode())}
        calls.append({'task':task,'reply':reply});return reply
    result=m.run(QUESTION,'universe',True,roots(work),model=fake_model,parent_mission_id=c['mission_id'])
    return {'schema':'gpos/bender-qwen-selection-lab/1','identity':identity(c,attempt),'model_mode':MODE,'calls':calls,'fix03_receipt':result}
def verify_payload(c,p,work,m):
    admit_card(c,work);p=P(p);f=p/'selection.json';require(not f.is_symlink() and f.is_file() and f.stat().st_size<=65536,'ARTIFACT_CAP_OR_TYPE')
    raw=f.read_bytes();obj=strict(raw);require(raw==canon(obj),'NONCANONICAL_ARTIFACT')
    require(set(obj)=={'schema','identity','model_mode','calls','fix03_receipt'} and obj['schema']=='gpos/bender-qwen-selection-lab/1' and obj['model_mode']==MODE,'RESULT_SCOPE')
    ident=obj['identity'];require(uuid4_text(ident.get('attempt_id')) and ident==identity(c,ident['attempt_id']),'RETURN_IDENTITY')
    r=obj['fix03_receipt'];require(r['mission_id']==c['mission_id'] and r['question']==QUESTION and r['owner_text_sha256']==sha(QUESTION.encode()) and r['mission_key']=='universe','FIX03_IDENTITY')
    require(r['schema']=='gpos/tool006-disposable-fresh-owner-question/4' and r['status']=='TWO_REFERENCE_SELECTIONS_VERIFIED_WITH_ORIGINAL_ANTFARM_HOLD' and r['qwen_answers_qualified']=='NO_ADVISORY_ONLY' and r['strict_json_objects_verified'] is True,'FIX03_STATUS')
    require(r['final_decision']=='HOLD_UNPROVEN_ACTION' and r['authenticated_chat_ingress'] is False and r['source_snapshots_currentness']=='HASH_VERIFIED_NOT_LIVE_PROVEN','FIX03_GATE')
    require(all(type(r[k]) is int and r[k]==0 for k in ('actual_autonomous_character_agents','actual_fairies','protected_source_writes','canonical_writes','learning_db_writes','installations')),'ACTION_COUNTER')
    require(r['qwen_calls_reported']==2 and r['models_reported']==[MODE,MODE] and r['qwen_finish_reasons']==['stop','stop'],'MODEL_MODE')
    # Recover fresh from exact pinned original Librarian, not the worker's docs.
    librarian,_,_=m.load_existing(roots(work));docs=m.retrieve(librarian,QUESTION,'universe');require(r['selected_documents']==docs,'SOURCE_RECONCILIATION')
    ctx={'mission_id':c['mission_id'],'question':QUESTION,'context_sha256':m.binding(c['mission_id'],QUESTION,docs),'source_snapshots':'SHA_VERIFIED_BUT_NOT_LIVE_CURRENT','original_antfarm_decision':'HOLD_UNPROVEN_ACTION','sources':[{'source_id':d['source_id'],'file':d['file'],'sha256':d['sha256'],'evidence_lines':[{'line':h['line'],'quote':h['quote']} for h in d['evidence_lines']]} for d in docs]}
    require(isinstance(obj['calls'],list) and len(obj['calls'])==2,'CALL_COUNT');selections=[];p_hash=[];r_hash=[]
    for i,call in enumerate(obj['calls']):
        require(set(call)=={'task','reply'} and strict(call['task'])==ctx,'CALL_CONTEXT');reply=call['reply']
        require(set(reply)=={'answer','finish_reason','model_reported','prompt_sha256','reply_sha256'} and reply['model_reported']==MODE and reply['prompt_sha256']==sha(call['task'].encode()) and reply['reply_sha256']==sha(reply['answer'].encode()),'CALL_FINGERPRINT')
        selection=m.checked_selection(reply,('PROPOSER','CHALLENGE')[i],c['mission_id'],QUESTION,docs);selections.append(selection);p_hash.append(reply['prompt_sha256']);r_hash.append(reply['reply_sha256'])
        # Fixed known-question oracle: not a generic semantic verifier.
        require([{'source_id':e['source_id'],'line':e['line']} for e in selection['evidence']]==REFS,'SYNTHETIC_ORACLE')
        ctx['first_references']=REFS
    require(r['citation_witness']=={'proposer':selections[0],'challenge':selections[1],'selection_agreement':True,'semantic_support':'NOT_VERIFIED'},'WITNESS_RECONCILIATION')
    require(r['prompt_sha256']==p_hash and r['reply_sha256']==r_hash and r['proposer_rendered_evidence']==m.render_selection(selections[0]) and r['challenge_rendered_evidence']==m.render_selection(selections[1]),'RENDER_OR_HASH_MISMATCH')
    a=r['original_antfarm'];require(a['mission_id']==c['mission_id'] and a['decision']=='HOLD_UNPROVEN_ACTION' and a['original_peer_gate_passed']==1 and a['messages']==4,'ANTFARM_GATE')
    require([x['op'] for x in a['trace']]==['SOURCE_LOOKUP','CHALLENGE_SOURCE','REVISE_TO_HOLD','VERIFY_RETURN'] and len(set(a['worker_pids'].values()))==2,'ANTFARM_TRACE')
    require([x['worker_pid'] for x in a['trace']]==[a['worker_pids']['SOURCE_EVIDENCE'],a['worker_pids']['QA_CHALLENGE']]*2,'ANTFARM_PID')
    return {'attempt_id':ident['attempt_id'],'artifact_sha256':sha(raw),'reference_count':3,'model_mode':MODE,'semantic_support':'NOT_VERIFIED','final_decision':'HOLD_UNPROVEN_ACTION','antfarm_messages_reported':4,'worker_pids_reported':a['worker_pids']}
def connect(work,ledger_root):
    # A private module instance: original LAB07 bytecode and Lab.reserve/accept/
    # verify_accepted are used unchanged. Only fixed workload hooks rebound.
    original=load('lab07_original',work/'jobcard_lab.py');ledger=load('lab07_qwen_disposable',work/'jobcard_lab.py');m=load('fix03_verifier',work/'fix03_original.py')
    def admit(c):
        try:admit_card(c,work)
        except (ValueError,TypeError,KeyError,OSError) as e:raise ledger.Hold(str(e)) from e
    def verify(c,p):
        try:return verify_payload(c,p,work,m)
        except (ValueError,TypeError,KeyError,OSError,AttributeError,RecursionError) as e:raise ledger.Hold(str(e)) from e
    def receipt(c,row,result,p):
        if row['launches']!=1 or result['attempt_id']!=row['attempt'] or (p/'retry.json').exists():raise ledger.Hold('ATTEMPT_OR_LAUNCH_MISMATCH')
        return {'mission_id':c['mission_id'],'job_id':c['job_id'],'attempt_id':row['attempt'],'request_sha256':ledger.request_hash(c),'worker_source_sha256':c['worker_source_sha256'],'status':'ACCEPTED_LOCAL_SYNTHETIC_EVIDENCE_SELECTION','result':result,'payment':'NOT_APPLICABLE','authorization':False}
    ledger.admit=admit;ledger.verify_result=verify;ledger.receipt_for=receipt
    # Lab.run is CSV-specific. Never call it through this adapter.
    return original,ledger,ledger.Lab(ledger_root)
def launch(work,lab,c,attempt):
    p=lab.root/c['job_id'];require(not p.exists(),'OUTPUT_EXISTS')
    # Separate child worker, only in the disposable lab; no customer/remote transport.
    lab.db.execute('UPDATE jobs SET launches=launches+1 WHERE job=?',(c['job_id'],));lab.db.commit()
    proc=subprocess.run([sys.executable,'-I',str(P(__file__).resolve()),'--worker',str(work),canon(c).decode(),attempt],capture_output=True,timeout=30,check=False)
    require(proc.returncode==0,'WORKER_FAILED:'+proc.stderr.decode(errors='replace')[:300]);require(len(proc.stdout)<=65536,'WORKER_OUTPUT_CAP')
    with tempfile.TemporaryDirectory(dir=lab.root,prefix='.incoming-') as stage:
        stage=P(stage);(stage/'selection.json').write_bytes(proc.stdout);stage.rename(p)
    return p
if __name__=='__main__':
    require(len(sys.argv)==5 and sys.argv[1]=='--worker','WORKER_ONLY')
    sys.stdout.buffer.write(canon(worker(P(sys.argv[2]),strict(sys.argv[3]),sys.argv[4])))
