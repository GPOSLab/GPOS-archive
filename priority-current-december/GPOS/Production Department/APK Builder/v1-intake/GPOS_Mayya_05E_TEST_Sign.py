#!/usr/bin/env python3
"""Sign only the accepted Mayya 05E specimen, using a fresh test identity."""
import hashlib, json, os, re, secrets, shutil, subprocess, tempfile, zipfile
from pathlib import Path
PKG='com.gpos.mayya.instrument05e.lab01'
PIN='decaec3fca4ac17962f48316c384bcb72b16f312876294a90682ee254ff19e7e'
def need(ok,msg):
    if not ok: raise RuntimeError('HOLD: '+msg)
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def cert_ok(s,pin):
    rows=re.findall(r'^\s*(?:Signer #\d+|V(?:2|3)(?:\.\d+)? Signer:?) certificate SHA-256 digest:[ \t]*([0-9a-fA-F:]+)[ \t]*$',s,re.M)
    count=re.findall(r'^Number of signers:\s*(\d+)\s*$',s,re.M)
    return count==['1'] and len(rows)==1 and rows[0].replace(':','').lower()==pin and bool(re.search(r'^Verifies\s*$',s,re.M)) and bool(re.search(r'^Verified using v[23] scheme .*: true\s*$',s,re.M))
def main():
    os.umask(0o077)
    d=Path.home()/'GPOS/LilBaker/MayyaInstrument05E_2r858kaz'
    a=d/'build/outputs/apk/release/GPOSMayyaInstrument05E-release-unsigned.apk'
    r=json.loads((d/'receipt_FIX01.json').read_text())
    need(r['result']=='UNSIGNED_ACCEPT_FIX01_PASS' and r['package']==PKG and r['apk_sha256']==PIN and sha(a)==PIN,'accepted APK pin')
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
        aligned=out/'aligned.apk'; signed=out/'Mayya05E-TEST-signed.apk'
        run('align',['zipalign','-f','-p','4',a,aligned]);run('align-check',['zipalign','-c','4',aligned])
        pw=out/'test.pass'; pw.write_text(secrets.token_hex(24)+'\n');ks=out/'test-only.p12'; der=out/'test-cert.der'
        run('keygen',['keytool','-genkeypair','-alias','lab','-keyalg','RSA','-keysize','3072','-validity','365','-dname','CN=GPOS MAYYA 05E DISPOSABLE TEST ONLY','-storetype','PKCS12','-keystore',ks,'-storepass:file',pw,'-noprompt'])
        run('cert',['keytool','-exportcert','-alias','lab','-keystore',ks,'-storetype','PKCS12','-storepass:file',pw,'-file',der]);fp=sha(der);rec['cert_sha256']=fp;save()
        need(all(p.stat().st_mode&0o077==0 for p in (pw,ks)),'private test key modes')
        run('sign',['apksigner','sign','--ks',ks,'--ks-type','PKCS12','--ks-key-alias','lab','--ks-pass','file:'+str(pw),'--v1-signing-enabled','true','--v2-signing-enabled','true','--in',aligned,'--out',signed])
        report=run('verify-api29',['apksigner','verify','--min-sdk-version','29','--max-sdk-version','29','--verbose','--print-certs',signed]);need(cert_ok(report,fp),'signer report; inspect retained verify-api29.log')
        run('signed-align',['zipalign','-c','4',signed]);bad=run('badging',['aapt2','dump','badging',signed]);need(re.findall(r"^package: name='([^']+)'",bad,re.M)==[PKG] and set(re.findall(r"^(?:minSdkVersion|sdkVersion):'([^']+)'",bad,re.M))=={'29'},'signed package/API')
        with zipfile.ZipFile(a) as z, zipfile.ZipFile(signed) as q:
            need(q.testzip() is None and len(q.namelist())==len(set(q.namelist())),'signed ZIP')
            need(all(n in q.namelist() and z.read(n)==q.read(n) for n in z.namelist()),'original APK entries changed')
        need(sha(a)==PIN,'unsigned original changed')
        rec.update(result='PASS',signed_apk=str(signed),signed_sha256=sha(signed));save()
        print('CERT_SHA256='+fp);print('SIGNED_SHA256='+rec['signed_sha256']);print('GPOS_MAYYA_05E_TEST_SIGN_PASS')
    except BaseException as e:
        rec['error_class']=type(e).__name__;save();raise
if __name__=='__main__':main()
