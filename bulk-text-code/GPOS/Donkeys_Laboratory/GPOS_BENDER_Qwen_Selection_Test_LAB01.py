"""Local acceptance and adversarial fixtures. No model inference or network."""
import copy, json, pathlib, sys, tempfile, time, uuid, hashlib
import GPOS_BENDER_Qwen_Selection_Adapter_LAB01 as a
P=pathlib.Path
cases=[]
def check(name,fn):
    fn();cases.append({'name':name,'result':'PASS'});print('PASS',name,flush=True)
def rejects(fn,reason):
    try:fn()
    except Exception as e:
        assert reason in str(e),(reason,type(e).__name__,str(e));return
    raise AssertionError('Unexpected acceptance '+reason)
def manifest(p):return {str(x.relative_to(p)):a.filehash(x) for x in p.rglob('*') if x.is_file()}
with tempfile.TemporaryDirectory(prefix='bender-qwen-lab-') as t:
    work=P(t);root=a.prepare(work,*map(P,sys.argv[1:4]));before=manifest(root);original,mod,lab=a.connect(work,work/'data')
    c=a.card(work);kind,attempt=lab.reserve(c);assert kind=='NEW';p=a.launch(work,lab,c,attempt);base=(p/'selection.json').read_bytes();obj=a.strict(base);receipt=lab.accept(c,attempt)
    check('real local child + original ledger accept',lambda: a.require(receipt['status']=='ACCEPTED_LOCAL_SYNTHETIC_EVIDENCE_SELECTION' and receipt['result']['model_mode']==a.MODE and receipt['result']['final_decision']=='HOLD_UNPROVEN_ACTION','RESULT'))
    check('one mission through job card, original Ant Farm and FIX03',lambda:a.require(obj['fix03_receipt']['original_antfarm']['mission_id']==c['mission_id']==receipt['mission_id'],'MISSION'))
    check('idempotent replay without second launch',lambda:a.require(lab.reserve(c)==('REPLAY',receipt) and lab.row(c)['launches']==1,'REPLAY'))
    check('same job changed request',lambda:rejects(lambda:lab.reserve(dict(c,scope='MUTATE')),'ID_CONTENT_COLLISION'))
    for name,change,reason in [('wrong operation',{'operation':'CSV_AUDIT'},'SCOPE_OR_SPEND'),('nonzero spend',{'additional_spend_cents':1},'SCOPE_OR_SPEND'),('bool spend',{'additional_spend_cents':False},'SCOPE_OR_SPEND'),('wrong input',{'input_sha256':'0'*64},'INPUT_OR_WORKER_PIN'),('wrong worker',{'worker_source_sha256':'0'*64},'INPUT_OR_WORKER_PIN')]:
        check(name,lambda change=change,reason=reason:rejects(lambda:lab.reserve(dict(a.card(work),**change)),reason))
    def bad(name,mut,reason):
        x=copy.deepcopy(obj);mut(x);(p/'selection.json').write_bytes(a.canon(x))
        try:check(name,lambda:rejects(lambda:lab.reserve(c),reason))
        finally:(p/'selection.json').write_bytes(base)
    bad('wrong returned job',lambda x:x['identity'].update(job_id=str(uuid.uuid4())),'RETURN_IDENTITY')
    bad('wrong attempt',lambda x:x['identity'].update(attempt_id=str(uuid.uuid4())),'ATTEMPT_OR_LAUNCH_MISMATCH')
    bad('wrong request hash',lambda x:x['identity'].update(request_sha256='0'*64),'RETURN_IDENTITY')
    bad('fake live inference',lambda x:x.update(model_mode='REAL_QWEN'),'RESULT_SCOPE')
    bad('false authority',lambda x:x['fix03_receipt'].update(final_decision='GO'),'FIX03_GATE')
    bad('tampered quote',lambda x:x['fix03_receipt']['selected_documents'][0]['evidence_lines'][0].update(quote='invented'),'SOURCE_RECONCILIATION')
    bad('fake semantic verification',lambda x:x['fix03_receipt']['citation_witness'].update(semantic_support='PASS'),'WITNESS_RECONCILIATION')
    def bad_ref(x):
        r=x['calls'][0]['reply'];j=a.strict(r['answer']);j['references'][0]['line']=99;r['answer']=a.canon(j).decode();r['reply_sha256']=a.sha(r['answer'].encode())
    bad('unadmitted model reference even with recomputed hash',bad_ref,'NOT_ADMITTED_REFERENCE')
    def valid_but_wrong(x):
        r=x['calls'][0]['reply'];j=a.strict(r['answer']);j['references']=[{'source_id':'crew','line':11}];r['answer']=a.canon(j).decode();r['reply_sha256']=a.sha(r['answer'].encode())
    bad('admitted but wrong fixed specimen selection',valid_but_wrong,'SYNTHETIC_ORACLE')
    # Tamper the accepted receipt; original verify_accepted compares full canonical bytes.
    stored=lab.row(c)['receipt'];lab.db.execute('UPDATE jobs SET receipt=? WHERE job=?',(stored.replace('NOT_APPLICABLE','PAID'),c['job_id']));lab.db.commit()
    check('committed receipt tamper',lambda:rejects(lambda:lab.reserve(c),'RECEIPT_IDENTITY_MISMATCH'))
    lab.db.execute('UPDATE jobs SET receipt=? WHERE job=?',(stored,c['job_id']));lab.db.commit()
    c2=a.card(work);_,at2=lab.reserve(c2);lab.db.execute('UPDATE jobs SET expires=? WHERE job=?',(time.time()-1,c2['job_id']));lab.db.commit()
    check('expired attempt refused before verification',lambda:rejects(lambda:lab.accept(c2,at2),'STALE_OR_INVALID_ATTEMPT'))
    check('unfinished attempt not automatically retried',lambda:rejects(lambda:lab.reserve(c2),'EXISTING_UNFINISHED_JOB'))
    # Original CSV module contract is separate and unmodified; no claim of CSV runtime retest.
    check('original CSV card still rejects Qwen operation',lambda:rejects(lambda:original.admit(c),'SCOPE_OR_PIN'))
    check('original ledger bytes unchanged',lambda:a.require(a.filehash(work/'jobcard_lab.py')==a.LEDGER_PIN,'LEDGER'))
    check('all JOIN05 donor files unchanged',lambda:a.require(manifest(root)==before and len(before)==35,'JOIN05'))
    check('FIX03 donor unchanged',lambda:a.require(a.filehash(work/'fix03_original.py')==a.FIX_PIN,'FIX03'))
    assert lab.reserve(c)==('REPLAY',receipt)
    output={'scope':'isolated local synthetic BENDER job; real local child/Ant Farm; two scripted model replies; zero actual model inference','cases':cases,'case_count':len(cases),'accepted':receipt,'artifact':obj,'original_ledger_sha256':a.LEDGER_PIN,'original_join05_archive_sha256':a.JOIN_PIN,'original_fix03_sha256':a.FIX_PIN,'candidate_sha256':a.filehash(work/'fix03_parent_candidate.py'),'adapter_sha256':a.filehash(a.__file__),'original_join05_members':len(before),'existing_lease_seconds':60,'actual_model_calls':0,'remote_transport':'NOT_RUN','commercial':'NOT_TESTED','semantic_support':'NOT_VERIFIED','authorization':False}
    P(sys.argv[4]).write_text(json.dumps(output,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');lab.db.close()
print(len(cases),'PASS')
