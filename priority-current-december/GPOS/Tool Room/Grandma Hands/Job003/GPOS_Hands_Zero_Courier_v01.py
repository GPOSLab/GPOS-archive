#!/usr/bin/env python3
"""Hands ZERO COURIER candidate: receive and inspect, never execute a parcel.
Future report transport is deliberately not live. Local Owner invocation only.
"""
import hashlib,json,os,re,stat,sys,uuid
from pathlib import Path
PIN='c8916c76ea3e1fd4d89e555d4b99df9eb42312b2a8b1d0777523531abe4ff5bb'
SCHEMA='gpos/hands/report/1'
LIMIT=262144
ARM=('LOCK','OWNER_BOOT_ENABLE','OWNER_BOOT_V02_ONE_SHOT','OWNER_STAGE13D_PROBE_ONCE','OWNER_STAGE13E_ONE_BOOT')
NAME=re.compile(r'[A-Za-z0-9][A-Za-z0-9_.-]{0,95}\.(?:txt|py|json|zip|svg|png|md)\Z')
SHA=re.compile(r'[0-9a-f]{64}\Z')
def digest(b):return hashlib.sha256(b).hexdigest()
def hold(msg):raise ValueError(msg)
def directory(p,private=False):
 s=p.lstat()
 if not stat.S_ISDIR(s.st_mode) or s.st_uid!=os.getuid() or s.st_mode&0o022 or (private and stat.S_IMODE(s.st_mode)!=0o700):hold('HOLD_DIRECTORY')
def preflight(home):
 h=home/'GPOS'/'Hands'
 for p in (home/'GPOS',h):directory(p)
 for p in (h/'Inbox',h/'Auto'):directory(p,True)
 s=(h/'Auto'/'STOP').lstat()
 if not stat.S_ISREG(s.st_mode) or s.st_uid!=os.getuid() or stat.S_IMODE(s.st_mode)!=0o600 or s.st_size or s.st_nlink!=1:hold('HOLD_STOP')
 for n in ARM:
  p=h/'Auto'/n
  if p.exists() or p.is_symlink():hold('HOLD_ACTIVE_OR_ARMED')
 return h,(s.st_dev,s.st_ino,s.st_mtime_ns,s.st_ctime_ns)
def read_private(p,limit):
 fd=os.open(p,os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK)
 with os.fdopen(fd,'rb') as f:
  s=os.fstat(f.fileno())
  if not stat.S_ISREG(s.st_mode) or s.st_uid!=os.getuid() or s.st_mode&0o177 or s.st_nlink!=1 or not 0<s.st_size<=limit:hold('HOLD_FILE')
  b=f.read(limit+1);t=os.fstat(f.fileno())
  if len(b)!=s.st_size or (s.st_size,s.st_mtime_ns,s.st_ctime_ns)!=(t.st_size,t.st_mtime_ns,t.st_ctime_ns):hold('HOLD_CHANGED')
 return b
def metadata(i,n,h,z):
 if type(i)!=str or str(uuid.UUID(i))!=i or uuid.UUID(i).version!=4:hold('HOLD_ID')
 if type(n)!=str or not NAME.fullmatch(n) or '..' in n:hold('HOLD_NAME')
 if type(h)!=str or not SHA.fullmatch(h) or type(z)!=int or not 1<=z<=LIMIT:hold('HOLD_METADATA')
def wire(d):return json.dumps(d,sort_keys=True,separators=(',',':'),ensure_ascii=True,allow_nan=False).encode('ascii')
def report(home,i,n,h,z):
 metadata(i,n,h,z);base,stop=preflight(home)
 # An observation is not an execution grant. Never read content outside Inbox.
 b=read_private(base/'Inbox'/(i+'--'+n),LIMIT)
 if len(b)!=z or digest(b)!=h:hold('HOLD_PARCEL_INTEGRITY')
 if preflight(home)[1]!=stop:hold('HOLD_STOP_CHANGED')
 return wire({'schema':SCHEMA,'operation':'INBOX_VERIFY_V1','parcel_id':i,'name':n,'sha256':h,'size':z,'outcome':'VERIFIED','scope':'LOCAL_OBSERVATION_ONLY'})
def save(home,i,raw):
 base,stop=preflight(home);out=base/'Reports'
 out.mkdir(mode=0o700,exist_ok=True);directory(out,True)
 parent=os.open(base,os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW)
 try:os.fsync(parent)
 finally:os.close(parent)
 fd=os.open(out,os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW)
 try:
  try:f=os.open(i+'.json',os.O_WRONLY|os.O_CREAT|os.O_EXCL|os.O_NOFOLLOW,0o600,dir_fd=fd)
  except FileExistsError:
   if read_private(out/(i+'.json'),1024)!=raw:hold('HOLD_REPORT_CONFLICT')
  else:
   with os.fdopen(f,'wb') as stream:stream.write(raw);stream.flush();os.fsync(stream.fileno())
  os.fsync(fd)
 finally:os.close(fd)
 if preflight(home)[1]!=stop:hold('HOLD_STOP_CHANGED')
 if read_private(out/(i+'.json'),1024)!=raw:hold('HOLD_REPORT_READBACK')
 return out/(i+'.json')
def receive(home):
 base,stop=preflight(home);p=base/'receive_only_fix02.py'
 b=read_private(p,16384)
 if digest(b)!=PIN:hold('HOLD_RECEIVER_PIN')
 # Only trusted, pinned installed receiver bytes are interpreted. No parcel code.
 code=compile(b,str(p),'exec');ns={'__name__':'hands_receiver','__file__':str(p)};exec(code,ns)
 request=ns['transport'](home);v=request(ns['NEXT'])
 if v is None:return 'HANDS_NO_FILE'
 i,n,h,z,_=ns['parse'](v)
 if preflight(home)[1]!=stop:hold('HOLD_STOP_CHANGED')
 ack=ns['stage'](base/'Inbox',v)
 raw=report(home,i,n,h,z);save(home,i,raw)
 if preflight(home)[1]!=stop:hold('HOLD_STOP_CHANGED')
 if request(ns['ACK'],ack)!={'status':'RECEIVED','id':i}:hold('HOLD_ACK_UNCERTAIN')
 return 'HANDS_RECEIVED_REPORT_SAVED_NOT_SENT'
def main(args):
 home=Path.home()
 if args==['receive']:
  # Bounded outer timeout belongs to the stable launcher, not to this module.
  print(receive(home));return 0
 if len(args)==5 and args[0]=='inspect':
  i,n,h,z=args[1:];raw=report(home,i,n,h,int(z));save(home,i,raw);print(raw.decode());return 0
 if len(args)==2 and args[0]=='recover':
  i=args[1]
  if str(uuid.UUID(i))!=i or uuid.UUID(i).version!=4:hold('HOLD_ID')
  base,stop=preflight(home);directory(base/'Reports',True)
  raw=read_private(base/'Reports'/(i+'.json'),1024)
  d=json.loads(raw.decode('ascii'))
  if type(d)!=dict or d.get('parcel_id')!=i or set(d)!={'schema','operation','parcel_id','name','sha256','size','outcome','scope'} or d['schema']!=SCHEMA or d['operation']!='INBOX_VERIFY_V1' or d['outcome']!='VERIFIED' or d['scope']!='LOCAL_OBSERVATION_ONLY' or raw!=wire(d):hold('HOLD_REPORT')
  metadata(i,d['name'],d['sha256'],d['size'])
  if preflight(home)[1]!=stop:hold('HOLD_STOP_CHANGED')
  print(raw.decode());return 0
 if args==['status']:
  preflight(home);print('HANDS_LOCAL_READY_REPORT_SEND_HOLD');return 0
 hold('HOLD_USE_RECEIVE_INSPECT_RECOVER_OR_STATUS')
if __name__=='__main__':
 try:sys.exit(main(sys.argv[1:]))
 except (OSError,ValueError,TimeoutError) as e:print('HANDS_HOLD',type(e).__name__,str(e)[:120],file=sys.stderr);sys.exit(45)
