from pathlib import Path
import hashlib, zlib, base64, json
base=Path(__file__).resolve().parent
files=('gpos_files_v1_1.py','hands_panel_v0_3.py','voice_controls_v0_2.js')
packet={}
for fn in files:
    d=(base/fn).read_bytes()
    packet[fn]={'sha256':hashlib.sha256(d).hexdigest(),'payload':base64.b85encode(zlib.compress(d,9)).decode('ascii')}
installer='''#!/data/data/com.termux/files/usr/bin/python3
"""One-time LOCAL GPOS Grandma Hands v0.3 setup, zero ZIP/cloud calls."""
from pathlib import Path
import os,sys,hashlib,zlib,base64,subprocess,time,urllib.request,shutil
PACKET = __PACKET__
BASE = Path.home()/'GPOS'/'LocalTools'/'Hands_v0_3'
def hold(s):
 print('GPOS_HANDS_VOICE_HOLD='+s,flush=True); raise SystemExit(40)
def ensure_dir(p):
 if p.is_symlink() or (p.exists() and not p.is_dir()): hold('UNSAFE_DIRECTORY')
 if not p.exists(): p.mkdir(mode=0o700)
def preflight():
 root=Path.home()/'storage/shared/GPOS'
 if not root.is_dir() or root.is_symlink():hold('MISSING_GPOS_STORAGE')
 for p in (Path.home()/'GPOS',Path.home()/'GPOS/LocalTools',BASE):
  if p.is_symlink() or (p.exists() and not p.is_dir()):hold('UNSAFE_PREEXISTING_DIR')
def unpack():
 out={}
 for name,item in PACKET.items():
  try: data=zlib.decompress(base64.b85decode(item['payload']))
  except Exception: hold('PAYLOAD_DECODE')
  if hashlib.sha256(data).hexdigest()!=item['sha256']:hold('SOURCE_PIN_'+name)
  out[name]=data
 return out
def install(files):
 for p in (Path.home()/'GPOS',Path.home()/'GPOS/LocalTools',BASE):ensure_dir(p)
 # Check ALL collisions before ANY writes.
 for name,data in files.items():
  p=BASE/name
  if p.is_symlink() or (p.exists() and (not p.is_file() or p.read_bytes()!=data)):hold('EXISTING_COLLISION_'+name)
 for name,data in files.items():
  p=BASE/name
  if not p.exists():
   fd=os.open(str(p),os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600)
   with os.fdopen(fd,'wb') as f:f.write(data);f.flush();os.fsync(f.fileno())
def health(token):
 try:
  url='http://127.0.0.1:8765/t/'+token+'/'
  q=urllib.request.Request(url,headers={'Host':'127.0.0.1:8765'})
  with urllib.request.urlopen(q,timeout=0.5) as r:
   return r.status==200 and b'GPOS Grandma Hands' in r.read(5000)
 except Exception:return False
def main():
 preflight();files=unpack();install(files)
 tokenpath=BASE/'.local_session'
 if tokenpath.is_symlink():hold('TOKEN_LINK')
 token=None
 if tokenpath.exists():
  if not tokenpath.is_file() or tokenpath.stat().st_mode&0o077:hold('TOKEN_UNSAFE')
  token=tokenpath.read_text('ascii').strip()
 if token and health(token):
  print('GPOS_HANDS_VOICE_ALREADY_RUNNING',flush=True)
 else:
  log=BASE/'panel.log'
  if log.is_symlink() or (log.exists() and (not log.is_file() or log.stat().st_size>131072)):hold('LOG_REVIEW')
  fd=os.open(log,os.O_WRONLY|os.O_CREAT|os.O_APPEND,0o600)
  with os.fdopen(fd,'ab',buffering=0) as stream:
   process=subprocess.Popen([sys.executable,str(BASE/'hands_panel_v0_3.py'),'serve'],stdin=subprocess.DEVNULL,stdout=stream,stderr=subprocess.STDOUT,close_fds=True,start_new_session=True)
  ok=False
  for _ in range(35):
   if process.poll() is not None:break
   if tokenpath.exists():
    token=tokenpath.read_text('ascii').strip()
    if health(token):ok=True;break
   time.sleep(.1)
  if not ok:hold('LOCAL_SERVER_NOT_READY_OR_PORT_IN_USE')
 url='http://127.0.0.1:8765/t/'+token+'/'
 print('GPOS_HANDS_CHAT_LOCAL_PASS',flush=True)
 print('GPOS_HANDS_VOICE_BROWSER_URL='+url,flush=True)
 launch=[]
 opener=shutil.which('termux-open-url')
 if opener:launch.append([opener,url])
 android=shutil.which('am')
 if android:launch.append([android,'start','-a','android.intent.action.VIEW','-d',url])
 for cmd in launch:
  try:
   rc=subprocess.run(cmd,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,timeout=5)
   if rc.returncode==0:print('GPOS_HANDS_VOICE_OPEN_REQUESTED');break
  except (OSError,subprocess.TimeoutExpired):pass
 print('GPOS_HANDS_NO_ZIP_NO_SUPABASE_NO_GITHUB_NO_POLLING',flush=True)
if __name__=='__main__':main()
'''.replace('__PACKET__',repr(packet))
(base/'install_v0_3_nozip.py').write_text(installer)
raw=installer.encode()
pin=hashlib.sha256(raw).hexdigest()
encoded=base64.b85encode(zlib.compress(raw,9)).decode('ascii')
command="python3 -c 'import base64,zlib,hashlib,sys;d=zlib.decompress(base64.b85decode(\""+encoded+"\"));sys.exit(\"GPOS_HANDS_HOLD=PASTE_OR_HASH\") if hashlib.sha256(d).hexdigest()!=\""+pin+"\" else exec(d)'"
(base/'GPOS_HANDS_CHAT_V03_ONE_PASTE_NOZIP.txt').write_text(command+'\n')
(base/'manifest.txt').write_text('\n'.join(f'{k} {v["sha256"]}' for k,v in packet.items())+'\ninstaller '+pin+'\ncommand_characters '+str(len(command))+'\n')
print('installer source bytes',len(raw),'installer SHA',pin,'one paste command bytes',len(command))
