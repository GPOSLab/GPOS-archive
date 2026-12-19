from pathlib import Path
import hashlib,json,os,re,subprocess,tempfile
L=Path.home()/'GPOS/LilBaker'; Q=L/'ComposeAndroidStock03_yKnFHA'
PIN='9ac957da1c2b5062b0247c4afdaf732365b40290a8d84d9f07c7d5ff81de2244'
def sha(p):
    with p.open('rb') as f: return hashlib.file_digest(f,'sha256').hexdigest()
def need(ok,msg):
    if not ok: raise SystemExit('HOLD '+msg)
subprocess.run(['sha256sum','-c','admitted.sha256'],cwd=Q,check=True)
p=L/'Bundle06B_1cC25Q'; r=json.loads((p/'receipt.json').read_text()); a=(p/r['aab']).resolve()
need(a.is_relative_to(p.resolve()) and r['result']=='PASS' and sha(a)==r['sha256']==PIN,'bundle pin')
rr=[json.loads(x.read_text()) for x in L.glob('R8_06D_*/receipt.json')]
rr=[x for x in rr if x.get('version')=='06D' and x.get('result')=='PASS']
need(len(rr)==1,'unique R8 receipt')
pins=rr[0]['classpath_sha256']; cp=list(pins)
need(bool(cp) and all(sha(Path(x))==pins[x] for x in cp),'classpath pins')
need(sum(Path(x).name=='bundletool-1.17.1.jar' for x in cp)==1,'bundletool identity')
d=Path(tempfile.mkdtemp(prefix='Packaging06EConfig_',dir=L))
v=subprocess.run(['java','-Xmx512m','-cp',os.pathsep.join(cp),'com.android.tools.build.bundletool.BundleToolMain','dump','config','--bundle='+str(a)],cwd=d,capture_output=True,text=True,timeout=120)
(d/'config.txt').write_text(v.stdout); (d/'stderr.txt').write_text(v.stderr)
need(v.returncode==0 and bool(v.stdout.strip()),'config dump; LAB='+str(d))
for line in v.stdout.splitlines():
    if re.search('alignment|uncompress|enabled',line,re.I): print(line.strip())
need(sha(a)==PIN and all(sha(Path(x))==pins[x] for x in cp),'originals changed')
subprocess.run(['sha256sum','-c','admitted.sha256'],cwd=Q,check=True)
(d/'receipt.json').write_text(json.dumps({'version':'06E-CONFIG','result':'DUMP_COMPLETE','aab_sha256':PIN,'config_sha256':sha(d/'config.txt'),'not_run':['APK generation','ZIP alignment','signing','installation','runtime']},indent=2)+'\n')
print('GPOS_06E_CONFIG_DUMP_DONE'); print('LAB='+str(d))
