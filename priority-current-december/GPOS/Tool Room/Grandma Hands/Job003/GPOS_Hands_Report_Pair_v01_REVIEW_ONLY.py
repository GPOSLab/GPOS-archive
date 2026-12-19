#!/usr/bin/env python3
"""Source candidate, bounded pair qualification only. No parcel execution.
--preflight performs local checks without network or key use.
--send-approved requires the separate actual Owner release approval.
Run with python3 -I -B under a 100s foreground timeout (+5s grace).
"""
import base64, hashlib, json, os, sys, types, urllib.request, urllib.error
from pathlib import Path
HANDS_PIN='0631a19dd400d04400ea82bf9f087435a7f6d5ff57b803bb0e8f5b46e3c4ce2b'
SENDER_PIN='be5f7e12ec1efa94d669c8848282bcdc6022dc316987c1ec56f71e3a8918460b'
SENDER_B64='IiIiUmV1c2FibGUgcmVwb3J0IHRyYW5zcG9ydCBjYW5kaWRhdGUuIE5vIGxpdmUgQ0xJIG9yIGV4ZWN1dGlvbi4gRXhpc3Rpbmcgc2F2ZWQgcmVwb3J0IG9ubHkuIiIiCmltcG9ydCBqc29uLGhhc2hsaWIsb3Msc3lzLHRpbWUsc2VjcmV0cyx1dWlkLHVybGxpYi5yZXF1ZXN0CmZyb20gcGF0aGxpYiBpbXBvcnQgUGF0aAppbXBvcnQgaGFuZHMgYXMgaApQSU49JzAwMzE5NTc1NWFiN2QwODI5NmQ1NDM2NGQ1MmE5ZGM1NjQ5YzRmOTlmY2M5MjIzNzdiNzQwZjM5MDEwMzQ3OTknCkhBTkRTX1BJTj0nMDYzMWExOWRkNDAwZDA0NDAwZWE4MmJmOWYwODc0MzVhN2Y2ZDVmZjU3YjgwM2JiMGU4ZjViNDZlM2M0Y2UyYicKUk9VVEU9Jy9oYW5kcy1zOS9oMi9yZXBvcnQtdjEnCkNPUkU9J2h0dHBzOi8vam92a2lva2dvcnB3ZmJsY215Y2Uuc3VwYWJhc2UuY28vZnVuY3Rpb25zL3YxL2dwb3MtY29yZScKREVWSUNFPSdjb3JlLWQ4ODEzNTg0MzA3MThjYmVhNGFmY2IxOScKZGVmIHJlYWRfcmVwb3J0KGhvbWUsaSk6CiBpZiB0eXBlKGkpIT1zdHIgb3Igc3RyKHV1aWQuVVVJRChpKSkhPWkgb3IgdXVpZC5VVUlEKGkpLnZlcnNpb24hPTQ6aC5ob2xkKCdIT0xEX0lEJykKIGJhc2Usc3RvcD1oLnByZWZsaWdodChob21lKTtoLmRpcmVjdG9yeShiYXNlLydSZXBvcnRzJyxUcnVlKQogcmF3PWgucmVhZF9wcml2YXRlKGJhc2UvJ1JlcG9ydHMnLyhpKycuanNvbicpLDEwMjQpO2Q9anNvbi5sb2FkcyhyYXcuZGVjb2RlKCdhc2NpaScpKQogaWYgdHlwZShkKSE9ZGljdCBvciBzZXQoZCkhPXsnc2NoZW1hJywnb3BlcmF0aW9uJywncGFyY2VsX2lkJywnbmFtZScsJ3NoYTI1NicsJ3NpemUnLCdvdXRjb21lJywnc2NvcGUnfSBvciBkWydwYXJjZWxfaWQnXSE9aSBvciBkWydzY2hlbWEnXSE9aC5TQ0hFTUEgb3IgZFsnb3BlcmF0aW9uJ10hPSdJTkJPWF9WRVJJRllfVjEnIG9yIGRbJ291dGNvbWUnXSE9J1ZFUklGSUVEJyBvciBkWydzY29wZSddIT0nTE9DQUxfT0JTRVJWQVRJT05fT05MWScgb3IgaC53aXJlKGQpIT1yYXc6aC5ob2xkKCdIT0xEX1JFUE9SVCcpCiBoLm1ldGFkYXRhKGksZFsnbmFtZSddLGRbJ3NoYTI1NiddLGRbJ3NpemUnXSkKIGlmIGgucHJlZmxpZ2h0KGhvbWUpWzFdIT1zdG9wOmguaG9sZCgnSE9MRF9TVE9QX0NIQU5HRUQnKQogcmV0dXJuIHJhdwoKZGVmIHNpZ25lcihob21lKToKIGJhc2UsXz1oLnByZWZsaWdodChob21lKTtwPWJhc2UvJ3M5X2pvYjAwM19jb3JlX2NsaWVudF92MDEucHknO2I9aC5yZWFkX3ByaXZhdGUocCwxNjM4NCkKIGlmIGguZGlnZXN0KGIpIT1QSU46aC5ob2xkKCdIT0xEX1NJR05FUl9QSU4nKQogbnM9eydfX25hbWVfXyc6J2hhbmRzX3JlcG9ydF9zaWduZXInLCdfX2ZpbGVfXyc6c3RyKHApfTtleGVjKGNvbXBpbGUoYixzdHIocCksJ2V4ZWMnKSxucykKIGlmIG5zWydDT1JFJ10hPUNPUkUgb3IgbnNbJ0RFVklDRSddIT1ERVZJQ0U6aC5ob2xkKCdIT0xEX1NJR05FUl9TQ09QRScpCiByZXR1cm4gbnMKCmRlZiB2YWxpZGF0ZV9hY2socmVwbHksaSxkaWdlc3QpOgogaWYgbm90IDE8PWxlbihyZXBseSk8PTUxMjpoLmhvbGQoJ0hPTERfQUNLX1NJWkUnKQogZGVmIHVuaXF1ZShwYWlycyk6CiAgZD17fQogIGZvciBrLHYgaW4gcGFpcnM6CiAgIGlmIGsgaW4gZDpoLmhvbGQoJ0hPTERfQUNLX0RVUExJQ0FURScpCiAgIGRba109dgogIHJldHVybiBkCiBkPWpzb24ubG9hZHMocmVwbHkuZGVjb2RlKCdhc2NpaScpLG9iamVjdF9wYWlyc19ob29rPXVuaXF1ZSkKIGlmIHR5cGUoZCkhPWRpY3Qgb3Igc2V0KGQpIT17J3N0YXR1cycsJ3JlcG9ydF9zaGEyNTYnLCdwYXJjZWxfaWQnLCdzY29wZSd9IG9yIGRbJ3N0YXR1cyddIG5vdCBpbiAoJ1JFUE9SVF9SRUNPUkRFRCcsJ1JFUE9SVF9BTFJFQURZX1JFQ09SREVEJykgb3IgZFsncmVwb3J0X3NoYTI1NiddIT1kaWdlc3Qgb3IgZFsncGFyY2VsX2lkJ10hPWkgb3IgZFsnc2NvcGUnXSE9J0xPQ0FMX09CU0VSVkFUSU9OX09OTFknOmguaG9sZCgnSE9MRF9BQ0tfTUlTTUFUQ0gnKQogcmV0dXJuIGRbJ3N0YXR1cyddCgpkZWYgX3NlbmQoaG9tZSxpLHNpZ24sb3BlbmVyKToKICMgVGVzdCBpbmplY3Rpb24gb25seS4gUmVhbCBDTEkgcmVtYWlucyBIT0xEIHVudGlsIHJlbGVhc2UvdHJhbnNwb3J0IHF1YWxpZmljYXRpb24uCiBpZiBoLmRpZ2VzdChQYXRoKGguX19maWxlX18pLnJlYWRfYnl0ZXMoKSkhPUhBTkRTX1BJTjpoLmhvbGQoJ0hPTERfSEFORFNfUElOJykKIGJhc2Usc3RvcD1oLnByZWZsaWdodChob21lKTtyYXc9cmVhZF9yZXBvcnQoaG9tZSxpKTtkaWdlc3Q9aC5kaWdlc3QocmF3KQogdHM9c3RyKGludCh0aW1lLnRpbWUoKSoxMDAwKSk7bm9uY2U9c2VjcmV0cy50b2tlbl9oZXgoMTYpCiBzaWduYXR1cmU9c2lnbignUE9TVCcsUk9VVEUscmF3LHRzLG5vbmNlKQogaWYgcmVhZF9yZXBvcnQoaG9tZSxpKSE9cmF3IG9yIGgucHJlZmxpZ2h0KGhvbWUpWzFdIT1zdG9wOmguaG9sZCgnSE9MRF9DVVNUT0RZX0NIQU5HRUQnKQogcmVxPXVybGxpYi5yZXF1ZXN0LlJlcXVlc3QoQ09SRStST1VURSxkYXRhPXJhdyxtZXRob2Q9J1BPU1QnLGhlYWRlcnM9eydDb250ZW50LVR5cGUnOidhcHBsaWNhdGlvbi9qc29uJywneC1jb3JlLWRldmljZSc6REVWSUNFLCd4LWNvcmUtdHMnOnRzLCd4LWNvcmUtbm9uY2UnOm5vbmNlLCd4LWNvcmUtc2lnbmF0dXJlJzpzaWduYXR1cmV9KQogdHJ5OgogIHdpdGggb3BlbmVyLm9wZW4ocmVxLHRpbWVvdXQ9MTIpIGFzIHJlc3BvbnNlOgogICBpZiByZXNwb25zZS5zdGF0dXMhPTIwMDpoLmhvbGQoJ0hPTERfSFRUUF9TVEFUVVMnKQogICBhY2s9cmVzcG9uc2UucmVhZCg1MTMpCiBleGNlcHQgKE9TRXJyb3IsVGltZW91dEVycm9yKSBhcyBlOnJhaXNlIFZhbHVlRXJyb3IoJ0hPTERfUkVUVVJOX1VOQ0VSVEFJTl9DSEVDS19GSVJTVCcpIGZyb20gZQogc3RhdHVzPXZhbGlkYXRlX2FjayhhY2ssaSxkaWdlc3QpCiBpZiByZWFkX3JlcG9ydChob21lLGkpIT1yYXcgb3IgaC5wcmVmbGlnaHQoaG9tZSlbMV0hPXN0b3A6aC5ob2xkKCdIT0xEX1BPU1RfUkVUVVJOX0NVU1RPRFknKQogcmV0dXJuIHN0YXR1cwoKZGVmIG1ha2Vfb3BlbmVyKG5zKTpyZXR1cm4gdXJsbGliLnJlcXVlc3QuYnVpbGRfb3BlbmVyKHVybGxpYi5yZXF1ZXN0LlByb3h5SGFuZGxlcih7fSksbnNbJ05vUmVkaXJlY3QnXSgpKQppZiBfX25hbWVfXz09J19fbWFpbl9fJzoKIHByaW50KCdIT0xEX0xJVkVfUkVQT1JUX05PVF9BUFBST1ZFRF9PUl9ERVBMT1lFRCcpO3N5cy5leGl0KDQ1KQo='
EXPECTED={'658801a6-ddbd-447d-9833-15b6d3d71ed4': {'bytes': 292, 'sha256': '5bf8746c92315b09aeecc3c18c67768e2fc19b40d56147973f54d086ef7b4694'}, '49c37e10-c0d7-4b05-b702-51348f6ac094': {'bytes': 298, 'sha256': '7edf438d774864811f0a77394e408a5ecb6ee75dd0cde5e73baeb8462e0f56aa'}}

def load(home):
 base=home/'GPOS'/'Hands'
 for d in (home/'GPOS',base):
  s=d.lstat()
  import stat
  if not stat.S_ISDIR(s.st_mode) or s.st_uid!=os.getuid() or s.st_mode&0o022:raise ValueError('HOLD_DIRECTORY')
 # Load only exact existing installed trusted module, never unpinned inbox code.
 with os.fdopen(os.open(base/'hands.py',os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK),'rb') as f:
  s=os.fstat(f.fileno())
  if not stat.S_ISREG(s.st_mode) or s.st_uid!=os.getuid() or s.st_mode&0o177 or s.st_nlink!=1 or s.st_size!=5521:raise ValueError('HOLD_HANDS_FILE')
  raw=f.read(5522)
 if hashlib.sha256(raw).hexdigest()!=HANDS_PIN:raise ValueError('HOLD_HANDS_PIN')
 h=types.ModuleType('hands');h.__file__=str(base/'hands.py');sys.modules['hands']=h;exec(compile(raw,h.__file__,'exec'),h.__dict__)
 b=base64.b64decode(SENDER_B64,validate=True)
 if hashlib.sha256(b).hexdigest()!=SENDER_PIN:raise ValueError('HOLD_SENDER_PIN')
 s=types.ModuleType('hands_report_pair_sender');exec(compile(b,'<pinned-report-sender>','exec'),s.__dict__)
 return h,s

def preflight(home,h,s):
 stop=h.preflight(home)[1];ns=s.signer(home)
 for i,v in EXPECTED.items():
  raw=s.read_report(home,i)
  if len(raw)!=v['bytes'] or h.digest(raw)!=v['sha256']:raise ValueError('HOLD_REPORT_PAIR_MISMATCH')
 if h.preflight(home)[1]!=stop:raise ValueError('HOLD_STOP_CHANGED')
 return stop,ns

def inspect_route(s,opener):
 with opener.open(urllib.request.Request(s.CORE+'/health'),timeout=12) as r:
  if r.status!=200 or r.read(513)!=b'{"status":"READY","protocol":"gpos-core/0.4.1"}':raise ValueError('HOLD_HEALTH')
 try:
  with opener.open(urllib.request.Request(s.CORE+s.ROUTE,data=b'{}',method='POST',headers={'Content-Type':'application/json'}),timeout=12) as r:
   raise ValueError('HOLD_UNSIGNED_ACCEPTED')
 except urllib.error.HTTPError as e:
  with e:
   if e.code!=401 or e.read(513)!=b'{"error":"HOLD_SIGNATURE_OR_CONTEXT"}':raise ValueError('HOLD_NEW_REPORT_ROUTE')

def send_pair(home,h,s,stop,ns,opener):
 inspect_route(s,opener)
 # Key access only after both saved report checks and live route inspection.
 if h.preflight(home)[1]!=stop:raise ValueError('HOLD_STOP_CHANGED')
 key=ns['private_key_location'](home)
 for i,v in EXPECTED.items():
  if h.preflight(home)[1]!=stop or h.digest(s.read_report(home,i))!=v['sha256']:raise ValueError('HOLD_REPORT_PAIR_CHANGED')
  result=s._send(home,i,lambda *a:ns['signature'](*a,key),opener)
  print(i,result,flush=True)
 return 'HANDS_REPORT_PAIR_RETURNED'

def main(args):
 if args not in (['--preflight'],['--send-approved']):raise ValueError('HOLD_EXPLICIT_MODE')
 home=Path.home();h,s=load(home);stop,ns=preflight(home,h,s)
 print('HANDS_REPORT_PAIR_PREFLIGHT_OK',flush=True)
 if args==['--send-approved']:print(send_pair(home,h,s,stop,ns,s.make_opener(ns)),flush=True)
if __name__=='__main__':
 try:main(sys.argv[1:])
 except Exception as e:print('HANDS_REPORT_PAIR_HOLD_CHECK_FIRST',type(e).__name__,flush=True);sys.exit(45)
