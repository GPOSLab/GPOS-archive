import runpy,tempfile,threading,json,subprocess,hashlib,os
from pathlib import Path
from http.server import HTTPServer,BaseHTTPRequestHandler
from unittest.mock import patch
m=runpy.run_path('/mnt/data/GPOS_PocketAbomination_P3C_FIX01.py'); old=runpy.run_path('/mnt/data/GPOS_PocketAbomination_P3C.py'); key='a'*32
assert m['CORE']==old['CORE'] and m['CLIENT']==old['CLIENT']
assert next(l for l in m['SLOT_CLIENT'].splitlines() if 'String body=' in l)==next(l for l in old['SLOT_CLIENT'].splitlines() if 'String body=' in l).replace(r'\"max_tokens\":32',r'\"max_tokens\":100')
with tempfile.TemporaryDirectory() as tmp:
 d=Path(tmp); c=m['prepare'](d)
 def response(content='B2',finish='stop',model=m['MODEL']):return (200,{'model':model,'object':'chat.completion','choices':[{'finish_reason':finish,'message':{'role':'assistant','content':content}}],'usage':{'prompt_tokens':101,'completion_tokens':100 if finish=='length' else 2}})
 cases=[('valid',[response('A1'),response('B2')],2,'AI_SELECTION','AI_SELECTION'),('length',[response('partial '+key,'length')],1,'HOLD_TRANSPORT',None),('wrong_model',[response(model='wrong')],1,'HOLD_TRANSPORT',None),('invalid_slot',[response('A4'),response('B2')],2,'HOLD_SLOT','AI_SELECTION'),('http_error',[(503,{})],1,'HOLD_TRANSPORT',None),('C_length',[response(),response('unfinished','length')],2,'AI_SELECTION','HOLD_TRANSPORT'),('bad_json',[(200,'{bad')],1,'HOLD_TRANSPORT',None)]
 class Handler(BaseHTTPRequestHandler):
  def log_message(self,*a):pass
  def do_POST(self):
   req=json.loads(self.rfile.read(int(self.headers['Content-Length'])));calls.append(req)
   assert self.path=='/v1/chat/completions' and self.headers['Authorization']=='Bearer '+key
   status,payload=replies[len(calls)-1];b=(json.dumps(payload) if not isinstance(payload,str) else payload).encode()
   self.send_response(status);self.send_header('Content-Type','application/json');self.send_header('Content-Length',str(len(b)));self.end_headers();self.wfile.write(b)
 server=HTTPServer(('127.0.0.1',18093),Handler);thread=threading.Thread(target=server.serve_forever,daemon=True);thread.start()
 saved={}
 try:
  for name,replies,n,a,cc in cases:
   calls=[];r=subprocess.run(['java','-cp',str(c),m['PKG']+'.LabC','live'],input=key+'\n',text=True,capture_output=True,timeout=12);out=r.stdout+r.stderr;x=m['diagnostics'](out);saved[name]=(r.returncode,out)
   assert len(calls)==n and all(req['max_tokens']==100 and req['seed']==42 and req['temperature']==0 for req in calls)
   assert x['A']['route']==a and x.get('C',{}).get('route')==cc and x['B']['calls']==0
   assert (r.returncode==0)==(cc in ('AI_SELECTION','HOLD_SLOT'))
   if r.returncode==0:m['parse'](out)
   if name=='length':assert x['A']['finish']=='length' and x['A']['failure']=='Incomplete response' and x['A']['completion_tokens']==100 and x['A']['received']=='partial [REDACTED]' and key not in out
   if name=='C_length':assert x['C']['finish']=='length'
   if name=='http_error':assert x['A']['http_status']==503 and x['A']['failure']=='HTTP 503'
   if name=='wrong_model':assert x['A']['failure']=='Model or object mismatch'
   if name=='bad_json':assert x['A']['failure']=='Malformed JSON'
   print(name,'PASS',flush=True)
 finally:server.shutdown();server.server_close();thread.join()
 # exercise actual main receipt logic on disposable synthetic prior witnesses; no actual server/model.
 root=d/'fixture';home=root/'home';L=home/'GPOS/LilBaker';L.mkdir(parents=True);p=L/'PocketAbomination03_mock';apk=p/'build/outputs/apk/release/PocketAbomination03-release-unsigned.apk';apk.parent.mkdir(parents=True);apk.write_bytes(b'fake APK test fixture');pin=m['sha'](apk)
 J=p/'src/main/java/com/gpos/pocketabomination';J.mkdir(parents=True);(J/'GoldenCore.java').write_text(m['CORE']);(J/'QwenClient.java').write_text(m['CLIENT']);(p/'live.log').write_text('LIVE_ROUTE=HOLD\n');(p/'receipt.json').write_text(json.dumps({'sha256':pin,'quality':'HOLD','live_model_calls':1,'live_valid_completions':1,'logs':{'live.log':m['sha'](p/'live.log')}}))
 a=L/'PocketAbominationP3A_mock';a.mkdir();(a/'live.log').write_text('mock A');(a/'receipt.json').write_text(json.dumps({'original_apk_sha256':pin,'new_decoded_answer':'Alex would enjoy a quiet evening with tea and jazz.','route':'HOLD','checks':{'NAME_COMMA':'FAIL'},'model_calls':1,'live_log_sha256':m['sha'](a/'live.log')}))
 b=L/'PocketAbominationP3B_mock';b.mkdir();(b/'live.log').write_text('mock B');(b/'receipt.json').write_text(json.dumps({'source':str(p),'p3a':str(a),'model_calls':2,'results':{'A':{'gate':'PASS'},'C':{'gate':'FAIL'},'B':{'calls':0}},'live_log_sha256':m['sha'](b/'live.log')}))
 f=L/'PocketAbominationP3C_wh2ilh7w';f.mkdir();(f/'live.log').write_text('A_ROUTE=HOLD_TRANSPORT\nA_CALLS=1\n');(f/'server.log').write_text('mock 32 tokens')
 model=home/'GPOS/Qwen/models/Qwen3-0.6B-Q4_K_M.gguf';model.parent.mkdir(parents=True);model.write_bytes(b'not a model')
 originals={x:m['sha'](x) for x in L.rglob('*') if x.is_file()};g=m['main'].__globals__;g.update(L=L,PIN=pin,prepare=lambda D:c)
 for name in ('length','valid'):
  def fake_live(C,D,M):
   rc,out=saved[name];(D/'live.log').write_text(out);(D/'server.log').write_text('mock server');return rc,out
  g['live_test']=fake_live
  before=set(L.glob('PocketAbominationP3C_FIX01_*'))
  with patch.object(Path,'home',return_value=home),patch.object(subprocess,'run',return_value=subprocess.CompletedProcess([],1)):
   try:m['main']();assert name=='valid'
   except SystemExit as ex:assert name=='length' and ex.code==1
  lab,=set(L.glob('PocketAbominationP3C_FIX01_*'))-before
  rec=json.loads((lab/'receipt.json').read_text());assert rec['status']==('HOLD' if name=='length' else 'EXPERIMENT_COMPLETE_REVIEW_PENDING');assert all(m['sha'](x)==h for x,h in originals.items())
  if name=='length':assert rec['originals_verified'] and rec['results']['A']['finish']=='length' and 'C' not in rec['results']
  print('receipt_'+name,'PASS',flush=True)
