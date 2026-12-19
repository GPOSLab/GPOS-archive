import importlib.util, json, copy, hashlib, ast, sys
from pathlib import Path
root=Path(__file__).parent
parent=Path('/mnt/data/gpos_lab19/GPOS_Cauldron01_LAB19_Interpret.py')
failed=Path('/mnt/data/GPOS_LAB19_Field_1795852390691707700.json')
fix03=Path('/mnt/data/gpos_fix03_readback/GPOS_TOOL006_OWNER_QUESTION_DISPOSABLE_FIX03_2026-11-27.py')
p=root/'GPOS_Cauldron01_LAB19_FIX01.py'
def load(path):
 spec=importlib.util.spec_from_file_location(path.stem,path);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
m=load(p); old=load(parent); checks=[]
def ck(name,cond):
 assert cond,name;checks.append(name)
def rejects(name,fn,err):
 try:fn()
 except Exception as e:ck(name,str(e)==err)
 else:raise AssertionError(name)
ck('parent pin',m.sha(parent.read_bytes())==m.PARENT)
ck('failure receipt pin',m.sha(failed.read_bytes())==m.FAILED_RECEIPT)
ck('original client pin',m.sha(fix03.read_bytes())==m.PIN)
ck('exact source objects',m.SOURCES==old.SOURCES)
for k,d in m.SOURCES.items():ck('original source bytes '+k,m.sha((parent.parent/'donors'/d['file']).read_bytes())==d['sha256'])
for name in ['admission','unique','load_client']:
 def node(path):return next(n for n in ast.parse(path.read_text()).body if isinstance(n,ast.FunctionDef) and n.name==name)
 ck('unchanged '+name,ast.dump(node(p))==ast.dump(node(parent)))
ck('five admitted',m.admission(m.SOURCES)['source_count']==5)
ck('same question',m.QUESTION==old.QUESTION)
for k,d in m.SOURCES.items():ck('same excerpt '+k,d['excerpt'] in m.task(m.SOURCES))
ck('changed prompt',m.task(m.SOURCES)!=old.prompts(old.SOURCES)[0][1])
ck('changed system',m.SYSTEM!=old.SYSTEM)
bad=copy.deepcopy(m.SOURCES);bad['1']['text']+='x';rejects('tampered source',lambda:m.task(bad),'SOURCE_HASH:1')
bad=copy.deepcopy(m.SOURCES);bad['1']['excerpt']+='x';rejects('tampered excerpt',lambda:m.task(bad),'EXCERPT_MISMATCH:1')
base={'status':'test','status_ids':['1'],'next':'check','next_ids':['2'],'boundary':'no action','boundary_ids':['3']}
def reply(obj=base,**kw):return {'answer':json.dumps(obj),'finish_reason':'stop','model_reported':m.MODEL,**kw}
ck('valid format',m.parse(reply())==base)
rejects('actual failed response exact diagnosis',lambda:m.parse(json.loads(failed.read_text())['conditions']['BASE']['reply']),'MISSING_KEYS:boundary_ids,next_ids,status_ids')
for key,val,err in [('status',1,'status:STATEMENT_TYPE:int'),('status',' ','status:STATEMENT_LENGTH:0'),('next','x'*151,'next:STATEMENT_LENGTH:151'),('status_ids','1','status_ids:TYPE:str'),('next_ids',[],'next_ids:EMPTY'),('boundary_ids',[3],'boundary_ids:ITEM_TYPE'),('status_ids',['6'],'status_ids:UNKNOWN_ID'),('next_ids',['2','2'],'next_ids:DUPLICATE_ID'),('extra',0,'EXTRA_KEYS:extra')]:rejects('reject '+err,lambda:m.parse(reply({**base,key:val})),err)
rejects('duplicate key',lambda:m.parse(reply(answer='{"status":"a","status":"b"}')),'DUPLICATE_KEY')
rejects('truncated',lambda:m.parse(reply(finish_reason='length')),'INCOMPLETE:length')
rejects('wrong root',lambda:m.parse(reply([])),'ROOT_TYPE:list')
for label,resp,complete in [('ok',reply(),1),('old',json.loads(failed.read_text())['conditions']['BASE']['reply'],0),('wrong model',reply(model_reported='other'),0)]:
 calls=[];out=[]
 def mock(s,t):calls.append((s,t));return resp
 r=m.run(mock,out.append);ck(label+' one call',len(calls)==r['attempts']==1);ck(label+' completion',r['completed']==complete);ck(label+' raw preserved',r['reply']==resp);ck(label+' no authority',not r['authorization']);ck(label+' semantic pending',r['semantic_support']=='PENDING_HUMAN_REVIEW')
 if not complete:ck(label+' preview',any(x.startswith('REJECTED_PREVIEW=') for x in out))
client=m.load_client(fix03.parent);ck('original client loaded callable',callable(client))
# Same original request-size formula, not a context-window measurement.
body=json.dumps({'messages':[{'role':'system','content':m.SYSTEM+'\n/no_think'},{'role':'user','content':m.task(m.SOURCES)+'\n/no_think'}],'temperature':0.0,'max_tokens':256,'stream':False},ensure_ascii=False).encode('utf-8')
ck('request within original byte cap',len(body)<=client.__globals__['MAX_MODEL_REQUEST_BYTES'])
ck('protected donors unchanged',m.sha(parent.read_bytes())==m.PARENT and m.sha(failed.read_bytes())==m.FAILED_RECEIPT and m.sha(fix03.read_bytes())==m.PIN)
result={'checks':checks,'passed':len(checks),'actual_model_calls':0,'mock_calls':3,'request_bytes':len(body),'max_request_bytes':client.__globals__['MAX_MODEL_REQUEST_BYTES'],'script_sha256':m.sha(p.read_bytes()),'limitations':['no actual context-window or model output fit measured','manual source precedence guide, not autonomous chronology','historical comparison changes multiple factors']}
(root/'GPOS_Cauldron01_LAB19_FIX01_QA.json').write_text(json.dumps(result,indent=2));print(json.dumps(result,indent=2))
