#!/data/data/com.termux/files/usr/bin/python
"""Hands / Zero Courier: Owner-tapped, local-only LAB06 shortcut.
No cloud, remote ingress, polling, clipboard, arbitrary commands, signing or install APK.
Run with --install once in Termux. Launch the installed foreground Widget shortcut.
"""
import hashlib
import json
import os
from pathlib import Path
import stat
import subprocess
import sys

NAME = 'GPOS Eyes LAB06 - Unsigned build'
PARCEL = 'e2907346-9397-4112-9da5-09ab02920d97--GPOS_Eyes_LAB06_UNSIGNED_FIELD_CANDIDATE_2026-12-07.zip'
SHA = 'dcfbda65d6517558b937011404b5e75a139bb1675ecb9ea8f8a40013416482a3'
SIZE = 8960
APK = 'GPOS_Eyes_LAB06_unsigned.apk'
PASS = 'EYES_LAB06_UNSIGNED_APK_PASS'
class Hold(Exception): pass

def require(ok, reason):
    if not ok: raise Hold(reason)

def digest(p):
    with p.open('rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()

def safe(p, directory=False):
    # Refuse symlinks at each existing component, including final entry.
    for q in (p, *[q for q in p.parents if q == Path.home() or Path.home() in q.parents]):
        require(not q.is_symlink(), 'linked path: '+q.name)
    s=p.lstat()
    require(stat.S_ISDIR(s.st_mode) if directory else stat.S_ISREG(s.st_mode), 'wrong file type: '+p.name)
    require(s.st_uid==os.getuid(), 'wrong owner: '+p.name)
    return s

def device():
    require(os.environ.get('PREFIX') == '/data/data/com.termux/files/usr', 'Termux required')
    get=lambda k:subprocess.check_output(['/system/bin/getprop',k],text=True,timeout=10).strip()
    require(get('ro.product.model')=='SM-G960W' and get('ro.build.version.sdk')=='29','wrong device/API')

def install(home, source):
    safe(home,True)
    d=home/'.shortcuts'
    d.mkdir(mode=0o700,exist_ok=True)
    safe(d,True)
    require(not d.stat().st_mode & 0o022,'unsafe shortcut directory')
    dest=d/NAME
    raw=source.read_bytes()
    if dest.exists() or dest.is_symlink():
        safe(dest)
        require(dest.read_bytes()==raw and stat.S_IMODE(dest.stat().st_mode)==0o700,'existing shortcut differs; preserved')
        return 'ALREADY_INSTALLED'
    fd=os.open(dest,os.O_WRONLY|os.O_CREAT|os.O_EXCL|getattr(os,'O_NOFOLLOW',0),0o700)
    with os.fdopen(fd,'wb') as f:
        f.write(raw); f.flush(); os.fsync(f.fileno())
    require(dest.read_bytes()==raw,'shortcut readback')
    return 'INSTALLED'

def read_existing(base):
    labs=sorted(base.glob('EyesLab06_*'))
    if not labs: return None
    require(len(labs)==1,'multiple earlier LAB06 attempts; preserved')
    d=labs[0]; safe(d,True)
    r=d/'receipt.json'; a=d/APK
    require(r.exists(),'earlier LAB06 attempt has no PASS receipt; preserved')
    safe(r); safe(a)
    require(r.stat().st_size<=4096,'oversized receipt')
    j=json.loads(r.read_text())
    expected={'scope':'UNSIGNED_MANUFACTURING_ONLY','apk':str(a),'size':a.stat().st_size,'sha256':digest(a),'api':29,'package':'com.gpos.eyeslab.localqa','runtime':'NOT_RUN','signing':'HOLD','installation':'HOLD'}
    require(j==expected and a.stat().st_size>0,'existing receipt/APK mismatch; preserved')
    return 'EXISTING_LOCAL_RECEIPT_MATCH; SIGNING INSTALLATION RUNTIME HOLD'

def launch(home, runner=subprocess.run):
    base=home/'GPOS/LilBaker'; safe(base,True)
    status=read_existing(base)
    if status: return status
    cargo=home/'GPOS/Hands/Inbox'/PARCEL
    s=safe(cargo)
    require(s.st_size==SIZE and digest(cargo)==SHA,'LAB06 package missing or changed')
    attempt=base/'Hands_LAB06_local_launch_attempt.json'
    require(not attempt.exists() and not attempt.is_symlink(),'previous local launch attempt; preserved')
    fd=os.open(attempt,os.O_WRONLY|os.O_CREAT|os.O_EXCL|getattr(os,'O_NOFOLLOW',0),0o600)
    with os.fdopen(fd,'w') as f:
        json.dump({'scope':'LOCAL_FOREGROUND_UNSIGNED_ONLY','parcel':PARCEL,'sha256':SHA},f);f.flush();os.fsync(f.fileno())
    require(read_existing(base) is None,'concurrent earlier build; preserved')
    # The only executable action is the previously Owner-approved immutable LAB06 recipe.
    # No shell, remote message, argument interpolation, or new execution privilege.
    log=base/'Hands_LAB06_local_launch.log'
    fd=os.open(log,os.O_WRONLY|os.O_CREAT|os.O_EXCL|getattr(os,'O_NOFOLLOW',0),0o600)
    with os.fdopen(fd,'w') as f:
        rc=runner([sys.executable,str(cargo),'--manufacture-unsigned'],stdout=f,stderr=subprocess.STDOUT,check=False,timeout=1500).returncode
        f.flush();os.fsync(f.fileno())
    require(rc==0,'recipe stopped; diagnostic saved locally')
    require(read_existing(base) is not None,'recipe returned without matching receipt')
    with log.open() as f:
        require(any(line.rstrip('\n')==PASS+'; SIGNING INSTALLATION RUNTIME HOLD' for line in f),'missing exact PASS marker')
    return PASS+'; SIGNING INSTALLATION RUNTIME HOLD'

def main():
    try:
        device();home=Path.home();source=Path(__file__).absolute()
        if sys.argv[1:]==['--install']:
            print('HANDS_LOCAL_SHORTCUT_'+install(home,source))
            return 0
        require(not sys.argv[1:] and source==home/'.shortcuts'/NAME,'use installed local shortcut only')
        print(launch(home))
        return 0
    except (Hold,OSError,ValueError,subprocess.SubprocessError) as e:
        print('HANDS_LOCAL_HOLD:',str(e));return 45
if __name__=='__main__': sys.exit(main())
