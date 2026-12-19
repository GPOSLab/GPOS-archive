import hashlib, io, os, stat, subprocess, sys, tempfile, zipfile
from pathlib import Path
NAME='GPOS_AntFarm_Grandma_Compact_Qualification_FIX02_2026-12-05.zip'
PIN='0231b61cb6f079628ccdff22a74f0389cf6c0e259fea945e9cb633ab4a0f9a99'
IDS=['f0f20454-6eea-4985-b266-11cc57809787','df883dcf-91ed-4b83-a8d6-37329a022d56','f86750bc-7fd6-48e6-8483-304e3475ea2a','551a511d-c7e0-4348-81a2-3fdc43ca6cc8','80013071-0c45-407b-8874-8bcf6fa75745']
def exact(b):
    return len(b)==1166155 and hashlib.sha256(b).hexdigest()==PIN
def read(p,n):
    with os.fdopen(os.open(p,os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK),'rb') as f:
        s=os.fstat(f.fileno())
        if not stat.S_ISREG(s.st_mode) or s.st_size!=n: raise ValueError('FILE TYPE/SIZE '+p.name)
        b=f.read(n+1)
    if len(b)!=n: raise ValueError('FILE LENGTH '+p.name)
    return b
def recover(tmp,inbox):
    for p in sorted(tmp.glob('gpos-inbox20-recovered-*/'+NAME)):
        try: b=read(p,1166155)
        except (OSError,ValueError): continue
        if exact(b):
            print('SOURCE: verified recovered archive',p,flush=True)
            return b
    print('SOURCE: existing five received parcels',flush=True)
    b=b''.join(read(inbox/(u+'--GPOS_Part_%03d.txt'%i),262144 if i<4 else 117579) for i,u in enumerate(IDS))
    if not exact(b): raise ValueError('WHOLE SOURCE PIN HOLD')
    return b
def prepare(tmp,inbox):
    b=recover(tmp,inbox)
    work=Path(tempfile.mkdtemp(prefix='gpos-antfarm-field-',dir=tmp))
    with zipfile.ZipFile(io.BytesIO(b)) as z:
        m=z.infolist()
        if (len(m)!=92 or len({i.filename for i in m})!=92 or sum(i.file_size for i in m)!=1873422 or z.testzip() is not None or any(not stat.S_ISREG(i.external_attr>>16) or not (work/i.filename).resolve().is_relative_to(work.resolve()) for i in m)):
            raise ValueError('ARCHIVE STRUCTURE HOLD')
        z.extractall(work)
    return work
def main():
    home=Path.home();tmp=home.parent/'usr/tmp'
    work=prepare(tmp,home/'GPOS/Hands/Inbox')
    print('EXACT SOURCE VERIFIED; FIELD SCRATCH:',work,flush=True)
    env=dict(os.environ,GOTELEMETRY='off',GOTOOLCHAIN='local',GOPROXY='off',GOSUMDB='off',GOWORK='off')
    rc=subprocess.run([sys.executable,'-B',str(work/'qualify.py')],cwd=work,env=env).returncode
    receipt=work/'FIELD_RETURN.zip'
    if receipt.is_file():print('FIELD_RETURN SHA256:',hashlib.sha256(receipt.read_bytes()).hexdigest(),flush=True)
    if rc:
        logs=sorted((work/'logs').glob('*.log'))
        if logs:print('LAST STAGE:',logs[-1].name,'\n'+'\n'.join(logs[-1].read_text(errors='replace').splitlines()[-18:]))
        print('HOLD; PRESERVE SCRATCH; DO NOT RETRY')
    else:print('FIELD RUN EXIT 0; RELEASE HOLD')
    return rc
if __name__=='__main__':sys.exit(main())
