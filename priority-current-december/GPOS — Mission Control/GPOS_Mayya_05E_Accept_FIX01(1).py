from pathlib import Path
import hashlib, json, re, subprocess, zipfile, runpy

def need(ok, name):
    if not ok: raise RuntimeError('HOLD: '+name)
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def badging_ok(b,p):
    names=re.findall(r"^package: name='([^']+)'",b,re.M)
    mins=re.findall(r"^(?:minSdkVersion|sdkVersion):'([^']+)'\s*$",b,re.M)
    targets=re.findall(r"^targetSdkVersion:'([^']+)'\s*$",b,re.M)
    return names==[p] and bool(mins) and set(mins)=={'29'} and targets==['35']
def main():
    d=Path.home()/'GPOS/LilBaker/MayyaInstrument05E_2r858kaz'
    a=d/'build/outputs/apk/release/GPOSMayyaInstrument05E-release-unsigned.apk'
    p=Path('/sdcard/Download/GPOS_Mayya_05E_Instrument_Bake(1).py')
    h='decaec3fca4ac17962f48316c384bcb72b16f312876294a90682ee254ff19e7e'
    need(sha(p)=='04593ff30811121d96e1831d8c413ca87e06d3356092a6ac1801df5dfafb00a1','recipe pin')
    r=runpy.run_path(str(p)); pkg=r['PACKAGE']
    need(sha(a)==h,'APK pin')
    need('BUILD SUCCESSFUL' in (d/'bake.log').read_text(),'build log')
    need((d/'src/main/AndroidManifest.xml').read_text()==r['MANIFEST'],'source manifest')
    need((d/'src/main/java'/Path(*pkg.split('.'))/'MayyaProbe.java').read_text()==r['JAVA'],'source Java')
    q=d.parent/'ComposeAndroidStock03_yKnFHA'
    subprocess.run(['sha256sum','-c','admitted.sha256'],cwd=q,check=True,stdout=subprocess.DEVNULL)
    need(sha(q/'gradle/verification-metadata.xml')==sha(d/'gradle/verification-metadata.xml'),'register')
    with zipfile.ZipFile(a) as z:
        n=z.namelist()
        need(z.testzip() is None and len(n)==len(set(n)) and {'classes.dex','AndroidManifest.xml'}<=set(n),'ZIP')
        need(('L'+pkg.replace('.','/')+'/MayyaProbe;').encode() in z.read('classes.dex'),'DEX descriptor')
        need(not any(x.startswith('lib/') or (x.upper().startswith('META-INF/') and x.upper().endswith(('.SF','.RSA','.DSA','.EC'))) for x in n),'unexpected native libs/signature')
        with a.open('rb') as f:
            f.seek(z.start_dir-16); need(f.read(16)!=b'APK Sig Block 42','signing block')
    def dump(k,*args): return subprocess.check_output(['aapt2','dump',k,str(a),*args],text=True)
    b=dump('badging'); t=dump('xmltree','--file','AndroidManifest.xml'); u=dump('permissions')
    need(badging_ok(b,pkg),'badging')
    need(len(re.findall(r'^\s*E: instrumentation\b',t,re.M))==1 and pkg+'.MayyaProbe' in t and any('targetPackage' in x and '="'+pkg+'"' in x for x in t.splitlines()),'self instrumentation')
    need(not re.search(r'\buses-permission',t+'\n'+u),'permissions')
    need(sha(a)==h,'APK unchanged')
    out={'result':'UNSIGNED_ACCEPT_FIX01_PASS','apk':str(a),'apk_sha256':h,'package':pkg,'min_sdk':29,'target_sdk':35,'recipe_sha256':sha(p),'audit_sha256':sha(Path(__file__)),'log_sha256':sha(d/'bake.log'),'register_sha256':sha(d/'gradle/verification-metadata.xml'),'signing':'NOT_RUN','install':'NOT_RUN','runtime':'NOT_RUN'}
    with (d/'receipt_FIX01.json').open('x') as f: json.dump(out,f,indent=2); f.write('\n')
    print('PACKAGE='+pkg); print('MIN=29 TARGET=35'); print('APK_SHA256='+h); print('GPOS_MAYYA_05E_UNSIGNED_ACCEPT_FIX01_PASS')
if __name__=='__main__': main()
