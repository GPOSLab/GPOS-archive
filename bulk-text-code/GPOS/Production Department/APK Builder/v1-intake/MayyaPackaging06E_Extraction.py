from pathlib import Path
import hashlib,json,subprocess,tempfile,zipfile,re
L=Path.home()/'GPOS/LilBaker/Packaging06ESigned_k5ezb3o2'
def sha(p):
    with p.open('rb') as f: return hashlib.file_digest(f,'sha256').hexdigest()
def need(ok,msg):
    if not ok: raise SystemExit('HOLD '+msg)
m=[]
for p in L.glob('AAPT2_FIX01_*/CERT_FIX01_*/receipt.json'):
    r=json.loads(p.read_text())
    if r.get('result')=='HOLD_COMPRESSED_EXTRACTION_POLICY': m.append((p.parent,r))
need(len(m)==1,'unique audit receipt'); d,r=m[0]
need(r.get('negative')=='VALID_ZIP_TAMPER_REJECTED' and r.get('test_cert_sha256')=='f01dc98593c40f5c153476f4ea2e29ca80bf5f5f426b65360c825d5202561e60','prior audit')
a=d.parent/'specimen.apks'
need(sha(a)==r['apk_set_sha256'],'APK set pin')
need(len(r['apks'])==2,'APK count')
protected={d/'receipt.json':sha(d/'receipt.json'),a:sha(a)}
out=Path(tempfile.mkdtemp(prefix='Extraction_',dir=d)); results={}
for tag,item in sorted(r['apks'].items()):
    need(tag in ('apk0','apk1'),'APK tag'); f=d/(tag+'.apk')
    need(sha(f)==item['sha256'],'APK pin'); protected[f]=sha(f)
    with zipfile.ZipFile(a) as z: need(hashlib.sha256(z.read(item['member'])).hexdigest()==sha(f),'set member pin')
    v=subprocess.run(['aapt2','dump','xmltree',str(f),'--file','AndroidManifest.xml'],capture_output=True,text=True,timeout=30)
    (out/(tag+'-manifest.txt')).write_text(v.stdout); (out/(tag+'-stderr.txt')).write_text(v.stderr)
    need(v.returncode==0 and 'E: manifest' in v.stdout,'manifest dump '+tag+' LAB='+str(out))
    lines=[x.strip() for x in v.stdout.splitlines() if re.search(r'\bextractNativeLibs\b|^\s*A:\s+(?:android:)?split(?:\(|=)|^\s*E: application\b',x)]
    results[tag]={'member':item['member'],'manifest_sha256':sha(out/(tag+'-manifest.txt')),'lines':lines}
    print(tag,item['member']); print('\n'.join(lines) or 'NO MATCHING ATTRIBUTES')
need(all(sha(f)==h for f,h in protected.items()),'originals changed')
(out/'receipt.json').write_text(json.dumps({'version':'06E-EXTRACTION','result':'DUMP_COMPLETE','apk_set_sha256':sha(a),'results':results,'not_run':['installation','runtime','16KB device','release']},indent=2)+'\n')
print('GPOS_06E_EXTRACTION_DUMP_DONE'); print('LAB='+str(out))
