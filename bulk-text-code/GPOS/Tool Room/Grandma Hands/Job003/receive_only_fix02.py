"""Job003 receive-only extension; manual foreground session, never executes payloads."""
import base64, hashlib, json, os, re, runpy, secrets, stat, sys, tempfile, time, urllib.request, uuid
from pathlib import Path
PIN='003195755ab7d08296d54364d52a9dc5649c4f99fcc922377b740f3901034799'
NEXT='/hands-s9/inbox/next'; ACK='/hands-s9/inbox/receipt'
LIMIT=262144; WIRE=360000
NAME=re.compile(r'[A-Za-z0-9][A-Za-z0-9_.-]{0,95}\.(?:txt|py|json|zip|svg|png|md)\Z')
SHA=re.compile(r'[0-9a-f]{64}\Z')
def digest(b):return hashlib.sha256(b).hexdigest()
def unique(pairs):
 d={}
 for k,v in pairs:
  if k in d:raise ValueError('duplicate field')
  d[k]=v
 return d
def parse(v):
 if type(v)!=dict or set(v)!={'id','name','sha256','size','body_b64'}:raise ValueError('envelope')
 i,n,h,z,b=(v[k] for k in ('id','name','sha256','size','body_b64'))
 if type(i)!=str or str(uuid.UUID(i))!=i or uuid.UUID(i).version!=4:raise ValueError('id')
 if type(n)!=str or not NAME.fullmatch(n) or '..' in n:raise ValueError('name')
 if type(h)!=str or not SHA.fullmatch(h) or type(z)!=int or not 1<=z<=LIMIT:raise ValueError('metadata')
 if type(b)!=str or len(b)>4*((LIMIT+2)//3):raise ValueError('body size')
 raw=base64.b64decode(b,validate=True)
 if len(raw)!=z or digest(raw)!=h or base64.b64encode(raw).decode()!=b:raise ValueError('body integrity')
 return i,n,h,z,raw
def private_dir(p):
 if p.is_symlink() or not p.is_dir():raise ValueError('unsafe directory')
 s=p.stat()
 if s.st_uid!=os.getuid() or s.st_mode&0o077:raise ValueError('directory permissions')
def same(p,h,z):
 fd=os.open(p,os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK)
 with os.fdopen(fd,'rb') as f:
  s=os.fstat(f.fileno())
  if not stat.S_ISREG(s.st_mode) or s.st_uid!=os.getuid() or s.st_mode&0o077 or s.st_mode&0o111 or s.st_size!=z or digest(f.read(z+1))!=h:raise ValueError('existing file conflict')
def stage(inbox,v):
 i,n,h,z,raw=parse(v);private_dir(inbox)
 dest=inbox/(i+'--'+n)
 # Android may deny hard links even inside Termux private storage.
 # Exclusive create never replaces an existing file. A crash/failed write
 # can leave an incomplete file; subsequent verification HOLDs, never ACKs.
 try:fd=os.open(dest,os.O_WRONLY|os.O_CREAT|os.O_EXCL|os.O_NOFOLLOW,0o600)
 except FileExistsError:pass
 else:
  with os.fdopen(fd,'wb') as f:f.write(raw);f.flush();os.fsync(f.fileno())
 same(dest,h,z)
 dfd=os.open(inbox,os.O_DIRECTORY|os.O_NOFOLLOW)
 try:os.fsync(dfd)
 finally:os.close(dfd)
 return {'id':i,'sha256':h,'size':z}
def transport(home):
 p=home/'GPOS/Hands/s9_job003_core_client_v01.py'
 if p.is_symlink() or digest(p.read_bytes())!=PIN:raise ValueError('original client pin')
 # Only the existing trusted local client is loaded, never an inbox payload.
 c=runpy.run_path(str(p));key=c['private_key_location'](home)
 opener=urllib.request.build_opener(urllib.request.ProxyHandler({}),c['NoRedirect']())
 def request(path,value=None):
  if (path,value is None) not in ((NEXT,True),(ACK,False)):raise ValueError('route')
  method='GET' if value is None else 'POST';body=b'' if value is None else c['json_bytes'](value)
  ts=str(int(time.time()*1000));nonce=secrets.token_hex(16)
  sig=c['signature'](method,path,body,ts,nonce,key)
  req=urllib.request.Request(c['CORE']+path,data=None if value is None else body,method=method,headers={'Content-Type':'application/json','x-core-device':c['DEVICE'],'x-core-ts':ts,'x-core-nonce':nonce,'x-core-signature':sig})
  with opener.open(req,timeout=12) as r:
   raw=r.read(WIRE+1)
   if r.status==204 and not raw:return None
   if r.status!=200 or len(raw)>WIRE:raise ValueError('response')
   return json.loads(raw,object_pairs_hook=unique)
 return request
def once(inbox,request):
 v=request(NEXT)
 if v is None:return False
 receipt=stage(inbox,v)
 if request(ACK,receipt)!={'status':'RECEIVED','id':receipt['id']}:raise ValueError('receipt not acknowledged')
 return True
def main():
 if sys.argv[1:]!=['--receive-one']:raise SystemExit('HOLD: explicit foreground receive-one only')
 home=Path.home();request=transport(home);inbox=home/'GPOS/Hands/Inbox'
 inbox.mkdir(mode=0o700,exist_ok=True);private_dir(inbox)
 # One file, maximum 120-second foreground polling window, no execution/boot hooks.
 deadline=time.monotonic()+120
 while time.monotonic()<deadline:
  if once(inbox,request):print('S9_FILE_RECEIVED_AND_ACKNOWLEDGED',flush=True);return
  time.sleep(5)
 print('S9_RECEIVE_WINDOW_EXPIRED',flush=True)
if __name__=='__main__':main()
