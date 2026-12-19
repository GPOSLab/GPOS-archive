import runpy,tempfile,threading,json,subprocess,hashlib
from pathlib import Path
from http.server import HTTPServer,BaseHTTPRequestHandler
from unittest.mock import patch
p=Path(__file__).parent
m=runpy.run_path(str(p/'GPOS_PocketAbomination_P3E.py'));old=runpy.run_path(str(p/'GPOS_PocketAbomination_P3D.py'));key='a'*32
assert m['CORE']==old['CORE'] and m['CLIENT']==old['CLIENT']
assert m['LAB'].split(' static void self(){')[1].split(' static void field(')[0]==old['LAB'].split(' static void self(){')[1].split(' static void field(')[0]
assert m['SLOT_CLIENT'].split('            byte[] bytes=')[1]==old['SLOT_CLIENT'].split('            byte[] bytes=')[1]
print('ORIGINAL_CORE_ROUTING_TRANSPORT_PRESERVED',flush=True)
def response(code,finish='stop'):
 return 200,{'model':m['MODEL'],'object':'chat.completion','choices':[{'finish_reason':finish,'message':{'role':'assistant','content':code}}],'usage':{'prompt_tokens':110,'completion_tokens':3}}
cases=[('matched',[response(k) for k in ('A2','A2','A1','A1')],4,True),('fixed_code',[response('A2')]*4,2,True),('wrong_mood',[response(k) for k in ('A1','A1','A2','A2')],0,True),('invalid_first',[response('Z9')],0,False),('incomplete_second',[response('A2'),response('A2','length')],0,False),('echo_third',[response('A2'),response('A2'),response('A1 A2')],0,False)]
with tempfile.TemporaryDirectory() as tmp:
 d=Path(tmp);c=m['prepare'](d)
 class Handler(BaseHTTPRequestHandler):
  def log_message(self,*a):pass
  def do_POST(self):
   req=json.loads(self.rfile.read(int(self.headers['Content-Length'])));calls.append((self.path,self.headers['Authorization'],req));status,payload=replies[len(calls)-1];b=json.dumps(payload).encode();self.send_response(status);self.send_header('Content-Type','application/json');self.send_header('Content-Length',str(len(b)));self.end_headers();self.wfile.write(b)
 server=HTTPServer(('127.0.0.1',18093),Handler);thread=threading.Thread(target=server.serve_forever,daemon=True);thread.start();saved={}
 try:
  for name,replies,score,complete in cases:
   calls=[];r=subprocess.run(['java','-cp',str(c),m['PKG']+'.LabC','live'],input=key+'\n',text=True,capture_output=True,timeout=15);out=r.stdout+r.stderr;x=m['diagnostics'](out);saved[name]=(r.returncode,out)
   assert len(calls)==len(replies) and (r.returncode==0)==complete and key not in out,(name,out)
   assert x['X']['calls']==x['Y']['calls']==0 and x['X']['match'] and x['Y']['match']
   for i,(path,auth,req) in enumerate(calls):
    assert path=='/v1/chat/completions' and auth=='Bearer '+key and req['grammar']=='root ::= [ABC] [123]' and req['temperature']==0 and req['seed']==42 and req['max_tokens']==100 and not req['stream']
    prompt=req['messages'][1]['content'];assert ('wants a playful' in prompt)==(i in (0,3));assert ('1=pretend' in prompt)==(i in (1,3))
   if complete:
    s=m['evaluate'](x);assert s['ai_matches']==score and s['deterministic_matches']==2 and s['both_menu_arrangements_pass']==(score==4),(name,s)
   else:
    assert 'P3E_TRIAL_COMPLETE' not in out and x[list(x)[-1]]['route'] in ('HOLD_SLOT','HOLD_TRANSPORT')
   print(name,'PASS',flush=True)
 finally:server.shutdown();server.server_close();thread.join()
 home=d/'fixture'/'home';L=home/'GPOS/LilBaker';L.mkdir(parents=True);p=L/'PocketAbomination03_mock';apk=p/'build/outputs/apk/release/PocketAbomination03-release-unsigned.apk';apk.parent.mkdir(parents=True);apk.write_bytes(b'fake APK test fixture');pin=m['sha'](apk)
 J=p/'src/main/java/com/gpos/pocketabomination';J.mkdir(parents=True);(J/'GoldenCore.java').write_text(m['CORE']);(J/'QwenClient.java').write_text(m['CLIENT']);(p/'live.log').write_text('LIVE_ROUTE=HOLD\n');(p/'receipt.json').write_text(json.dumps({'sha256':pin,'quality':'HOLD','live_model_calls':1,'live_valid_completions':1,'logs':{'live.log':m['sha'](p/'live.log')}}))
 a=L/'PocketAbominationP3A_mock';a.mkdir();(a/'live.log').write_text('mock A');(a/'receipt.json').write_text(json.dumps({'original_apk_sha256':pin,'new_decoded_answer':'Alex would enjoy a quiet evening with tea and jazz.','route':'HOLD','checks':{'NAME_COMMA':'FAIL'},'model_calls':1,'live_log_sha256':m['sha'](a/'live.log')}))
 b=L/'PocketAbominationP3B_mock';b.mkdir();(b/'live.log').write_text('mock B');(b/'receipt.json').write_text(json.dumps({'source':str(p),'p3a':str(a),'model_calls':2,'results':{'A':{'gate':'PASS'},'C':{'gate':'FAIL'},'B':{'calls':0}},'live_log_sha256':m['sha'](b/'live.log')}))
 f=L/'PocketAbominationP3C_wh2ilh7w';f.mkdir();(f/'live.log').write_text('A_ROUTE=HOLD_TRANSPORT\nA_CALLS=1\n');(f/'server.log').write_text('mock 32 tokens')
 fix=L/'PocketAbominationP3C_FIX01_mock';fix.mkdir();(fix/'live.log').write_text('mock FIX01');(fix/'server.log').write_text('mock server');(fix/'receipt.json').write_text(json.dumps({'status':'EXPERIMENT_COMPLETE_REVIEW_PENDING','source':str(p),'p3b':str(b),'model_calls':2,'results':{'A':{'route':'HOLD_SLOT','valid':1,'finish':'stop'},'C':{'route':'HOLD_SLOT','valid':1,'finish':'stop'},'B':{'calls':0}},'live_log_sha256':m['sha'](fix/'live.log')}))
 model=home/'GPOS/Qwen/models/Qwen3-0.6B-Q4_K_M.gguf';model.parent.mkdir(parents=True);model.write_bytes(b'not a model')
 donor=L/'PocketAbominationP3D_mock';donor.mkdir();(donor/'live.log').write_text('mock P3D');(donor/'server.log').write_text('mock server');(donor/'server_version.log').write_text('mock version');(donor/'receipt.json').write_text(json.dumps({'status':'EXPERIMENT_COMPLETE_REVIEW_PENDING','source':str(p),'fix01':str(fix),'model_calls':3,'results':{'W':{'raw':'Z9','route':'GRAMMAR_WITNESS_PASS'},'A':{'raw':'A2','route':'AI_SELECTION'},'C':{'raw':'A2','route':'AI_SELECTION'}},'live_log_sha256':m['sha'](donor/'live.log')}))
 originals={x:m['sha'](x) for x in L.rglob('*') if x.is_file()};g=m['main'].__globals__;g.update(L=L,PIN=pin,prepare=lambda D:c)
 for name in ('invalid_first','matched','fixed_code'):
  def fake_live(C,D,M):
   rc,out=saved[name];(D/'live.log').write_text(out);(D/'server.log').write_text('mock server');return rc,out
  g['live_test']=fake_live;before=set(L.glob('PocketAbominationP3E_*'))
  with patch.object(Path,'home',return_value=home),patch.object(subprocess,'run',return_value=subprocess.CompletedProcess([],1)):
   try:m['main']();assert name!='invalid_first'
   except SystemExit as ex:assert name=='invalid_first' and ex.code==1
  lab,=set(L.glob('PocketAbominationP3E_*'))-before;rec=json.loads((lab/'receipt.json').read_text());assert rec['status']==('HOLD' if name=='invalid_first' else 'EXPERIMENT_COMPLETE_REVIEW_PENDING');assert all(m['sha'](x)==h for x,h in originals.items())
  if name=='invalid_first':assert rec['originals_verified'] and rec['results']['A']['route']=='HOLD_SLOT' and 'C' not in rec['results']
  else:assert rec['model_calls']==4 and rec['p3d']==str(donor) and rec['scores']['ai_matches']==(4 if name=='matched' else 2)
  print('receipt_'+name,'PASS',flush=True)
print('P3E_LOCAL_QA_COMPLETE')
