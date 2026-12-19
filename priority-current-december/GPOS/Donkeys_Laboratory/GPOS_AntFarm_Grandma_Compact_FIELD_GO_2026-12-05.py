import hashlib, os, stat, subprocess, sys, tempfile, zipfile
from pathlib import Path
name='GPOS_AntFarm_Grandma_Compact_Qualification_FIX02_2026-12-05.zip'
pin='0231b61cb6f079628ccdff22a74f0389cf6c0e259fea945e9cb633ab4a0f9a99'
def prepare(tmp):
    matches=[p for p in tmp.glob('gpos-inbox20-recovered-*/'+name)
             if p.is_file() and not p.is_symlink() and p.stat().st_size==1166155
             and hashlib.sha256(p.read_bytes()).hexdigest()==pin]
    if len(matches)!=1: raise SystemExit('HOLD: exact recovered archive not unique')
    work=Path(tempfile.mkdtemp(prefix='gpos-antfarm-field-',dir=tmp))
    with zipfile.ZipFile(matches[0]) as z:
        members=z.infolist()
        if (len(members)!=92 or len({i.filename for i in members})!=92
            or sum(i.file_size for i in members)!=1873422 or z.testzip() is not None
            or any(not stat.S_ISREG(i.external_attr>>16) or not (work/i.filename).resolve().is_relative_to(work.resolve()) for i in members)):
            raise SystemExit('HOLD: archive structure')
        z.extractall(work)
    return work
if __name__=='__main__':
    work=prepare(Path(tempfile.gettempdir()))
    print('EXACT SOURCE VERIFIED; FIELD SCRATCH:',work,flush=True)
    env=dict(os.environ,GOTELEMETRY='off')
    rc=subprocess.run([sys.executable,'-B',str(work/'qualify.py')],cwd=work,env=env).returncode
    receipt=work/'FIELD_RETURN.zip'
    if receipt.is_file():
        print('FIELD_RETURN SHA256:',hashlib.sha256(receipt.read_bytes()).hexdigest(),flush=True)
    if rc:
        logs=sorted((work/'logs').glob('*.log'))
        if logs:
            print('LAST STAGE LOG:',logs[-1].name)
            print('\n'.join(logs[-1].read_text(errors='replace').splitlines()[-18:]))
        print('HOLD; PRESERVE SCRATCH; DO NOT RETRY')
    else: print('FIELD RUN EXIT 0; RELEASE HOLD')
    sys.exit(rc)
