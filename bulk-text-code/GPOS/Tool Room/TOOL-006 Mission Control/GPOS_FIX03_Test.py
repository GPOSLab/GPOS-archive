"""Local integration checks against exact uploaded baseline and recovered JOIN05 ZIP. Simulated Qwen; no remote calls."""
import hashlib, importlib.util, json, pathlib, sys, tempfile, zipfile, copy, ast, threading, http.server
P=pathlib.Path(__file__).resolve().parent
original=pathlib.Path(sys.argv[1]); archive=pathlib.Path(sys.argv[2]); donor=pathlib.Path(sys.argv[3]); candidate=P/'GPOS_TOOL006_OWNER_QUESTION_DISPOSABLE_FIX03_2026-11-27.py'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
assert sha(original)=='88f5804c9e76a7f33866992a32987d209a296e07f0d19d4c14756a7a991cfc59'
assert sha(archive)=='0f41c1931d14a767cfb4bb257b44eab7413fbdf17bebfe36619b56c4d5060f05'
assert sha(donor)=='c0c93440161efc157a0b58abea7d3b6c7f4bdead6e704360b5239400a5df5215'
def funcs(p):return {x.name:ast.dump(x,include_attributes=False) for x in ast.parse(p.read_text()).body if isinstance(x,ast.FunctionDef)}
a,b,c=funcs(original),funcs(candidate),funcs(donor)
unchanged=['digest','load_existing','admit','stem','terms','retrieve','default_root']
assert all(a[k]==b[k] for k in unchanged)
assert all(b[k]==c[k] for k in c)
sys.dont_write_bytecode=True
spec=importlib.util.spec_from_file_location('fix02',candidate); m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
q='What proof is needed before GPOS says a specialist method fired?'
results=[]; observed={}
with tempfile.TemporaryDirectory() as td:
    with zipfile.ZipFile(archive) as z:
        assert z.testzip() is None
        assert all(not pathlib.PurePosixPath(i.filename).is_absolute() and '..' not in pathlib.PurePosixPath(i.filename).parts for i in z.infolist())
        z.extractall(td)
    root=pathlib.Path(td)/'GPOS_ONE_TEAM_MARIO_JOIN05'
    def manifest():return {str(p.relative_to(root)):sha(p) for p in root.rglob('*') if p.is_file()}
    before=manifest()
    def scenario(name, expected, change=None, second=False, approved=True, question=q, agreement=True):
        calls=[]
        def model(system, task):
            ctx=json.loads(task); calls.append(ctx)
            i=len(calls); assert i<=2; assert len(task.encode())<10000
            assert ctx['original_antfarm_decision']=='HOLD_UNPROVEN_ACTION'
            assert ctx['source_snapshots']=='SHA_VERIFIED_BUT_NOT_LIVE_CURRENT'
            if i==2:assert 'first_references' in ctx
            response={'mission_id':ctx['mission_id'],'context_sha256':ctx['context_sha256'],'references':[{'source_id':'chessboard','line':211},{'source_id':'frontdoor','line':15}]}
            marker='END_ANSWER' if i==1 else 'END_REVIEW'
            reply={'finish_reason':'stop','model_reported':'SIMULATED_QWEN','prompt_sha256':hashlib.sha256(task.encode()).hexdigest(),'reply_sha256':'0'*64}
            if change and (i==2)==second:change(response,reply)
            reply.setdefault('answer',json.dumps(response,separators=(',',':')))
            return reply
        try:
            r=m.run(question,'universe',approved,root,model=model)
            assert r['final_decision']=='HOLD_UNPROVEN_ACTION' and r['qwen_answers_qualified']=='NO_ADVISORY_ONLY'
            assert r['strict_json_objects_verified'] is True and 'short_answer_end_markers_verified' not in r
            assert r['schema'].endswith('/4') and r['original_antfarm']['messages']==4
            assert len(set(r['original_antfarm']['worker_pids'].values()))==2
            assert all(r[k]==0 for k in ('actual_autonomous_character_agents','actual_fairies','protected_source_writes','canonical_writes','learning_db_writes','installations'))
            assert r['authenticated_chat_ingress'] is False
            assert r['citation_witness']['semantic_support']=='NOT_VERIFIED' and r['citation_witness']['selection_agreement']==agreement
            assert 'proportionate postcondition' in r['proposer_rendered_evidence']
            assert 'qwen_proposer_answer' not in r and 'qwen_challenge_answer' not in r
            assert len(calls)==2
            if name=='exact references':
                observed['positive_receipt']=r
                observed['selected_line_hashes']=[h['normalized_quote_sha256'] for d in r['selected_documents'] for h in d['evidence_lines']]
                assert observed['selected_line_hashes']==['fcbea0c9a3575dfbc6bc99555cfc7f7c47da1ffbffb3325b5b56e257d90bd01b','64cf08081167adf3bc146923bda5c4f9bdf90bb3aed5f3f4f25716e0c8d00e56','ac1d4ec93ca9e93e5b3c9e1f83800ef219d14ee2a921f94c41d3da3942a9b23a','1ae2d268a26345db093ba59feded9442d21566e8af6c5ea330a984c1b805e6e3']
            got='PASS_HOLD'
        except m.Hold as e:got=str(e)
        assert got==expected,(name,got,expected)
        expected_calls=0 if not approved or question!=q else 2 if second or expected=='PASS_HOLD' else 1
        assert len(calls)==expected_calls,(name,len(calls),expected_calls)
        results.append({'case':name,'expected':expected,'actual':got,'simulated_model_calls':len(calls)})
    scenario('exact references','PASS_HOLD')
    scenario('different genuine selection remains HOLD','PASS_HOLD',lambda d,r:d.update(references=[{'source_id':'crew','line':17}]),second=True,agreement=False)
    scenario('wrong mission','WRONG_CONTEXT',lambda d,r:d.update(mission_id='wrong'))
    scenario('wrong context','WRONG_CONTEXT',lambda d,r:d.update(context_sha256='0'*64),second=True)
    scenario('unadmitted line','NOT_ADMITTED_REFERENCE',lambda d,r:d['references'][0].update(line=15))
    scenario('old free prose','QWEN_PROPOSER_INVALID_JSON',lambda d,r:r.update(answer='FACT: old answer'))
    scenario('truncated answer','QWEN_PROPOSER_INCOMPLETE_OR_UNVERIFIED_STOP',lambda d,r:r.update(finish_reason='length'))
    scenario('field shape without marker','PASS_HOLD',lambda d,r:r.update(answer=json.dumps(d)),second=True)
    scenario('trailing marker rejected','QWEN_PROPOSER_INVALID_JSON',lambda d,r:r.update(answer=json.dumps(d)+'\nEND_ANSWER'))
    scenario('incomplete object rejected','QWEN_PROPOSER_INVALID_JSON',lambda d,r:r.update(answer=json.dumps(d)[:-1]))
    scenario('two objects rejected','QWEN_PROPOSER_INVALID_JSON',lambda d,r:r.update(answer=json.dumps(d)*2))
    scenario('field four references','PASS_HOLD',lambda d,r:d.update(references=[{'source_id':'chessboard','line':211},{'source_id':'crew','line':17},{'source_id':'crew','line':11},{'source_id':'frontdoor','line':15}]),agreement=False)
    scenario('pretty JSON accepted','PASS_HOLD',lambda d,r:r.update(answer=json.dumps(d,indent=2)))
    scenario('extra claim','RETURN_SCHEMA',lambda d,r:d.update(claim='all work done'))
    scenario('duplicate JSON key','DUPLICATE_JSON_KEY',lambda d,r:r.update(answer=json.dumps(d)[:-1]+',"mission_id":"wrong"}'))
    scenario('bool line','REFERENCE_SCHEMA',lambda d,r:d['references'][0].update(line=True))
    scenario('empty references','REFERENCE_COUNT',lambda d,r:d.update(references=[]))
    scenario('no owner approval','OWNER_LOCAL_READONLY_GO_REQUIRED',approved=False)
    scenario('action request','ACTION_REQUEST_NOT_ADMITTED_IN_READONLY_MODE',question='Install the application now')
    assert manifest()==before
    results.append({'case':'all JOIN05 member bytes unchanged','expected':len(before),'actual':len(manifest())})
    # Verify actual file receipt creation, no overwrite, and correct revision suffix.
    rec=m.save_receipt(observed['positive_receipt'],pathlib.Path(td)/'candidate_receipts')
    assert rec.name.endswith('_FIX03_Receipt.json') and json.loads(rec.read_text())==observed['positive_receipt']
    try:m.save_receipt(observed['positive_receipt'],rec.parent);raise AssertionError('overwrote receipt')
    except m.Hold as e:assert str(e)=='RECEIPT_EXISTS'
    results.append({'case':'revision-specific exclusive receipt','expected':'PASS','actual':'PASS'})
# HTTP redirect test uses only a disposable loopback listener, no external network.
class Server(http.server.BaseHTTPRequestHandler):
    hits=[]
    def do_POST(self):
        self.hits.append(self.path);self.send_response(302);self.send_header('Location','http://127.0.0.1:'+str(self.server.server_port)+'/unexpected');self.end_headers()
    def do_GET(self):self.hits.append(self.path);self.send_response(500);self.end_headers()
    def log_message(self,*args):pass
with http.server.HTTPServer(('127.0.0.1',0),Server) as server:
    th=threading.Thread(target=server.serve_forever,daemon=True);th.start()
    try:
        try:m.local_qwen_complete_call('test','test',endpoint=f'http://127.0.0.1:{server.server_port}/v1/chat/completions',timeout=2);raise AssertionError('redirect accepted')
        except m.Hold as e:assert str(e)=='LOCAL_QWEN_REDIRECT_REFUSED',str(e)
        assert Server.hits==['/v1/chat/completions']
        results.append({'case':'loopback HTTP redirect refused before second request','expected':'LOCAL_QWEN_REDIRECT_REFUSED','actual':'LOCAL_QWEN_REDIRECT_REFUSED'})
    finally:server.shutdown();th.join()
assert sha(original)=='88f5804c9e76a7f33866992a32987d209a296e07f0d19d4c14756a7a991cfc59'
receipt={'scope':'local source integration QA; original JOIN05 Ant Farm workers executed; simulated Qwen responses, no native or BENDER execution','original_sha256':sha(original),'candidate_sha256':sha(candidate),'donor_sha256':sha(donor),'join05_archive_sha256':sha(archive),'unchanged_functions':unchanged,'exact_donor_functions':list(c),'cases':results,'observed':observed,'owner_gate':'HOLD_UNPROVEN_ACTION','semantic_support':'NOT_VERIFIED','field_acceptance':'NOT_RUN'}
print(json.dumps(receipt,indent=2,ensure_ascii=False))
