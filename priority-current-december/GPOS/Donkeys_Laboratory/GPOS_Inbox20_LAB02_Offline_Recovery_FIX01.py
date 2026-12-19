import hashlib, os, stat, tempfile, zipfile
from pathlib import Path
base=Path.home()/'GPOS/Hands'
bundle=base/'Inbox/d269e78c-325d-4530-a98c-2accad42ff9c--GPOS_Inbox20_AntFarm_Receive_LAB02.zip'
pin='0f3ca93a7262016486cca548ff5c49ff71acadf437c08dcc80e0277bfb19bc6b'
def need(ok,msg):
    if not ok: raise ValueError(msg)
def sha(b): return hashlib.sha256(b).hexdigest()
raw=bundle.read_bytes()
need(len(raw)==5940 and sha(raw)==pin,'bootstrap pin')
import io
with zipfile.ZipFile(io.BytesIO(raw)) as z:
    need(z.testzip() is None,'archive CRC')
    source=z.read('assemble.py'); manifest=z.read('manifest.json')
need(sha(source)=='18fae4a661883e5f5bd14025ee005388392226ed8cd93f40c4427eb5bd15e652','source pin')
ns={'__name__':'offline_recovery'}
exec(compile(source,'pinned assemble.py','exec'),ns)
inbox=base/'Inbox'; reports=base/'Reports'
for d in (inbox,reports):ns['private_dir'](d)
work=Path(tempfile.mkdtemp(prefix='gpos-inbox20-recovered-'))
mp=work/'manifest.json'; mp.write_bytes(manifest);mp.chmod(0o600)
m=ns['load_manifest'](mp,'b1699270359f9837c98d4b0a8f36eabb63971b127f67f1f38c25f33d6cfb7779')
need(m['size']==1166155 and m['sha256']=='0231b61cb6f079628ccdff22a74f0389cf6c0e259fea945e9cb633ab4a0f9a99','whole pin')
parts=[]
for p in m['parts']:
    need(ns['read_private'](reports/(p['id']+'.json'),1024)==ns['report'](p),'report mismatch')
    b=ns['read_private'](inbox/(p['id']+'--'+p['name']),262144)
    need(len(b)==p['size'] and sha(b)==p['sha256'],'part mismatch')
    parts.append(b)
data=b''.join(parts)
need(len(data)==m['size'] and sha(data)==m['sha256'],'whole integrity')
# Private new scratch only. Exclusive create; no existing file replacement.
final=work/m['name']
with os.fdopen(os.open(final,os.O_WRONLY|os.O_CREAT|os.O_EXCL|os.O_NOFOLLOW,0o600),'wb') as f:
    f.write(data);f.flush();os.fsync(f.fileno())
fd=os.open(work,os.O_DIRECTORY|os.O_NOFOLLOW)
try:os.fsync(fd)
finally:os.close(fd)
need(ns['read_private'](final,1166155)==data,'readback')
print('INBOX20_RECOVERY_PASS',len(data),sha(data))
print('ARTIFACT:',final)
print('ANT FARM EXECUTION HOLD')
