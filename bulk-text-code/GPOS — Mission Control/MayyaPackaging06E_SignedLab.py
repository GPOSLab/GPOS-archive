from pathlib import Path
import hashlib,json,os,re,secrets,shutil,struct,subprocess,tempfile,zipfile
L=Path.home()/'GPOS/LilBaker'; Q=L/'ComposeAndroidStock03_yKnFHA'
PIN='9ac957da1c2b5062b0247c4afdaf732365b40290a8d84d9f07c7d5ff81de2244'
PKG='com.gpos.bakery.bundle06b'
LIBS={'lib/arm64-v8a/libgposnative03.so':'f65ba474c3d8b851457f43ea3aaf17d95744e018d00e152a4b31515c98e50644','lib/arm64-v8a/libc++_shared.so':'05bef9d3901910c3ff8ab450b03bc8b28383d363a2290f2f7b9aed7331ea6ff7'}
def sha(p):
    with p.open('rb') as f: return hashlib.file_digest(f,'sha256').hexdigest()
def need(ok,msg):
    if not ok: raise RuntimeError(msg)
def cert_from_report(s):
    pat=r'^\s*(?:Signer #1|V(?:2|3)(?:\.\d+)? Signer) certificate SHA-256 digest:\s*([0-9a-fA-F:\s]+?)\s*$'
    found={re.sub(r'[:\s]','',x).lower() for x in re.findall(pat,s,re.M)}
    counts=re.findall(r'^Number of signers:\s*(\d+)\s*$',s,re.M)
    need(len(found)==1 and all(len(x)==64 for x in found) and counts==['1'],'certificate report ambiguous')
    need(re.search(r'^Verifies\s*$',s,re.M) is not None,'missing Verifies')
    need(re.search(r'^Verified using v[23](?:\.1)? scheme[^\n]*:\s*true\s*$',s,re.M|re.I) is not None,'no v2/v3 proof')
    return next(iter(found))
def offset(f,info):
    f.seek(info.header_offset); h=f.read(30)
    need(len(h)==30 and h[:4]==b'PK\x03\x04','local ZIP header')
    n,e=struct.unpack_from('<HH',h,26)
    need(struct.unpack_from('<H',h,8)[0]==info.compress_type,'ZIP method mismatch')
    need(f.read(n)==info.filename.encode('utf-8'),'ZIP name mismatch')
    return info.header_offset+30+n+e
def tamper(b):
    # Change only the signed end-of-central-directory comment, keeping the ZIP valid.
    i=b.rfind(b'PK\x05\x06',max(0,len(b)-65557))
    need(i>=0 and i+22<=len(b),'EOCD absent')
    n=struct.unpack_from('<H',b,i+20)[0]
    need(i+22+n==len(b) and n==0,'unexpected EOCD comment')
    return b[:i+20]+b'\x01\x00'+b'X'
def main():
    os.umask(0o077)
    need(not list(L.glob('Packaging06ESigned_*')),'prior signing lab exists; recover before retry')
    for t in ('java','keytool','apksigner','aapt2','zipalign'): need(shutil.which(t),t+' missing')
    subprocess.run(['sha256sum','-c','admitted.sha256'],cwd=Q,check=True)
    p=L/'Bundle06B_1cC25Q'; r=json.loads((p/'receipt.json').read_text()); a=(p/r['aab']).resolve()
    need(a.is_relative_to(p.resolve()) and r['result']=='PASS' and sha(a)==r['sha256']==PIN,'AAB pin')
    rr=[json.loads(x.read_text()) for x in L.glob('R8_06D_*/receipt.json')]
    rr=[x for x in rr if x.get('version')=='06D' and x.get('result')=='PASS']
    need(len(rr)==1,'unique R8 receipt')
    pins=rr[0]['classpath_sha256']; cp=list(pins)
    need(bool(cp) and all(sha(Path(x))==pins[x] for x in cp),'classpath pins')
    need(sum(Path(x).name=='bundletool-1.17.1.jar' for x in cp)==1,'bundletool identity')
    d=Path(tempfile.mkdtemp(prefix='Packaging06ESigned_',dir=L)); print('LAB='+str(d),flush=True)
    rec={'version':'06E-SIGNED','result':'HOLD','aab_sha256':PIN,'scope':'synthetic API35 ARM64 split set; TEST signer only','apks':{},'not_run':['RELRO','ART runtime','actual 16KB device','AAB signing','KeyGen integration','installation','release']}
    def save(): (d/'receipt.json').write_text(json.dumps(rec,indent=2)+'\n')
    def run(n,args,timeout=180,good=True):
        q=subprocess.run(args,cwd=d,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,timeout=timeout)
        (d/(n+'.log')).write_text(q.stdout)
        if good: need(q.returncode==0,n+' exit '+str(q.returncode))
        return q
    save()
    try:
        # Private lab only; no other signer path is accessed.
        pw=d/'test.pass'; pw.write_text(secrets.token_hex(24)+'\n'); ks=d/'lab-only.p12'; der=d/'lab-cert.der'
        run('keygen',['keytool','-genkeypair','-alias','lab','-keyalg','RSA','-keysize','3072','-validity','365','-dname','CN=GPOS DISPOSABLE 06E TEST ONLY','-storetype','PKCS12','-keystore',str(ks),'-storepass:file',str(pw),'-noprompt'])
        run('cert',['keytool','-exportcert','-alias','lab','-keystore',str(ks),'-storetype','PKCS12','-storepass:file',str(pw),'-file',str(der)])
        fp=sha(der); rec['test_cert_sha256']=fp; save(); print('TEST CERT CREATED',flush=True)
        spec=d/'device.json'; spec.write_text(json.dumps({'supportedAbis':['arm64-v8a'],'supportedLocales':['en'],'screenDensity':420,'sdkVersion':35}))
        apks=d/'specimen.apks'
        run('build-apks',['java','-Xmx768m','-cp',os.pathsep.join(cp),'com.android.tools.build.bundletool.BundleToolMain','build-apks','--bundle='+str(a),'--output='+str(apks),'--device-spec='+str(spec),'--ks='+str(ks),'--ks-key-alias=lab','--ks-pass=file:'+str(pw),'--key-pass=file:'+str(pw)],timeout=300)
        rec['apk_set_sha256']=sha(apks); print('APK SET GENERATED',flush=True)
        seen={}; native_apk=None
        with zipfile.ZipFile(apks) as z:
            names=z.namelist(); need(len(names)==len(set(names)) and z.testzip() is None and 'toc.pb' in names,'APK set ZIP')
            names=[n for n in names if n.endswith('.apk')]; need(bool(names),'no generated APKs')
            for i,n in enumerate(names):
                tag='apk'+str(i); f=d/(tag+'.apk'); f.write_bytes(z.read(n))
                item={'member':n,'sha256':sha(f),'native':{}}; rec['apks'][tag]=item; save()
                v=run(tag+'-verify',['apksigner','verify','--min-sdk-version','35','--max-sdk-version','35','--verbose','--print-certs',str(f)])
                need(cert_from_report(v.stdout)==fp,tag+' wrong signer'); item['signer']='MATCH'
                b=run(tag+'-badging',['aapt2','dump','badging',str(f)]).stdout
                need(re.search(r"^package: name='"+re.escape(PKG)+r"' versionCode='1'",b,re.M) is not None,tag+' package')
                run(tag+'-zipalign',['zipalign','-c','4',str(f)])
                with zipfile.ZipFile(f) as apk, f.open('rb') as raw:
                    nn=apk.namelist(); need(len(nn)==len(set(nn)) and apk.testzip() is None and 'AndroidManifest.xml' in nn,tag+' invalid ZIP')
                    for x in nn:
                        if not (x.startswith('lib/') and x.endswith('.so')): continue
                        need(x in LIBS and hashlib.sha256(apk.read(x)).hexdigest()==LIBS[x],tag+' native pin')
                        info=apk.getinfo(x); o=offset(raw,info); stored=info.compress_type==zipfile.ZIP_STORED
                        need(info.compress_type in (zipfile.ZIP_STORED,zipfile.ZIP_DEFLATED),tag+' ZIP method')
                        item['native'][x]={'stored':stored,'offset':o,'alignment_16k':'PASS' if stored and o%16384==0 else 'FAIL' if stored else 'NOT_APPLICABLE_COMPRESSED'}
                        need(not stored or o%16384==0,tag+' 16KB alignment')
                        seen[x]=seen.get(x,0)+1; native_apk=f
                save(); print(tag,'CERT / PACKAGE / ZIP OK',flush=True)
        need(set(seen)==set(LIBS) and native_apk is not None,'native coverage'); rec['native_counts']=seen
        print('NATIVE BYTES MATCH 2/2',flush=True)
        modes=[v['stored'] for item in rec['apks'].values() for v in item['native'].values()]
        rec['native_zip_alignment']='PASS_16K' if all(modes) else 'COMPRESSED_PRESENT_EXTRACTION_POLICY_NOT_RUN'
        print('NATIVE ZIP:',rec['native_zip_alignment'],flush=True)
        good=native_apk.read_bytes(); m=d/'tampered.apk'; m.write_bytes(tamper(good))
        with zipfile.ZipFile(native_apk) as x,zipfile.ZipFile(m) as y:
            need(y.testzip() is None and x.namelist()==y.namelist() and all(x.read(n)==y.read(n) for n in x.namelist()),'mutant ZIP integrity')
        v=run('mutant-verify',['apksigner','verify','--min-sdk-version','35','--max-sdk-version','35','--verbose','--print-certs',str(m)],good=False)
        need(v.returncode!=0 and re.search(r'digest mismatch|integrity check failed|digest of contents.*(?:did not verify|mismatch)|digest.*(?:expected|actual)',v.stdout,re.I),'mutant rejection reason unproved')
        rec['mutant_sha256']=sha(m); rec['negative']='VALID_ZIP_TAMPER_REJECTED'; print('MUTANT SIGNATURE REJECTED PASS',flush=True)
        need(sha(a)==PIN and all(sha(Path(x))==pins[x] for x in cp),'originals changed')
        need(all(sha(d/(k+'.apk'))==v['sha256'] for k,v in rec['apks'].items()),'generated originals changed')
        subprocess.run(['sha256sum','-c','admitted.sha256'],cwd=Q,check=True)
        rec['result']='PASS' if all(modes) else 'HOLD_COMPRESSED_EXTRACTION_POLICY'; save()
        print('GPOS_06E_SIGNED_APK_AUDIT_'+rec['result'],flush=True)
    except Exception as e:
        rec['reason']=str(e) if isinstance(e,RuntimeError) else type(e).__name__; save(); print('HOLD:',rec['reason']); print('LAB='+str(d)); raise SystemExit(1)
    print('LAB='+str(d))
if __name__=='__main__': main()
