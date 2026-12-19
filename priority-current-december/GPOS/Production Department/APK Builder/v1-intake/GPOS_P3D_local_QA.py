import runpy,tempfile,threading,json,subprocess,hashlib
from pathlib import Path
from http.server import HTTPServer,BaseHTTPRequestHandler
from unittest.mock import patch
p=Path(__file__).parent
m=runpy.run_path(str(p/'GPOS_PocketAbomination_P3D.py')); old=runpy.run_path(str(p/'GPOS_PocketAbomination_P3C_FIX01.py')); key='a'*32
assert m['CORE']==old['CORE'] and m['CLIENT']==old['CLIENT']
assert next(l for l in m['SLOT_CLIENT'].splitlines() if 'String body=' in l)==next(l for l in old['SLOT_CLIENT'].splitlines() if 'String body=' in l)
assert m['LAB'].split(' static void self(){')[1].split(' static void field(')[0]==old['LAB'].split(' static void self(){')[1].split(' static void field(')[0]
print('PRESERVED_CORE_PROMPTS_SELFTEST PASS')
def response(content='B2',finish='stop',model=m['MODEL']):return (200,{'model':model,'object':'chat.completion','choices':[{'finish_reason':finish,'message':{'role':'assistant','content':content}}],'usage':{'prompt_tokens':101,'completion_tokens':2}})
cases=[('valid',[response('Z9'),response('A1'),response('B2')],['GRAMMAR_WITNESS_PASS','AI_SELECTION','AI_SELECTION']),('ignored_grammar',[response('A1')],['HOLD_GRAMMAR']),('witness_http_error',[(400,{})],['HOLD_GRAMMAR']),('witness_incomplete',[response('Z9','length')],['HOLD_GRAMMAR']),('A_echo',[response('Z9'),response('A1 B2')],['GRAMMAR_WITNESS_PASS','HOLD_SLOT']),('A_whitespace',[response('Z9'),response(' A1 ')],['GRAMMAR_WITNESS_PASS','AI_SELECTION']),('C_invalid',[response('Z9'),response('A1'),response('A4')],['GRAMMAR_WITNESS_PASS','AI_SELECTION','HOLD_SLOT']),('C_length',[response('Z9'),response('A1'),response('partial','length')],['GRAMMAR_WITNESS_PASS','AI_SELECTION','HOLD_TRANSPORT'])]
with tempfile.TemporaryDirectory() as tmp:
 d=Path(tmp); c=m['prepare'](d)
 class Handler(BaseHTTPRequestHandler):
  def log_message(self,*a):pass
  def do_POST(self):
   req=json.loads(self.rfile.read(int(self.headers['Content-Length'])));calls.append((self.path,self.headers['Authorization'],req))
   status,payload=replies[len(calls)-1];b=json.dumps(payload).encode();self.send_response(status);self.send_header('Content-Type','application/json');self.send_header('Content-Length',str(len(b)));self.end_headers();self.wfile.write(b)
 server=HTTPServer(('127.0.0.1',18093),Handler);thread=threading.Thread(target=server.serve_forever,daemon=True);thread.start();saved={}
 try:
  for name,replies,expected in cases:
   calls=[];r=subprocess.run(['java','-cp',str(c),m['PKG']+'.LabC','live'],input=key+'\n',text=True,capture_output=True,timeout=12);out=r.stdout+r.stderr;x=m['diagnostics'](out);saved[name]=(r.returncode,out)
   assert len(calls)==len(expected), (name,len(calls));assert [x[k]['route'] for k in ('W','A','C') if k in x]==expected
   for i,(path,auth,req) in enumerate(calls):
    assert path=='/v1/chat/completions' and auth=='Bearer '+key and req['grammar']==('root ::= "Z9"' if i==0 else 'root ::= [ABC] [123]')
    assert req['max_tokens']==100 and req['seed']==42 and req['temperature']==0 and req['stream'] is False
   assert x['B']['calls']==0 and (r.returncode==0)==(name=='valid') and key not in out
   if len(calls)>1:assert calls[0][2]['messages']==calls[1][2]['messages']
   if name=='valid':
    assert x['W']['raw']=='Z9' and 'Z9' not in x['W']['text'];assert x['A']['raw']=='A1' and x['C']['raw']=='B2';assert 'pretend the teapot is in the band' in x['C']['text'];assert 'tea and jazz' in x['C']['text'];m['parse'](out)
   print(name,'PASS',flush=True)
 finally:server.shutdown();server.server_close();thread.join()
 # Full main orchestration exercised with synthetic evidence files and simulated server results.
 home=d/'fixture'/'home';L=home/'GPOS/LilBaker';L.mkdir(parents=True);p=L/'PocketAbomination03_mock';apk=p/'build/outputs/apk/release/PocketAbomination03-release-unsigned.apk';apk.parent.mkdir(parents=True);apk.write_bytes(b'fake APK test fixture');pin=m['sha'](apk)
 J=p/'src/main/java/com/gpos/pocketabomination';J.mkdir(parents=True);(J/'GoldenCore.java').write_text(m['CORE']);(J/'QwenClient.java').write_text(m['CLIENT']);(p/'live.log').write_text('LIVE_ROUTE=HOLD\n');(p/'receipt.json').write_text(json.dumps({'sha256':pin,'quality':'HOLD','live_model_calls':1,'live_valid_completions':1,'logs':{'live.log':m['sha'](p/'live.log')}}))
 a=L/'PocketAbominationP3A_mock';a.mkdir();(a/'live.log').write_text('mock A');(a/'receipt.json').write_text(json.dumps({'original_apk_sha256':pin,'new_decoded_answer':'Alex would enjoy a quiet evening with tea and jazz.','route':'HOLD','checks':{'NAME_COMMA':'FAIL'},'model_calls':1,'live_log_sha256':m['sha'](a/'live.log')}))
 b=L/'PocketAbominationP3B_mock';b.mkdir();(b/'live.log').write_text('mock B');(b/'receipt.json').write_text(json.dumps({'source':str(p),'p3a':str(a),'model_calls':2,'results':{'A':{'gate':'PASS'},'C':{'gate':'FAIL'},'B':{'calls':0}},'live_log_sha256':m['sha'](b/'live.log')}))
 f=L/'PocketAbominationP3C_wh2ilh7w';f.mkdir();(f/'live.log').write_text('A_ROUTE=HOLD_TRANSPORT\nA_CALLS=1\n');(f/'server.log').write_text('mock 32 tokens')
 fix=L/'PocketAbominationP3C_FIX01_mock';fix.mkdir();(fix/'live.log').write_text('mock FIX01');(fix/'server.log').write_text('mock server');(fix/'receipt.json').write_text(json.dumps({'status':'EXPERIMENT_COMPLETE_REVIEW_PENDING','source':str(p),'p3b':str(b),'model_calls':2,'results':{'A':{'route':'HOLD_SLOT','valid':1,'finish':'stop'},'C':{'route':'HOLD_SLOT','valid':1,'finish':'stop'},'B':{'calls':0}},'live_log_sha256':m['sha'](fix/'live.log')}))
 model=home/'GPOS/Qwen/models/Qwen3-0.6B-Q4_K_M.gguf';model.parent.mkdir(parents=True);model.write_bytes(b'not a model')
 originals={x:m['sha'](x) for x in L.rglob('*') if x.is_file()};g=m['main'].__globals__;g.update(L=L,PIN=pin,prepare=lambda D:c)
 for name in ('ignored_grammar','valid'):
  def fake_live(C,D,M):
   rc,out=saved[name];(D/'live.log').write_text(out);(D/'server.log').write_text('mock server');return rc,out
  g['live_test']=fake_live;before=set(L.glob('PocketAbominationP3D_*'))
  with patch.object(Path,'home',return_value=home),patch.object(subprocess,'run',return_value=subprocess.CompletedProcess([],1)):
   try:m['main']();assert name=='valid'
   except SystemExit as ex:assert name=='ignored_grammar' and ex.code==1
  lab,=set(L.glob('PocketAbominationP3D_*'))-before;rec=json.loads((lab/'receipt.json').read_text());assert rec['status']==('HOLD' if name=='ignored_grammar' else 'EXPERIMENT_COMPLETE_REVIEW_PENDING');assert all(m['sha'](x)==h for x,h in originals.items())
  if name=='ignored_grammar':assert rec['originals_verified'] and rec['results']['W']['route']=='HOLD_GRAMMAR' and 'A' not in rec['results']
  else:assert rec['model_calls']==3 and rec['grammar']=='root ::= [ABC] [123]' and rec['results']['W']['raw']=='Z9'
  print('receipt_'+name,'PASS',flush=True)
print('P3D_LOCAL_QA_COMPLETE')
