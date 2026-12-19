#!/usr/bin/env python3
"""Sign only the accepted Pocket Abomination P4A specimen, using a fresh test identity."""
import hashlib, json, os, re, secrets, shutil, subprocess, tempfile, zipfile
from pathlib import Path
PKG='com.gpos.pocketabomination.lab04'
PIN='06f898b3b8806557116e49b44f01fe28c25c506a28cbb84ff62c9072bb24bea0'
def need(ok,msg):
    if not ok: raise RuntimeError('HOLD: '+msg)
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def cert_ok(s,pin):
    rows=re.findall(r'^\s*(?:Signer #\d+|V(?:2|3)(?:\.\d+)? Signer:?) certificate SHA-256 digest:[ \t]*([0-9a-fA-F:]+)[ \t]*$',s,re.M)
    count=re.findall(r'^Number of signers:\s*(\d+)\s*$',s,re.M)
    return count==['1'] and len(rows)==1 and rows[0].replace(':','').lower()==pin and bool(re.search(r'^Verifies\s*$',s,re.M)) and bool(re.search(r'^Verified using v[23] scheme .*: true\s*$',s,re.M))
REL='build/outputs/apk/release/PocketAbomination04A-release-unsigned.apk'
def select(root):
    candidates=[]
    for d in root.glob('PocketAbomination04A_*'):
        a=d/REL; receipt=d/'receipt.json'
        if not a.is_file() or not receipt.is_file(): continue
        try: r=json.loads(receipt.read_text())
        except (OSError,ValueError): continue
        if all(r.get(k)==v for k,v in {'status':'P4A_UNSIGNED_PASS','sha256':PIN,'jvm_checks':148,'model_calls':0,'android_runtime':'NOT_RUN','signing':'NOT_RUN','network_permission':'ABSENT'}.items()) and sha(a)==PIN:
            candidates.append((d,a,receipt))
    need(len(candidates)==1,'unique exact P4A APK and receipt required')
    return candidates[0]
def main():
    os.umask(0o077)
    d,a,receipt=select(Path.home()/'GPOS/LilBaker')
    receipt_pin=sha(receipt)
    for tool in ('keytool','apksigner','zipalign','aapt2'): need(shutil.which(tool),tool+' missing')
    # No silent creation of another identity after an uncertain previous attempt.
    need(not list(d.glob('TESTSign_*')),'prior TEST signing lab exists; inspect it first')
    out=Path(tempfile.mkdtemp(prefix='TESTSign_',dir=d)); print('LAB='+str(out),flush=True)
    rec={'result':'HOLD','package':PKG,'unsigned_sha256':PIN,'scope':'disposable TEST only','install':'NOT_RUN','runtime':'NOT_RUN'}
    def save(): (out/'receipt.json').write_text(json.dumps(rec,indent=2)+'\n')
    def run(label,args):
        p=subprocess.run([str(x) for x in args],stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,timeout=180)
        (out/(label+'.log')).write_text(p.stdout)
        need(p.returncode==0,label+' failed; preserve log'); return p.stdout
    save()
    try:
        aligned=out/'aligned.apk'; signed=out/'PocketAbomination04A-TEST-signed.apk'
        run('align',['zipalign','-f','-p','4',a,aligned]);run('align-check',['zipalign','-c','4',aligned])
        pw=out/'test.pass'; pw.write_text(secrets.token_hex(24)+'\n');ks=out/'test-only.p12'; der=out/'test-cert.der'
        run('keygen',['keytool','-genkeypair','-alias','lab','-keyalg','RSA','-keysize','3072','-validity','365','-dname','CN=GPOS POCKET ABOMINATION P4A DISPOSABLE TEST ONLY','-storetype','PKCS12','-keystore',ks,'-storepass:file',pw,'-noprompt'])
        run('cert',['keytool','-exportcert','-alias','lab','-keystore',ks,'-storetype','PKCS12','-storepass:file',pw,'-file',der]);fp=sha(der);rec['cert_sha256']=fp;save()
        need(all(p.stat().st_mode&0o077==0 for p in (pw,ks)),'private test key modes')
        run('sign',['apksigner','sign','--ks',ks,'--ks-type','PKCS12','--ks-key-alias','lab','--ks-pass','file:'+str(pw),'--v1-signing-enabled','true','--v2-signing-enabled','true','--in',aligned,'--out',signed])
        report=run('verify-api29',['apksigner','verify','--min-sdk-version','29','--max-sdk-version','29','--verbose','--print-certs',signed]);need(cert_ok(report,fp),'signer report; inspect retained verify-api29.log')
        run('signed-align',['zipalign','-c','4',signed]);bad=run('badging',['aapt2','dump','badging',signed]);need(re.findall(r"^package: name='([^']+)'",bad,re.M)==[PKG] and set(re.findall(r"^(?:minSdkVersion|sdkVersion):'([^']+)'",bad,re.M))=={'29'},'signed package/API')
        with zipfile.ZipFile(a) as z, zipfile.ZipFile(signed) as q:
            need(q.testzip() is None and len(q.namelist())==len(set(q.namelist())),'signed ZIP')
            need(all(n in q.namelist() and z.read(n)==q.read(n) for n in z.namelist()),'original APK entries changed')
        tree=run('manifest',['aapt2','dump','xmltree','--file','AndroidManifest.xml',signed])
        need('E: instrumentation' in tree and 'com.gpos.pocketabomination.P4Probe' in tree and PKG in tree and 'android.permission.INTERNET' not in tree,'instrumentation or offline permission witness')
        need(sha(a)==PIN and sha(receipt)==receipt_pin,'unsigned original or receipt changed')
        rec.update(result='SIGNED_PASS',signed_apk=str(signed),signed_sha256=sha(signed),unsigned_receipt_sha256=receipt_pin);save()
        # Exclusive staging of the public APK only; never copy credentials.
        public=Path('/sdcard/Download')/('GPOS_P4A_TEST_'+rec['signed_sha256'][:16]+'.apk')
        with public.open('xb') as dest, signed.open('rb') as src: shutil.copyfileobj(src,dest)
        need(sha(public)==rec['signed_sha256'],'staged copy hash mismatch')
        need(sha(a)==PIN and sha(receipt)==receipt_pin,'original changed after staging')
        rec.update(result='PASS',staged_apk=str(public));save()
        print('CERT_SHA256='+fp);print('SIGNED_SHA256='+rec['signed_sha256']);print('STAGED='+str(public));print('RECEIPT='+str(out/'receipt.json'));print('P4B_TEST_SIGN_STAGE_PASS')
    except BaseException as e:
        rec['error_class']=type(e).__name__;rec['error']=str(e);save();raise
if __name__=='__main__':main()
