from pathlib import Path
import hashlib,json,os,shutil,subprocess,zipfile
import xml.etree.ElementTree as E
L=Path.home()/'GPOS/LilBaker'; Q=L/'ComposeAndroidStock03_yKnFHA'
def sha(p):
    with p.open('rb') as f: return hashlib.file_digest(f,'sha256').hexdigest()
subprocess.run(['sha256sum','-c','admitted.sha256'],cwd=Q,check=True)
valid=[]
for d in L.glob('Bundle06C_*'):
    try:
        r=json.loads((d/'receipt.json').read_text()); e=r['evidence']
        if r['version']=='06C' and r['result']=='PASS' and r['original_unchanged'] and all(e[n]['accepted'] and sha(d/(n+'.log'))==e[n]['log_sha256'] for n in ('good','mutant')) and e['good']['aab_sha256']=='9ac957da1c2b5062b0247c4afdaf732365b40290a8d84d9f07c7d5ff81de2244': valid.append(d)
    except (OSError,ValueError,KeyError): pass
assert len(valid)==1,'HOLD: unique 06C receipt required'
reg=Q/'gradle/verification-metadata.xml'; pins={}
for a in E.parse(reg).getroot().iter():
    if a.tag.split('}')[-1]=='artifact':
        pins.setdefault(a.get('name'),set()).update(z.get('value','').lower() for z in a if z.tag.split('}')[-1]=='sha256')
paths={Path(p) for p in (valid[0]/'classpath.txt').read_text().strip().split(os.pathsep) if p.endswith('.jar')}
paths.update(L.glob('DoorbellSDK_FIX03_r65g5u84/sdk/build-tools/*/lib/d8.jar'))
pre=Path(os.environ['PREFIX']); paths.update(pre.glob('share/*/d8.jar')); paths.update(pre.glob('share/*/r8.jar'))
paths.update(pre.glob('share/java/*8*.jar')); paths.update(pre.glob('lib/*8*.jar'))
print('=== 06D R8 CELLAR ===')
for n in ('d8','r8'):
    print(n,shutil.which(n) or 'NOT ON PATH')
count=0
for p in sorted({x.resolve() for x in paths if x.is_file()}):
    try:
        with zipfile.ZipFile(p) as z:
            if 'com/android/tools/r8/R8.class' not in z.namelist(): continue
            d8='com/android/tools/r8/D8.class' in z.namelist()
    except (OSError,zipfile.BadZipFile): continue
    count+=1; h=sha(p)
    print(p.name,'D8='+str(d8),'REGISTER='+('MATCH' if h in pins.get(p.name,set()) else 'UNPINNED'))
    print('SHA='+h)
    print('PATH='+str(p))
print('R8 CLASS JARS:',count)
print('GPOS_06D_R8_CELLAR_DONE')
