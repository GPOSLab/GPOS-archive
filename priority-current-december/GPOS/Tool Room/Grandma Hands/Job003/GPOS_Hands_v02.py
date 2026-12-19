#!/usr/bin/env python3
"""LAB17: one foreground receive + typed report; never execute an Inbox payload.
Explicit local receive with expected parcel UUID. No auto retry, wake or STOP change.
"""
import base64, hashlib, json, os, stat, sys, types, uuid, urllib.request, urllib.error
from pathlib import Path
HANDS_PIN='0631a19dd400d04400ea82bf9f087435a7f6d5ff57b803bb0e8f5b46e3c4ce2b'
SENDER_PIN='be5f7e12ec1efa94d669c8848282bcdc6022dc316987c1ec56f71e3a8918460b'
SENDER_B64='IiIiUmV1c2FibGUgcmVwb3J0IHRyYW5zcG9ydCBjYW5kaWRhdGUuIE5vIGxpdmUgQ0xJIG9yIGV4ZWN1dGlvbi4gRXhpc3Rpbmcgc2F2ZWQgcmVwb3J0IG9ubHkuIiIiCmltcG9ydCBqc29uLGhhc2hsaWIsb3Msc3lzLHRpbWUsc2VjcmV0cyx1dWlkLHVybGxpYi5yZXF1ZXN0CmZyb20gcGF0aGxpYiBpbXBvcnQgUGF0aAppbXBvcnQgaGFuZHMgYXMgaApQSU49JzAwMzE5NTc1NWFiN2QwODI5NmQ1NDM2NGQ1MmE5ZGM1NjQ5YzRmOTlmY2M5MjIzNzdiNzQwZjM5MDEwMzQ3OTknCkhBTkRTX1BJTj0nMDYzMWExOWRkNDAwZDA0NDAwZWE4MmJmOWYwODc0MzVhN2Y2ZDVmZjU3YjgwM2JiMGU4ZjViNDZlM2M0Y2UyYicKUk9VVEU9Jy9oYW5kcy1zOS9oMi9yZXBvcnQtdjEnCkNPUkU9J2h0dHBzOi8vam92a2lva2dvcnB3ZmJsY215Y2Uuc3VwYWJhc2UuY28vZnVuY3Rpb25zL3YxL2dwb3MtY29yZScKREVWSUNFPSdjb3JlLWQ4ODEzNTg0MzA3MThjYmVhNGFmY2IxOScKZGVmIHJlYWRfcmVwb3J0KGhvbWUsaSk6CiBpZiB0eXBlKGkpIT1zdHIgb3Igc3RyKHV1aWQuVVVJRChpKSkhPWkgb3IgdXVpZC5VVUlEKGkpLnZlcnNpb24hPTQ6aC5ob2xkKCdIT0xEX0lEJykKIGJhc2Usc3RvcD1oLnByZWZsaWdodChob21lKTtoLmRpcmVjdG9yeShiYXNlLydSZXBvcnRzJyxUcnVlKQogcmF3PWgucmVhZF9wcml2YXRlKGJhc2UvJ1JlcG9ydHMnLyhpKycuanNvbicpLDEwMjQpO2Q9anNvbi5sb2FkcyhyYXcuZGVjb2RlKCdhc2NpaScpKQogaWYgdHlwZShkKSE9ZGljdCBvciBzZXQoZCkhPXsnc2NoZW1hJywnb3BlcmF0aW9uJywncGFyY2VsX2lkJywnbmFtZScsJ3NoYTI1NicsJ3NpemUnLCdvdXRjb21lJywnc2NvcGUnfSBvciBkWydwYXJjZWxfaWQnXSE9aSBvciBkWydzY2hlbWEnXSE9aC5TQ0hFTUEgb3IgZFsnb3BlcmF0aW9uJ10hPSdJTkJPWF9WRVJJRllfVjEnIG9yIGRbJ291dGNvbWUnXSE9J1ZFUklGSUVEJyBvciBkWydzY29wZSddIT0nTE9DQUxfT0JTRVJWQVRJT05fT05MWScgb3IgaC53aXJlKGQpIT1yYXc6aC5ob2xkKCdIT0xEX1JFUE9SVCcpCiBoLm1ldGFkYXRhKGksZFsnbmFtZSddLGRbJ3NoYTI1NiddLGRbJ3NpemUnXSkKIGlmIGgucHJlZmxpZ2h0KGhvbWUpWzFdIT1zdG9wOmguaG9sZCgnSE9MRF9TVE9QX0NIQU5HRUQnKQogcmV0dXJuIHJhdwoKZGVmIHNpZ25lcihob21lKToKIGJhc2UsXz1oLnByZWZsaWdodChob21lKTtwPWJhc2UvJ3M5X2pvYjAwM19jb3JlX2NsaWVudF92MDEucHknO2I9aC5yZWFkX3ByaXZhdGUocCwxNjM4NCkKIGlmIGguZGlnZXN0KGIpIT1QSU46aC5ob2xkKCdIT0xEX1NJR05FUl9QSU4nKQogbnM9eydfX25hbWVfXyc6J2hhbmRzX3JlcG9ydF9zaWduZXInLCdfX2ZpbGVfXyc6c3RyKHApfTtleGVjKGNvbXBpbGUoYixzdHIocCksJ2V4ZWMnKSxucykKIGlmIG5zWydDT1JFJ10hPUNPUkUgb3IgbnNbJ0RFVklDRSddIT1ERVZJQ0U6aC5ob2xkKCdIT0xEX1NJR05FUl9TQ09QRScpCiByZXR1cm4gbnMKCmRlZiB2YWxpZGF0ZV9hY2socmVwbHksaSxkaWdlc3QpOgogaWYgbm90IDE8PWxlbihyZXBseSk8PTUxMjpoLmhvbGQoJ0hPTERfQUNLX1NJWkUnKQogZGVmIHVuaXF1ZShwYWlycyk6CiAgZD17fQogIGZvciBrLHYgaW4gcGFpcnM6CiAgIGlmIGsgaW4gZDpoLmhvbGQoJ0hPTERfQUNLX0RVUExJQ0FURScpCiAgIGRba109dgogIHJldHVybiBkCiBkPWpzb24ubG9hZHMocmVwbHkuZGVjb2RlKCdhc2NpaScpLG9iamVjdF9wYWlyc19ob29rPXVuaXF1ZSkKIGlmIHR5cGUoZCkhPWRpY3Qgb3Igc2V0KGQpIT17J3N0YXR1cycsJ3JlcG9ydF9zaGEyNTYnLCdwYXJjZWxfaWQnLCdzY29wZSd9IG9yIGRbJ3N0YXR1cyddIG5vdCBpbiAoJ1JFUE9SVF9SRUNPUkRFRCcsJ1JFUE9SVF9BTFJFQURZX1JFQ09SREVEJykgb3IgZFsncmVwb3J0X3NoYTI1NiddIT1kaWdlc3Qgb3IgZFsncGFyY2VsX2lkJ10hPWkgb3IgZFsnc2NvcGUnXSE9J0xPQ0FMX09CU0VSVkFUSU9OX09OTFknOmguaG9sZCgnSE9MRF9BQ0tfTUlTTUFUQ0gnKQogcmV0dXJuIGRbJ3N0YXR1cyddCgpkZWYgX3NlbmQoaG9tZSxpLHNpZ24sb3BlbmVyKToKICMgVGVzdCBpbmplY3Rpb24gb25seS4gUmVhbCBDTEkgcmVtYWlucyBIT0xEIHVudGlsIHJlbGVhc2UvdHJhbnNwb3J0IHF1YWxpZmljYXRpb24uCiBpZiBoLmRpZ2VzdChQYXRoKGguX19maWxlX18pLnJlYWRfYnl0ZXMoKSkhPUhBTkRTX1BJTjpoLmhvbGQoJ0hPTERfSEFORFNfUElOJykKIGJhc2Usc3RvcD1oLnByZWZsaWdodChob21lKTtyYXc9cmVhZF9yZXBvcnQoaG9tZSxpKTtkaWdlc3Q9aC5kaWdlc3QocmF3KQogdHM9c3RyKGludCh0aW1lLnRpbWUoKSoxMDAwKSk7bm9uY2U9c2VjcmV0cy50b2tlbl9oZXgoMTYpCiBzaWduYXR1cmU9c2lnbignUE9TVCcsUk9VVEUscmF3LHRzLG5vbmNlKQogaWYgcmVhZF9yZXBvcnQoaG9tZSxpKSE9cmF3IG9yIGgucHJlZmxpZ2h0KGhvbWUpWzFdIT1zdG9wOmguaG9sZCgnSE9MRF9DVVNUT0RZX0NIQU5HRUQnKQogcmVxPXVybGxpYi5yZXF1ZXN0LlJlcXVlc3QoQ09SRStST1VURSxkYXRhPXJhdyxtZXRob2Q9J1BPU1QnLGhlYWRlcnM9eydDb250ZW50LVR5cGUnOidhcHBsaWNhdGlvbi9qc29uJywneC1jb3JlLWRldmljZSc6REVWSUNFLCd4LWNvcmUtdHMnOnRzLCd4LWNvcmUtbm9uY2UnOm5vbmNlLCd4LWNvcmUtc2lnbmF0dXJlJzpzaWduYXR1cmV9KQogdHJ5OgogIHdpdGggb3BlbmVyLm9wZW4ocmVxLHRpbWVvdXQ9MTIpIGFzIHJlc3BvbnNlOgogICBpZiByZXNwb25zZS5zdGF0dXMhPTIwMDpoLmhvbGQoJ0hPTERfSFRUUF9TVEFUVVMnKQogICBhY2s9cmVzcG9uc2UucmVhZCg1MTMpCiBleGNlcHQgKE9TRXJyb3IsVGltZW91dEVycm9yKSBhcyBlOnJhaXNlIFZhbHVlRXJyb3IoJ0hPTERfUkVUVVJOX1VOQ0VSVEFJTl9DSEVDS19GSVJTVCcpIGZyb20gZQogc3RhdHVzPXZhbGlkYXRlX2FjayhhY2ssaSxkaWdlc3QpCiBpZiByZWFkX3JlcG9ydChob21lLGkpIT1yYXcgb3IgaC5wcmVmbGlnaHQoaG9tZSlbMV0hPXN0b3A6aC5ob2xkKCdIT0xEX1BPU1RfUkVUVVJOX0NVU1RPRFknKQogcmV0dXJuIHN0YXR1cwoKZGVmIG1ha2Vfb3BlbmVyKG5zKTpyZXR1cm4gdXJsbGliLnJlcXVlc3QuYnVpbGRfb3BlbmVyKHVybGxpYi5yZXF1ZXN0LlByb3h5SGFuZGxlcih7fSksbnNbJ05vUmVkaXJlY3QnXSgpKQppZiBfX25hbWVfXz09J19fbWFpbl9fJzoKIHByaW50KCdIT0xEX0xJVkVfUkVQT1JUX05PVF9BUFBST1ZFRF9PUl9ERVBMT1lFRCcpO3N5cy5leGl0KDQ1KQo='

def load(home):
 base=home/'GPOS'/'Hands'
 for p in (home/'GPOS',base):
  st=p.lstat()
  if not stat.S_ISDIR(st.st_mode) or st.st_uid!=os.getuid() or st.st_mode&0o022:raise ValueError('HOLD_DIRECTORY')
 p=base/'hands.py'
 with os.fdopen(os.open(p,os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK),'rb') as f:
  st=os.fstat(f.fileno())
  if not stat.S_ISREG(st.st_mode) or st.st_uid!=os.getuid() or st.st_mode&0o177 or st.st_nlink!=1 or st.st_size!=5521:raise ValueError('HOLD_HANDS_FILE')
  raw=f.read(5522)
 if hashlib.sha256(raw).hexdigest()!=HANDS_PIN:raise ValueError('HOLD_HANDS_PIN')
 h=types.ModuleType('hands');h.__file__=str(p);exec(compile(raw,str(p),'exec'),h.__dict__)
 b=base64.b64decode(SENDER_B64,validate=True)
 if hashlib.sha256(b).hexdigest()!=SENDER_PIN:raise ValueError('HOLD_SENDER_PIN')
 s=types.ModuleType('hands_v02_sender');old=sys.modules.get('hands');sys.modules['hands']=h
 try:exec(compile(b,'<pinned-report-sender>','exec'),s.__dict__)
 finally:
  if old is None:sys.modules.pop('hands',None)
  else:sys.modules['hands']=old
 return h,s

def receiver(home,h):
 base,_=h.preflight(home);p=base/'receive_only_fix02.py';b=h.read_private(p,16384)
 if h.digest(b)!=h.PIN:raise ValueError('HOLD_RECEIVER_PIN')
 ns={'__name__':'hands_v02_receiver','__file__':str(p)};exec(compile(b,str(p),'exec'),ns)
 return ns

def inspect_route(s,opener):
 with opener.open(urllib.request.Request(s.CORE+'/health'),timeout=12) as r:
  if r.status!=200 or r.read(513)!=b'{"status":"READY","protocol":"gpos-core/0.4.1"}':raise ValueError('HOLD_HEALTH')
 try:
  with opener.open(urllib.request.Request(s.CORE+s.ROUTE,data=b'{}',method='POST',headers={'Content-Type':'application/json'}),timeout=12):raise ValueError('HOLD_UNSIGNED_ACCEPTED')
 except urllib.error.HTTPError as e:
  with e:
   if e.code!=401 or e.read(513)!=b'{"error":"HOLD_SIGNATURE_OR_CONTEXT"}':raise ValueError('HOLD_NEW_REPORT_ROUTE')

def valid_id(i):
 if type(i)!=str or str(uuid.UUID(i))!=i or uuid.UUID(i).version!=4:raise ValueError('HOLD_ID')

def reserve(home,h,i):
 base,stop=h.preflight(home);d=base/'Reports'
 d.mkdir(mode=0o700,exist_ok=True);h.directory(d,True)
 # Persist one attempt before any receive/signing. Never auto-remove on failure.
 if (d/(i+'.json')).exists() or (d/(i+'.json')).is_symlink():raise ValueError('HOLD_PREVIOUS_REPORT_CHECK_FIRST')
 fd=os.open(d,os.O_DIRECTORY|os.O_NOFOLLOW)
 try:
  try:f=os.open(i+'.v02-attempt',os.O_WRONLY|os.O_CREAT|os.O_EXCL|os.O_NOFOLLOW,0o600,dir_fd=fd)
  except FileExistsError:raise ValueError('HOLD_PREVIOUS_ATTEMPT_CHECK_FIRST')
  with os.fdopen(f,'wb') as out:out.write(b'RECEIVE_AND_REPORT_V02\n');out.flush();os.fsync(out.fileno())
  os.fsync(fd)
 finally:os.close(fd)
 fd=os.open(base,os.O_DIRECTORY|os.O_NOFOLLOW)
 try:os.fsync(fd)
 finally:os.close(fd)
 if h.preflight(home)[1]!=stop:raise ValueError('HOLD_STOP_CHANGED')

def receive_report(home,i,h,s,r,request,opener,sign_factory):
 valid_id(i);base,stop=h.preflight(home)
 # Gate the new route before receiving. Scope is exactly this expected parcel.
 inspect_route(s,opener)
 if h.preflight(home)[1]!=stop:raise ValueError('HOLD_STOP_CHANGED')
 reserve(home,h,i)
 v=request(r['NEXT'])
 if v is None:raise ValueError('HOLD_NO_PARCEL_CHECK_FIRST')
 j,n,d,z,_=r['parse'](v)
 if j!=i:raise ValueError('HOLD_WRONG_PARCEL_NO_ACK')
 if h.preflight(home)[1]!=stop:raise ValueError('HOLD_STOP_CHANGED')
 ack=r['stage'](base/'Inbox',v)
 raw=h.report(home,i,n,d,z);h.save(home,i,raw)
 if h.preflight(home)[1]!=stop:raise ValueError('HOLD_STOP_CHANGED')
 if request(r['ACK'],ack)!={'status':'RECEIVED','id':i}:raise ValueError('HOLD_ACK_UNCERTAIN_CHECK_FIRST')
 if s.read_report(home,i)!=raw or h.preflight(home)[1]!=stop:raise ValueError('HOLD_CUSTODY_CHANGED')
 sign=sign_factory()
 def bound_sign(method,path,body,ts,nonce):
  if method!='POST' or path!=s.ROUTE or body!=raw or h.preflight(home)[1]!=stop:raise ValueError('HOLD_SIGN_SCOPE_CHANGED')
  return sign(method,path,body,ts,nonce)
 status=s._send(home,i,bound_sign,opener)
 if h.preflight(home)[1]!=stop:raise ValueError('HOLD_STOP_CHANGED_CHECK_FIRST')
 return status

def install(home,source,h):
 base,_=h.preflight(home)
 raw=h.read_private(source,32768)
 # The caller MUST hash-check this exact source before invoking --install.
 pin=h.digest(raw)
 launcher=('set -eu\ncd "$HOME/GPOS/Hands"\nprintf "%s  hands_v02.py\\n" '+pin+' | sha256sum -c -\nexec timeout -k 5s 100s python3 -I -B hands_v02.py "$@"\n').encode()
 for n,data in [('hands_v02.py',raw),('hands_v02',launcher)]:
  p=base/n
  try:fd=os.open(p,os.O_WRONLY|os.O_CREAT|os.O_EXCL|os.O_NOFOLLOW,0o600)
  except FileExistsError:
   if h.read_private(p,32768)!=data:raise ValueError('HOLD_INSTALL_CONFLICT')
  else:
   with os.fdopen(fd,'wb') as f:f.write(data);f.flush();os.fsync(f.fileno())
  if h.read_private(p,32768)!=data:raise ValueError('HOLD_INSTALL_READBACK')
 fd=os.open(base,os.O_DIRECTORY|os.O_NOFOLLOW)
 try:os.fsync(fd)
 finally:os.close(fd)
 return 'HANDS_V02_LOCAL_READY'

def main(args):
 home=Path.home();h,s=load(home);base,_=h.preflight(home);r=receiver(home,h);ns=s.signer(home)
 if args==['--install']:
  print(install(home,Path(__file__).absolute(),h));return
 if args==['status']:print('HANDS_V02_LOCAL_READY');return
 if len(args)==2 and args[0]=='recover':
  valid_id(args[1]);print(s.read_report(home,args[1]).decode('ascii'));return
 if len(args)!=2 or args[0]!='receive':raise ValueError('HOLD_EXPLICIT_RECEIVE_UUID')
 i=args[1];valid_id(i)
 # H1 transport is already approved. New report key use requires actual Owner scope.
 # Lazy request creation so a bad health/unsigned check or prior attempt never opens key.
 request=None
 def call(*a):
  nonlocal request
  if request is None:request=r['transport'](home)
  return request(*a)
 def sign_factory():
  key=ns['private_key_location'](home)
  return lambda *a:ns['signature'](*a,key)
 result=receive_report(home,i,h,s,r,call,s.make_opener(ns),sign_factory)
 print('HANDS_V02_RECEIVE_REPORT_PASS',result,flush=True)
if __name__=='__main__':
 try:main(sys.argv[1:])
 except Exception as e:print('HANDS_V02_HOLD_CHECK_FIRST',type(e).__name__,str(e)[:120],flush=True);sys.exit(45)
