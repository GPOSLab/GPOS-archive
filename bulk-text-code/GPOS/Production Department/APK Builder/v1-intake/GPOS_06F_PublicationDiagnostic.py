from pathlib import Path
import hashlib,json,os,tempfile,traceback
H=Path.home().resolve()/'GPOS/LilBaker'
A='eb7ce3dbd535c194f9ad70b4a94929bc03cab0dd65ec6a42744351938e7c9c47'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def need(ok,msg):
    if not ok:raise SystemExit('HOLD '+msg)
rows=[]
for p in H.glob('KeyGen06FStock_*/Native06F_*/receipt.json'):
    r=json.loads(p.read_text())
    if r.get('failed_stage')=='atomic publication' and r.get('adapter_sha256')==A and r.get('result')=='HOLD':rows.append((p,r))
need(len(rows)==1,'unique prior receipt');p,r=rows[0];d=p.parent;s=d.parent
need('VALID ZIP TAMPER REJECTED API28/29' in r['checks'],'prior signature evidence')
a=s/'gpos_keydrainer_FIX04_SOURCE_ONLY.py'
need(sha(a)==A,'adapter pin')
protected={p:sha(p),a:A}
print('PRIOR CLEANUP:',r.get('synthetic_workspace_removed'))
print('TEMP WORKSPACES LEFT:',len(list(d.glob('.synthetic-*'))))
for n in ('link','O_DIRECTORY','O_NOFOLLOW','fsync'):
    print('OS',n,hasattr(os,n))
m={'__name__':'publication_diagnostic','__file__':str(a)}
exec(compile(a.read_bytes(),str(a),'exec'),m)
os.umask(0o077)
with tempfile.TemporaryDirectory(prefix='PublishDiag_',dir=d) as tmp:
    src=Path(tmp)/'fixture.bin';dst=Path(tmp)/'published.bin'
    src.write_bytes(b'GPOS PUBLIC NONSECRET FIXTURE\n');pin=sha(src)
    try:
        m['_f04_publish'](src,dst,pin)
        need(sha(dst)==pin,'published pin')
        try:m['_f04_publish'](src,dst,pin)
        except m['Hold']:print('COLLISION REFUSED')
        else:raise RuntimeError('collision accepted')
        need(sha(dst)==pin and sha(src)==pin,'fixture changed')
        print('PUBLICATION FIXTURE PASS')
    except Exception as e:
        print('PUBLICATION ERROR:',type(e).__name__,str(e)[:180])
        for f in traceback.extract_tb(e.__traceback__)[-3:]:
            print('FRAME:',f.name,f.lineno,f.line or '')
need(all(sha(f)==v for f,v in protected.items()),'prior evidence changed')
print('GPOS_06F_PUBLICATION_DIAGNOSTIC_DONE')
