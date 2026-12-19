#!/usr/bin/env python3
"""Disposable one-job experiment using original BENDER ledger and FIX03 loopback client.
Synthetic pub records only. No external calls, customer data or changes to installed code.
"""
import hashlib,json,pathlib,runpy,sys,tempfile,types,uuid,subprocess,time,re
P=pathlib.Path
BASE=P(r'D:\GPOS\Temp\AI_Core_Lab01')
PAC='GPOS_Bender_Pacemaker_Timing_LAB.py'; PAC_PIN='5f750aba25400eb354ccd2e0eb8e21d28a8d301ae39d2dc3c6958b839655580a'
CLIENT='GPOS_TOOL006_OWNER_QUESTION_DISPOSABLE_FIX03_2026-11-27.py'; CLIENT_PIN='fdde1948da1c4db42c61e29e958b3dd3b58adcbe8161aef501a78bbfa8ea3121'
LEDGER_PIN='ab569663eba4516c2d8dfb9fee16eb4b761bc2687535790b160e2c3aec8df1d5'
MODEL='Qwen3-4B-Q4_K_M.gguf'
CASE={'observation':'Order book total 117; accepted till receipts total 104. One order is 13. Two plausible causes: duplicate order import or valid order missing its till receipt. Neither is proven.', 'probes': [{'id':'A','cost':1,'description':'Recalculate the already reported order total.'},{'id':'B','cost':2,'description':'Retrieve order event identifiers, source receipt identifiers and import attempt identifiers for the 13-unit discrepancy.'},{'id':'C','cost':3,'description':'Review customer display names and formatting.'}], 'budget':3}
# Private evaluator fixture. Never serialized into the model request.
WITNESS={'A':{'order_total':117},'B':{'order_event_ids':['E7','E7'],'source_receipt_ids':['R7','R7'],'import_attempt_ids':['A1','A2']},'C':{'display_names_match':True}}
SYSTEM='You are an advisory investigator. Choose ONE evidence probe, not a diagnosis. The observed totals alone cannot prove a cause. Before selecting a probe, compare what each of the two plausible causes would predict for that probe. Prefer a probe whose possible observations distinguish the causes, within the stated budget; a probe that only confirms a symptom shared by both causes is less informative. Return only a JSON object with keys probe and why. probe must be A, B, or C; why is one concise sentence explaining the distinguishing value. Do not invent evidence or authorize changes.'
def need(ok,msg):
    if not ok:raise RuntimeError(msg)
def sha(b):return hashlib.sha256(b).hexdigest()
def fh(p):return sha(P(p).read_bytes())
def canon(x):return json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=True).encode()
def strict(s):
    def pairs(a):
        d={}
        for k,v in a:need(k not in d,'DUPLICATE_KEY');d[k]=v
        return d
    return json.loads(s,object_pairs_hook=pairs)
def load(base):
    need(fh(base/PAC)==PAC_PIN and fh(base/CLIENT)==CLIENT_PIN,'DONOR_PIN')
    ns=runpy.run_path(str(base/PAC));raw=ns['SOURCE'];need(sha(raw)==LEDGER_PIN,'LEDGER_PIN')
    s=raw.decode();need(s.count('time.time()+60')==1,'ANCHOR');return s.replace('time.time()+60','time.time()+240')
def task(c,a):return canon({'mission_id':c['mission_id'],'job_id':c['job_id'],'attempt_id':a,'case':CASE}).decode()
def ident(c,a):return {'mission_id':c['mission_id'],'job_id':c['job_id'],'attempt_id':a,'request_sha256':sha(canon(c))}
def parse(reply,mode):
    need(set(reply)=={'answer','model_reported','prompt_sha256','reply_sha256','finish_reason'},'REPLY_FIELDS')
    need(reply['finish_reason']=='stop','INCOMPLETE')
    need(reply['model_reported'].replace('\\','/').split('/')[-1]==(MODEL if mode=='REAL' else 'MOCK'),'MODEL')
    need(all(isinstance(reply[k],str) and re.fullmatch('[a-f0-9]{64}',reply[k]) for k in ('prompt_sha256','reply_sha256')),'HASH_FORMAT')
    obj=strict(reply['answer']);need(isinstance(obj,dict) and set(obj)=={'probe','why'},'ANSWER_FIELDS')
    need(obj['probe'] in ('A','B','C') and isinstance(obj['why'],str) and 1<=len(obj['why'].strip())<=400,'ANSWER_SCOPE');return obj

def evaluate(probe):
    w=WITNESS[probe];cost=next(p['cost'] for p in CASE['probes'] if p['id']==probe)
    # Fixture-specific witness: repeated event and receipt across distinct attempts.
    decisive=(probe=='B' and w['order_event_ids'][0]==w['order_event_ids'][1] and w['source_receipt_ids'][0]==w['source_receipt_ids'][1] and len(set(w['import_attempt_ids']))==2)
    return {'probe':probe,'cost':cost,'witness':w,'finding':'DUPLICATE_IMPORT_IN_FIXTURE' if decisive else 'HOLD_INSUFFICIENT_EVIDENCE','decisive':decisive}
def worker(base,c,a,mode):
    need(fh(base/CLIENT)==CLIENT_PIN,'CLIENT_PIN');t=task(c,a)
    if mode=='MOCK':
        answer='{"probe":"B","why":"Compare event and receipt identities."}';reply={'answer':answer,'model_reported':'MOCK','prompt_sha256':sha(t.encode()),'reply_sha256':sha(answer.encode()),'finish_reason':'stop'}
    else:
        need(mode=='REAL','MODE');client=runpy.run_path(str(base/CLIENT));reply=client['local_qwen_complete_call'](SYSTEM,t,timeout=150)
    return {'identity':ident(c,a),'mode':mode,'task_sha256':sha(t.encode()),'reply':reply}
def run(base,root,mode):
    need(fh(base/'GPOS_BENDER_Blind_Accountant_LAB01.py')=='8965b870667182ac6893295a82e2df27f4a45da83616dc7c9f257e3bdf4bd932','PARENT_PIN');code=load(base);p=root/'jobcard_lab.py';p.write_text(code,encoding='utf-8');m=types.ModuleType('bender_private');m.__file__=str(p);exec(compile(code,str(p),'exec'),m.__dict__)
    c={'mission_id':'GPOS-OWNER-'+uuid.uuid4().hex,'job_id':str(uuid.uuid4()),'operation':'BLIND_ACCOUNTANT_LAB02_'+mode,'scope':'SYNTHETIC_LOCAL_READONLY','additional_spend_cents':0,'input_sha256':sha(canon(CASE)),'worker_source_sha256':fh(__file__)}
    def admit(card):
        if card!=c or fh(__file__)!=c['worker_source_sha256'] or fh(base/CLIENT)!=CLIENT_PIN:raise m.Hold('CARD_OR_SOURCE')
    def verify(card,path):
        try:
            f=path/'result.json';need(f.stat().st_size<=65536,'CAP');raw=f.read_bytes();o=strict(raw);need(canon(o)==raw,'CANON');row=lab.row(card);a=row['attempt'];need(set(o)=={'identity','mode','task_sha256','reply'} and o['identity']==ident(card,a) and o['mode']==mode and o['task_sha256']==sha(task(card,a).encode()),'IDENTITY');v=parse(o['reply'],mode);t=task(card,a);body=json.dumps({'messages':[{'role':'system','content':SYSTEM+'\n/no_think'},{'role':'user','content':t+'\n/no_think'}],'temperature':0.0,'max_tokens':256,'stream':False},ensure_ascii=False).encode('utf-8');need(o['reply']['prompt_sha256']==sha(body if mode=='REAL' else t.encode()),'PROMPT_BINDING');return {'artifact_sha256':sha(raw),'selection':v,'evaluation':evaluate(v['probe']),'semantic_rationale':'HUMAN_REVIEW_REQUIRED'}
        except (ValueError,RuntimeError,KeyError,TypeError,OSError,AttributeError) as e:raise m.Hold(str(e)) from e
    def receipt(card,row,result,path):
        if row['launches']!=1:raise m.Hold('LAUNCH_COUNT')
        return {'identity':ident(card,row['attempt']),'status':'ACCEPTED_EXPERIMENT_'+mode,'result':result,'authorization':False,'payment':'NOT_APPLICABLE'}
    m.admit=admit;m.verify_result=verify;m.receipt_for=receipt;lab=m.Lab(root/'ledger');rec={'mode':mode,'authorization':False,'status':'HOLD','condition':'COUNTERFACTUAL_INSTRUCTION','parent_recipe_sha256':'8965b870667182ac6893295a82e2df27f4a45da83616dc7c9f257e3bdf4bd932','case':CASE,'baseline':evaluate('A'),'oracle':evaluate('B'),'model_dispatch_intent':0,'model_response_received':False,'limits':{'request':150,'worker':180,'lease':240},'limitations':['One synthetic case; hidden evaluator is same-author','Baseline is cheapest-probe heuristic, not best deterministic diagnostic','Model rationale not semantically certified','No server cancellation, remote worker, customer use or automatic requeue','FIX03 returns wire hash strings; raw HTTP bytes not independently captured']}
    try:
        status,a=lab.reserve(c);need(status=='NEW','RESERVE');rec['identity']=ident(c,a);out=lab.root/c['job_id'];out.mkdir();lab.db.execute('UPDATE jobs SET launches=1 WHERE job=?',(c['job_id'],));lab.db.commit()
        print('MISSION='+c['mission_id'],flush=True);print('WORKER_STARTED; MODE='+mode,flush=True);rec['model_dispatch_intent']=int(mode=='REAL');start=time.monotonic()
        proc=subprocess.run([sys.executable,'-I',str(P(__file__).resolve()),'--worker',str(base),canon(c).decode(),a,mode],capture_output=True,timeout=180,check=False)
        rec['worker_seconds']=round(time.monotonic()-start,3);need(rec['worker_seconds']<180,'WORKER_DEADLINE');(root/'worker.stderr').write_bytes(proc.stderr);need(proc.returncode==0,'WORKER_EXIT_'+str(proc.returncode));need(len(proc.stdout)<=65536,'WORKER_CAP');(out/'result.json').write_bytes(proc.stdout);rec['model_response_received']=mode=='REAL'
        r=lab.accept(c,a);state,r2=lab.reserve(c);need(state=='REPLAY' and r==r2,'REPLAY');need(fh(base/PAC)==PAC_PIN and fh(base/CLIENT)==CLIENT_PIN,'DONOR_CHANGED');rec.update(status='EXPERIMENT_COMPLETE',receipt=r,replay='PASS');print('RESULT='+json.dumps(r['result'],ensure_ascii=True),flush=True)
    except Exception as e:
        rec['error']=str(e);print('HOLD: '+str(e),flush=True)
    finally:
        row=lab.row(c);rec['ledger_state']=row['state'] if row else 'ABSENT';lab.db.close();f=root/'experiment_receipt.json';f.write_bytes(canon(rec)+b'\n');print('RECEIPT='+str(f));print('RECEIPT_SHA256='+fh(f));print('BENDER_BLIND_ACCOUNTANT02_'+rec['status'],flush=True)
    return rec
if __name__=='__main__':
    if len(sys.argv)==6 and sys.argv[1]=='--worker':
        sys.stdout.buffer.write(canon(worker(P(sys.argv[2]),strict(sys.argv[3]),sys.argv[4],sys.argv[5])))
    elif len(sys.argv)==3 and sys.argv[1]=='--selftest':
        base=P(sys.argv[2]);assert evaluate('A')['decisive'] is False and evaluate('B')['decisive'] is True and evaluate('C')['decisive'] is False
        with tempfile.TemporaryDirectory() as d:
            r=run(base,P(d),'MOCK');need(r['status']=='EXPERIMENT_COMPLETE','SELFTEST')
        reply={'answer':'{"probe":"B","why":"Compare event IDs."}','model_reported':'MOCK','prompt_sha256':'a'*64,'reply_sha256':'b'*64,'finish_reason':'stop'}
        for delta in ({'answer':'{"probe":"B","probe":"A","why":"x"}'},{'answer':'{"probe":"Z","why":"x"}'},{'finish_reason':'length'},{'model_reported':'wrong'},{'prompt_sha256':'bad'}):
            try:parse(dict(reply,**delta),'MOCK')
            except (RuntimeError,ValueError):pass
            else:raise RuntimeError('NEGATIVE_CONTROL_MISSED')
        print('MOCK_SELFTEST_PASS; 5 RESPONSE REFUSALS PASS')
    elif sys.argv[1:]==['--run-local-one']:
        base=BASE;load(base);root=P(tempfile.mkdtemp(prefix='BenderBlindAccountant02_',dir=base));print('LAB='+str(root),flush=True);r=run(base,root,'REAL');sys.exit(0 if r['status']=='EXPERIMENT_COMPLETE' else 1)
    else:sys.exit('HOLD: explicit local run flag required')
