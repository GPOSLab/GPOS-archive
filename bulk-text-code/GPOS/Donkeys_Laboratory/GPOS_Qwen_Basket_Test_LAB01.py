"""Controlled local tests, no live model or Grandpa. Arguments: FIX03, JOIN05 ZIP, field receipt, PASS04 ZIP, output receipt."""
import sys, pathlib, tempfile, zipfile, json, hashlib, itertools, ast, copy, time
sys.dont_write_bytecode=True
import GPOS_Qwen_Basket_Adapter_LAB01 as b
fix,archive,field,pass04,out=map(pathlib.Path,sys.argv[1:]); m=b.load_fix03(fix)
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
assert sha(archive)=='0f41c1931d14a767cfb4bb257b44eab7413fbdf17bebfe36619b56c4d5060f05'
assert sha(pass04)=='12e45b96f0a0bdacdfcc23b0e3f9be295c4230f552d2db1de7c35be0af8390db'
assert sha(field)=='fa98698dbd785c9130e7e1cb521187470ce9d02235da298053c1efc99e466613'
orig=ast.parse(zipfile.ZipFile(pass04).read('a1/diagnostic_lab/experiment.py').decode()); cand=ast.parse(pathlib.Path(b.__file__).read_text()); f=lambda t:{x.name:ast.dump(x,include_attributes=False) for x in t.body if isinstance(x,ast.FunctionDef)}
assert all(f(orig)[k]==f(cand)[k] for k in ('policy','route'))
checks=[]; comparisons=[]; probe_rows=[]
def check(name,condition):
    assert condition,name;checks.append(name)
def hold(name,fn):
    try:fn()
    except (b.Hold,m.Hold):checks.append(name);return
    raise AssertionError(name+' incorrectly accepted')
check('exact donor policy/route AST',True)
for bits in itertools.product((False,True),repeat=3):
    expected='COMPACT' if all(bits) else 'BASELINE'; row={'bits':bits,'expected':expected}
    for mode in ('full','fixed','adaptive'):
        v=b.route(None,None,mode,reader=lambda j,a,c:('OK',*bits)[j]);check('format probe '+str(bits)+' '+mode,v['result']==expected);row[mode]=v
    probe_rows.append(row)
for mode in ('full','fixed','adaptive'):
    check('invalid intake '+mode,b.route(None,None,mode,reader=lambda *a:'INVALID')['result']=='HOLD')
    def broken(*args):raise RuntimeError('instrument unavailable')
    check('instrument exception '+mode,b.route(None,None,mode,reader=broken)['result']=='HOLD')
fr=json.loads(field.read_text()); q=fr['question']; wanted=[(e['source_id'],e['line']) for e in fr['citation_witness']['proposer']['evidence']]
with tempfile.TemporaryDirectory() as td:
    with zipfile.ZipFile(archive) as z:
        assert z.testzip() is None and all('..' not in pathlib.PurePosixPath(n).parts and not pathlib.PurePosixPath(n).is_absolute() for n in z.namelist());z.extractall(td)
    root=pathlib.Path(td)/'GPOS_ONE_TEAM_MARIO_JOIN05'; manifest=lambda:{str(p.relative_to(root)):sha(p) for p in root.rglob('*') if p.is_file()}; before=manifest(); baseline_calls=[]; compact_calls=[]
    def model(system,task):
        c=json.loads(task); is_compact='m' in c
        if is_compact:
            ids=[l[0] for d in c['sources'] for l in d['lines'] if (d['id'],l[1]) in wanted]; ans={'m':c['m'],'c':c['c'],'r':ids}; calls=compact_calls
        else:
            ans={'mission_id':c['mission_id'],'context_sha256':c['context_sha256'],'references':[{'source_id':s,'line':l} for s,l in wanted]};calls=baseline_calls
        text=b.js(ans);calls.append({'system':system,'task':task,'request_bytes':b.payload_bytes(system,task),'answer_bytes':len(text.encode()),'answer':text})
        return {'answer':text,'finish_reason':'stop','model_reported':'SIMULATED_QWEN','prompt_sha256':b.sha(task.encode()),'reply_sha256':b.sha(text.encode())}
    base=m.run(q,'universe',True,root,model=model); opt=b.run(m,q,'universe',True,root,model=model)
    check('two calls each',len(baseline_calls)==len(compact_calls)==2)
    check('actual original Ant Farm processes both runs',all(r['original_antfarm']['messages']==4 and len(set(r['original_antfarm']['worker_pids'].values()))==2 for r in (base,opt)))
    for k in ('proposer','challenge'):
        check('identical evidence '+k,base['citation_witness'][k]['evidence']==opt['citation_witness'][k]['evidence']==fr['citation_witness'][k]['evidence'])
        check('same mission and full context pin '+k,opt['citation_witness'][k]['mission_id']==opt['mission_id'] and opt['citation_witness'][k]['context_sha256']==m.binding(opt['mission_id'],q,opt['selected_documents']))
    check('mandatory HOLD and no authorization',opt['final_decision']=='HOLD_UNPROVEN_ACTION' and not opt['citation_witness']['proposer']['authorization'] and not opt['citation_witness']['challenge']['authorization'] and not opt['authenticated_chat_ingress'])
    check('semantic support remains unverified',opt['citation_witness']['semantic_support']=='NOT_VERIFIED')
    check('original donor files unchanged',manifest()==before and len(before)==35)
    check('compact selected both calls',all(t['route']['result']=='COMPACT' for t in opt['basket_candidate']['trace']))
    for i in range(2):
        x,y=baseline_calls[i],compact_calls[i]; check('smaller request '+str(i),x['request_bytes']>y['request_bytes']);check('smaller mock reply '+str(i),x['answer_bytes']>y['answer_bytes']);comparisons.append({'stage':('proposer','challenge')[i],'baseline_request_bytes':x['request_bytes'],'compact_request_bytes':y['request_bytes'],'baseline_mock_answer_bytes':x['answer_bytes'],'compact_mock_answer_bytes':y['answer_bytes']})
    c=b.Compact(baseline_calls[0]['system'],baseline_calls[0]['task']); raw={'m':c.ctx['mission_id'],'c':c.ctx['context_sha256'],'r':[1,2,4]}; rep={'answer':b.js(raw),'finish_reason':'stop','prompt_sha256':'a'*64,'reply_sha256':'b'*64}
    check('valid alias expands exactly',json.loads(c.translate(rep)[0]['answer'])['references']==[c.refs[i] for i in [1,2,4]])
    for name,mut in [('wrong mission',{'m':'wrong'}),('wrong context',{'c':'0'*64}),('unknown alias',{'r':[99]}),('duplicate alias',{'r':[1,1]}),('boolean alias',{'r':[True]}),('float alias',{'r':[1.0]}),('empty aliases',{'r':[]}),('extra claim',{'claim':'done'})]:
        hold(name,lambda mut=mut:c.translate({**rep,'answer':b.js({**raw,**mut})}))
    for name,value in [('truncated JSON',rep['answer'][:-1]),('trailing text',rep['answer']+' DONE'),('duplicate key',rep['answer'][:-1]+',"m":"wrong"}'),('two objects',rep['answer']*2)]:hold(name,lambda value=value:c.translate({**rep,'answer':value}))
    hold('non-stop finish',lambda:c.translate({**rep,'finish_reason':'length'}))
    hold('missing approval',lambda:b.run(m,q,'universe',False,root,model=model))
    hold('action request',lambda:b.run(m,'Install the application now','universe',True,root,model=model))
    # Negative model response must not silently retry via baseline.
    n=[]
    def bad(system,task):n.append(1);return {**rep,'answer':'broken'}
    hold('no retry on compact invalid model response',lambda:b.run(m,q,'universe',True,root,model=bad));check('one rejected call only',len(n)==1)
    # Known non-beneficial encoding may use untouched original protocol once.
    origprobe=b.Compact.probe
    try:
        b.Compact.probe=lambda self,j,a,c:False if j==2 else origprobe(self,j,a,c)
        bb=b.Bridge(model); n0=len(baseline_calls); ans=bb(baseline_calls[0]['system'],baseline_calls[0]['task']);check('baseline route when no request gain',len(baseline_calls)==n0+1 and bb.trace[0]['route']['result']=='BASELINE' and 'mission_id' in json.loads(ans['answer']))
    finally:b.Compact.probe=origprobe
    check('no protected bytes modified after negatives',manifest()==before)
summary={mode:{'probes':sum(len(r[mode]['trace']) for r in probe_rows),'modeled_cost':sum(r[mode]['cost'] for r in probe_rows)} for mode in ('full','fixed','adaptive')}
receipt={'scope':'local same-author fixtures; no native Qwen, no remote, no Grandpa or BENDER changes','passed':len(checks),'checks':checks,'donor_pin':sha(pass04),'fix03_pin':sha(fix),'original_field_receipt_pin':sha(field),'probe_profiles':probe_rows,'probe_summary':summary,'communication_comparison':comparisons,'baseline_field_fixture_receipt':base,'optimized_fixture_receipt':opt,'limits':'response bytes from simulated JSON; request bytes actual serialized model input; no token, time or RAM improvement proven; no automatic semantic proof','join05_unchanged':len(before)}
out.write_text(json.dumps(receipt,indent=2,ensure_ascii=False)); print(json.dumps({'passed':len(checks),'probe_summary':summary,'communication_comparison':comparisons},indent=2))
