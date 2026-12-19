import copy,hashlib,json,importlib.util,ast
from pathlib import Path
root=Path(__file__).parent
p=root/'GPOS_Cauldron01_LAB19_FIX02.py'; spec=importlib.util.spec_from_file_location('fix02',p);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
parent=Path('/mnt/data/gpos_lab19_fix01/GPOS_Cauldron01_LAB19_FIX01.py');fix=Path('/mnt/data/gpos_fix03/GPOS_TOOL006_OWNER_QUESTION_DISPOSABLE_FIX03_2026-11-27.py'); prior=Path('/mnt/data/GPOS_LAB19_Field_1795852390691707700.json')
files=[parent,fix,prior,*Path('/mnt/data/gpos_lab19/donors').glob('*.md')];before={str(x):m.sha(x.read_bytes()) for x in files};checks=[]
def ck(n,b):
 assert b,n;checks.append(n)
def rejects(n,fn,code):
 try:fn()
 except ValueError as e:ck(n,str(e).startswith(code))
 else:raise AssertionError(n)
ck('parent pin',before[str(parent)]==m.PARENT);ck('client pin',before[str(fix)]==m.PIN);ck('original failure receipt pin',before[str(prior)]=='4777cf55816fb4462497a9f5cbdbf193bdf19e65cade038af135743e507c0061')
for i,d in m.SOURCES.items():ck('original source '+i,(Path('/mnt/data/gpos_lab19/donors')/d['file']).read_bytes()==d['text'].encode())
for name in ('admission','unique','load_client'):
 def node(path):return next(ast.dump(n,include_attributes=False) for n in ast.parse(path.read_text()).body if isinstance(n,ast.FunctionDef) and n.name==name)
 ck('unchanged AST '+name,node(parent)==node(p))
h=m.prepare();a=h['active'];hist=h['history'];ck('zero host calls',h['model_calls_for_handoff']==0);ck('field source',a['field']['source']=='3');ck('next source',a['sequence']['source']=='5');ck('old field historical',hist['field'][0]['source']=='1');ck('old next historical',hist['sequence'][0]['source']=='4');ck('source 1 production preserved',a['production']['source']=='1');ck('source 4 unaffected design preserved',a['design_origin']['source']=='4');ck('test identity source',a['identity']['source']=='2');ck('parked cloud animation',a['park']['source']=='3');ck('source only limits',a['source_limit']['source']=='5');ck('design parked dynamic', 'dynamic text parked' in a['design']['quote']);ck('no authority',not h['authorization']);prompt=m.proposal_prompt(h);ck('old status excluded','NOT INSTALLED' not in prompt);ck('old next excluded','continue Lesson03 colour study' not in prompt);ck('unaffected constraints carried','No temporary production signing' in prompt and 'retained signer' in prompt);ck('proposal not repeated handoff',m.QUESTION.startswith('Propose ONE observable'))
for kind,edit,code in [('missing edge',lambda x:x['edges'].pop(),'UNRESOLVED_TOPIC:'),('cycle',lambda x:x['edges'].append(['field','old_install']),'REVISION_CYCLE'),('cross scope',lambda x:x['edges'].append(['field','next']),'EDGE_SCOPE'),('missing claim',lambda x:x['claims'].pop('old_install'),'EDGE_SCOPE'),('wrong excerpt',lambda x:x['claims']['field'].update(quote='made up'),'CLAIM_WITNESS:'),('duplicate edge',lambda x:x['edges'].append(x['edges'][0]),'DUPLICATE_EDGE'),('missing topic',lambda x:x['topics'].pop(),'TOPIC_COVERAGE')]:
 v=copy.deepcopy(m.MANIFEST);edit(v);rejects(kind,lambda:m.resolve_graph(v,m.SOURCES),code);rejects(kind+' pinned',lambda:m.prepare(manifest=v),'RELATION_MANIFEST_PIN')
s=copy.deepcopy(m.SOURCES);s['3']['text']+='x';rejects('source tamper',lambda:m.prepare(sources=s),'SOURCE_HASH:3')
s=copy.deepcopy(m.SOURCES);s['5']['excerpt']='changed';rejects('excerpt tamper',lambda:m.prepare(sources=s),'EXCERPT_MISMATCH:5')
r=m.run(emit=lambda x:None);ck('host path complete no client',r['status']=='HOST_ONLY_COMPLETE_HISTORICAL' and r['attempts']==0 and r['completed']==0)
valid={'check':'Inspect actual V02 pointer on native screen','fail':'Pointer missing or artwork changed','ids':['5','3']}; reply={'answer':json.dumps(valid),'finish_reason':'stop','model_reported':m.MODEL}; calls=[]
def mock(s,t):calls.append((s,t));return copy.deepcopy(reply)
r=m.run(mock,lambda x:None);ck('one mock request',len(calls)==1 and r['attempts']==1);ck('mock accepted advisory only',r['status']=='OBSERVATIONS_COMPLETE_ADVISORY_ONLY' and r['semantic_support']=='PENDING_HUMAN_REVIEW' and not r['authorization']);ck('mock content preserved',r['proposal']==valid)
for name,delta,code in [('unknown id',{'ids':['9']},'PROPOSAL_IDS'),('duplicate id',{'ids':['5','5']},'PROPOSAL_IDS'),('empty id',{'ids':[]},'PROPOSAL_IDS'),('bad check',{'check':[]},'PROPOSAL_TEXT:check'),('oversize',{'fail':'x'*151},'PROPOSAL_TEXT:fail'),('extra key',{'release':True},'PROPOSAL_KEYS')]:
 v={**reply,'answer':json.dumps({**valid,**delta})};rejects(name,lambda:m.parse_proposal(v,set('12345')),code)
rejects('incomplete',lambda:m.parse_proposal({**reply,'finish_reason':'length'},set('12345')),'INCOMPLETE');rejects('wrong model',lambda:m.parse_proposal({**reply,'model_reported':'other'},set('12345')),'MODEL_CHANGED_OR_UNKNOWN')
rejects('duplicate json key',lambda:m.parse_proposal({**reply,'answer':'{"check":"a","check":"b","fail":"x","ids":["5"]}'},set('12345')),'DUPLICATE_KEY')
# Original bad answer cannot be reinterpreted as a new valid proposal.
old=json.loads(prior.read_text())['conditions']['BASE']['reply'];rejects('historical failure rejected',lambda:m.parse_proposal(old,set('12345')),'PROPOSAL_KEYS')
r=m.run(lambda *_:{**reply,'finish_reason':'length'},lambda x:None);ck('failed response not retried',r['attempts']==1 and r['completed']==0 and r['status']=='INCOMPLETE_HOLD')
ck('donors unchanged',before=={str(x):m.sha(x.read_bytes()) for x in files});out={'checks':checks,'pass_count':len(checks),'host':h,'prompt_chars':len(prompt),'system_chars':len(m.SYSTEM),'script_sha256':m.sha(p.read_bytes()),'actual_model_calls':0,'source_hashes':before,'limitations':'curated metadata; same-author QA; no live currentness or semantic qualification; mock only'};(root/'GPOS_Cauldron01_LAB19_FIX02_QA.json').write_text(json.dumps(out,indent=2));print('PASS',len(checks),'prompt',len(prompt),'system',len(m.SYSTEM));print(out['script_sha256'])
