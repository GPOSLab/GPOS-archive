from pathlib import Path
import hashlib
H='4753053512d2268c9ffc98626b4adf513f42a1ae654c693dfcd4305d4a4fd845'
FP='f01dc98593c40f5c153476f4ea2e29ca80bf5f5f426b65360c825d5202561e60'
def patch(data):
    if len(data)!=8784 or hashlib.sha256(data).hexdigest()!=H: raise SystemExit('HOLD recipe pin')
    s=data.decode()
    def rep(a,b):
        nonlocal s
        if s.count(a)!=1: raise SystemExit('HOLD patch anchor')
        s=s.replace(a,b,1)
    start=s.index('def cert_from_report('); end=s.index('def offset(',start)
    s=s[:start]+'''def cert_from_report(s):
    rows=[x.strip() for x in s.splitlines()]
    hits=[x for x in rows if 'certificate SHA-256 digest:' in x]
    need(len(hits)==1,'certificate digest count')
    m=re.fullmatch(r'(Signer #1|V[23](?:\\.\\d+)? Signer):? certificate SHA-256 digest: ([0-9a-fA-F]{64})',hits[0])
    need(m is not None,'certificate format')
    need([x for x in rows if x.startswith('Number of signers:')]==['Number of signers: 1'],'signer count')
    need(rows.count('Verifies')==1 and not any(x.startswith(('DOES NOT VERIFY','ERROR:')) for x in rows),'verification status')
    scheme=m.group(1)[1] if m.group(1).startswith('V') else '[23]'
    need(any(re.fullmatch(r'Verified using v'+scheme+r'(?:\\.\\d+)? scheme[^:]*: true',x) for x in rows),'no matching scheme proof')
    return m.group(2).lower()
'''+s[end:]
    rep("need(not list(L.glob('Packaging06ESigned_*')),'prior signing lab exists; recover before retry')",'''old=L/'Packaging06ESigned_k5ezb3o2'
    m=[]
    for f in old.glob('AAPT2_FIX01_*/receipt.json'):
        x=json.loads(f.read_text())
        if x.get('result')=='HOLD' and x.get('reason')=='certificate report ambiguous': m.append((f.parent,x))
    need(len(m)==1,'unique inspection parent'); parent,prior=m[0]
    fp='''+repr(FP)+'''
    need(prior['test_cert_sha256']==fp and sha(parent/'lab-cert.der')==fp and sha(old/'lab-cert.der')==fp,'public cert pin')
    need(prior['aab_sha256']==PIN and sha(parent/'specimen.apks')==prior['apk_set_sha256'],'APK set pin')
    need(not list(parent.glob('CERT_FIX01_*')),'inspection retry exists; STOP and diagnose')
    protected={f:sha(f) for folder in (old,parent) for f in folder.iterdir() if f.is_file() and f.suffix in ('.json','.der','.log','.apk','.apks')}
    need(cert_from_report((parent/'apk0-verify.log').read_text())==fp,'saved certificate report')
    print('SAVED CERT REPORT MATCH',flush=True)''')
    rep("tempfile.mkdtemp(prefix='Packaging06ESigned_',dir=L)","tempfile.mkdtemp(prefix='CERT_FIX01_',dir=parent)")
    i=s.index('        # Private lab only;'); j=s.index('        seen={}',i)
    s=s[:i]+'''        apks=parent/'specimen.apks'; rec['test_cert_sha256']=fp; rec['apk_set_sha256']=sha(apks); rec['parent']=str(parent); save()
        print('EXISTING APK SET REUSED',flush=True)
'''+s[j:]
    rep("item={'member':n,'sha256':sha(f),'native':{}}; rec['apks'][tag]=item; save()","item={'member':n,'sha256':sha(f),'native':{}}; need(tag not in prior['apks'] or (prior['apks'][tag]['member']==n and prior['apks'][tag]['sha256']==item['sha256']),tag+' prior pin'); rec['apks'][tag]=item; save()")
    rep("rec['result']='PASS' if all(modes)","need(all(sha(f)==h for f,h in protected.items()),'protected evidence changed')\n        rec['result']='PASS' if all(modes)")
    rep("'java','keytool','apksigner','aapt2','zipalign'","'apksigner','aapt2','zipalign'")
    return compile(s,'MayyaPackaging06E_Cert_FIX01.py','exec')
def main():
    for p in sorted((Path.home()/'storage/downloads').iterdir()):
        if p.is_file() and p.stat().st_size==8784:
            data=p.read_bytes()
            if hashlib.sha256(data).hexdigest()==H:
                exec(patch(data),{'__name__':'__main__'}); return
    raise SystemExit('HOLD exact original recipe missing')
if __name__=='__main__': main()
