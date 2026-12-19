from pathlib import Path
import hashlib
H='4753053512d2268c9ffc98626b4adf513f42a1ae654c693dfcd4305d4a4fd845'
def patch(data):
    if len(data)!=8784 or hashlib.sha256(data).hexdigest()!=H:
        raise SystemExit('HOLD original recipe pin')
    s=data.decode()
    def replace(a,b):
        nonlocal s
        if s.count(a)!=1: raise SystemExit('HOLD patch anchor')
        s=s.replace(a,b,1)
    replace("need(not list(L.glob('Packaging06ESigned_*')),'prior signing lab exists; recover before retry')",'''old=L/'Packaging06ESigned_k5ezb3o2'
    prior=json.loads((old/'receipt.json').read_text())
    need(prior.get('result')=='HOLD' and prior.get('reason')=='build-apks exit 1' and prior.get('aab_sha256')==PIN,'prior receipt')
    need('Could not extract aapt2' in (old/'build-apks.log').read_text(),'root cause not confirmed')
    need(not list(old.glob('AAPT2_FIX01_*')),'retry exists; STOP and diagnose')
    aapt=Path('/data/data/com.termux/files/usr/bin/aapt2')
    need(Path(shutil.which('aapt2') or '/missing')==aapt and aapt.is_file(),'native AAPT2 path')
    protected={n:sha(old/n) for n in ('lab-only.p12','test.pass','lab-cert.der','receipt.json','build-apks.log','device.json')}
    need(protected['lab-cert.der']==prior.get('test_cert_sha256'),'retained certificate pin')''')
    replace("tempfile.mkdtemp(prefix='Packaging06ESigned_',dir=L)","tempfile.mkdtemp(prefix='AAPT2_FIX01_',dir=old)")
    i=s.index('        # Private lab only;'); j=s.index("        apks=d/'specimen.apks'",i)
    s=s[:i]+'''        pw=old/'test.pass'; ks=old/'lab-only.p12'; der=d/'lab-cert.der'
        run('cert',['keytool','-exportcert','-alias','lab','-keystore',str(ks),'-storetype','PKCS12','-storepass:file',str(pw),'-file',str(der)])
        fp=sha(der); need(fp==prior['test_cert_sha256'],'existing key certificate mismatch')
        rec['test_cert_sha256']=fp; rec['parent']=str(old); rec['aapt2_sha256']=sha(aapt); save()
        print('TEST CERT REUSED',flush=True)
        spec=old/'device.json'
'''+s[j:]
    replace("'--key-pass=file:'+str(pw)],timeout=300)","'--key-pass=file:'+str(pw),'--aapt2='+str(aapt)],timeout=300)")
    replace("rec['result']='PASS' if all(modes)","need(all(sha(old/n)==h for n,h in protected.items()) and sha(aapt)==rec['aapt2_sha256'],'protected files changed')\n        rec['result']='PASS' if all(modes)")
    replace("save(); print('HOLD:',rec['reason']); print('LAB='+str(d)); raise SystemExit(1)","""save(); print('HOLD:',rec['reason']); print('LAB='+str(d))
        if rec['reason']=='build-apks exit 1':
            for line in (d/'build-apks.log').read_text().splitlines():
                if re.search(r'exception|error|could not',line,re.I) and not line.lstrip().startswith('at '):
                    print('DIAGNOSTIC:',line[:240] if not re.search(r'pass(word)?[=:]|--ks-pass|--key-pass',line,re.I) else '[withheld]'); break
        raise SystemExit(1)""")
    return compile(s,'MayyaPackaging06E_AAPT2_FIX01.py','exec')
def main():
    for p in sorted((Path.home()/'storage/downloads').iterdir()):
        if p.is_file() and p.stat().st_size==8784:
            data=p.read_bytes()
            if hashlib.sha256(data).hexdigest()==H:
                print('ORIGINAL RECIPE VERIFIED',flush=True)
                exec(patch(data),{'__name__':'__main__'}); return
    raise SystemExit('HOLD exact original recipe not found')
if __name__=='__main__': main()
