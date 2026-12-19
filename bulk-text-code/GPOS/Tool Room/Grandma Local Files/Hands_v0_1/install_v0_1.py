"""GPOS Grandma Hands v0.1 offline installer.

Entry via verified ZIP loader that defines ARCHIVE_PATH; no remote downloads.
"""
import hashlib, http.client, os, pathlib, subprocess, sys, time, zipfile, shutil, stat

SHA = {
 'hands_panel_v0_1.py': 'd57708046adb75a74fb4fd806a9ac2b602960553c50902d2384ca7759f394116',
 'gpos_files_v1_1.py': 'f3f961ca253c65f66c10bf0a30297397ec1abb940aecf371447247e83172e57e',
}
BASE = pathlib.Path.home()/'GPOS'/'LocalTools'/'Hands_v0_1'

def fail(reason):
 print('GPOS_HANDS_SETUP_HOLD='+reason,flush=True)
 raise SystemExit(40)

def own_dir(p):
 if p.is_symlink(): fail('UNSAFE_DIR_LINK')
 if p.exists() and not p.is_dir():fail('DIR_COLLISION')
 if not p.exists():p.mkdir(mode=0o700)

def own_file(path, data):
 if path.is_symlink():fail('UNSAFE_FILE_LINK')
 if path.exists():
  if not path.is_file() or path.read_bytes()!=data:
   fail('EXISTING_FILE_COLLISION_'+path.name)
  return
 fd=os.open(path,os.O_CREAT|os.O_EXCL|os.O_WRONLY,0o600)
 with os.fdopen(fd,'wb') as out:
  out.write(data);out.flush();os.fsync(out.fileno())

def probe_server(token):
 try:
  c=http.client.HTTPConnection('127.0.0.1',8765,timeout=0.35)
  c.request('GET','/t/'+token+'/',headers={'Host':'127.0.0.1:8765'})
  r=c.getresponse();d=r.read(4096);status=r.status;c.close()
  return status==200 and b'GPOS Grandma Hands' in d
 except (OSError,TimeoutError,ConnectionError): return False

def main():
 if 'ARCHIVE_PATH' not in globals():fail('USE_PINNED_ARCHIVE_LOADER')
 archive=pathlib.Path(ARCHIVE_PATH)
 if not archive.is_file() or archive.is_symlink():fail('MISSING_ARCHIVE')
 with zipfile.ZipFile(archive) as z:
  if set(z.namelist())!=set(SHA)|{'install_v0_1.py'}:fail('UNEXPECTED_ARCHIVE_CONTENTS')
  if any(z.getinfo(name).file_size > 40000 for name in SHA):fail('FILE_TOO_LARGE')
  staged={n:z.read(n) for n in SHA}
 for n,expect in SHA.items():
  if hashlib.sha256(staged[n]).hexdigest()!=expect:fail('PIN_MISMATCH_'+n)
 root=pathlib.Path.home()/'storage'/'shared'/'GPOS'
 if root.is_symlink() or not root.is_dir():fail('GPOS_VISIBLE_ROOT_UNAVAILABLE')
 tools=pathlib.Path.home()/'GPOS'
 own_dir(tools)
 own_dir(tools/'LocalTools')
 own_dir(BASE)
 for n in SHA:own_file(BASE/n,staged[n])
 tokenfile=BASE/'.local_session'
 if tokenfile.is_symlink():fail('UNSAFE_SESSION_LINK')
 token=None
 if tokenfile.exists():
  if tokenfile.stat().st_mode&0o077:fail('SESSION_PERMISSIONS_UNSAFE')
  token=tokenfile.read_text().strip()
 if token and probe_server(token):
  print('GPOS_HANDS_ALREADY_RUNNING')
 else:
  logfile=BASE/'panel.log'
  if logfile.is_symlink():fail('UNSAFE_LOG_LINK')
  if logfile.exists() and (not logfile.is_file() or logfile.stat().st_size>131072):
   fail('LOG_REVIEW_REQUIRED')
  fd=os.open(logfile,os.O_WRONLY|os.O_CREAT|os.O_APPEND,0o600)
  with os.fdopen(fd,'ab',buffering=0) as log:
   proc=subprocess.Popen([sys.executable,str(BASE/'hands_panel_v0_1.py'),'serve'],
                        stdin=subprocess.DEVNULL,stdout=log,stderr=subprocess.STDOUT,
                        close_fds=True,start_new_session=True)
  ok=False
  for _ in range(40):
   if proc.poll() is not None:break
   if tokenfile.exists():
    token=tokenfile.read_text().strip()
    if probe_server(token):ok=True;break
   time.sleep(0.1)
  if not ok:
   fail('SERVER_NOT_READY_PORT_OR_ENVIRONMENT')
 print('GPOS_HANDS_LOCAL_SETUP_PASS')
 url=f'http://127.0.0.1:8765/t/{token}/'
 launchers=[]
 if shutil.which('termux-open-url'):
  launchers.append([shutil.which('termux-open-url'),url])
 if shutil.which('am'):
  launchers.append([shutil.which('am'),'start','-a','android.intent.action.VIEW','-d',url])
 for cmd in launchers:
  try:
   run=subprocess.run(cmd,timeout=8,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
   if run.returncode==0:
    print('GPOS_HANDS_BROWSER_OPEN_REQUESTED')
    break
  except (OSError,subprocess.TimeoutExpired):
   pass
 else:
  print('GPOS_HANDS_BROWSER_OPEN_MANUALLY='+url)
 print('GPOS_HANDS_NO_CLOUD_NO_GRANDPA_NO_POLLING')

if __name__=='__main__':main()
