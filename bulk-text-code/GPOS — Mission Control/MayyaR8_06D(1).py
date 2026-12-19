from pathlib import Path
import hashlib, json, os, re, struct, subprocess, tempfile, zipfile
import xml.etree.ElementTree as E
L=Path.home()/'GPOS/LilBaker'; Q=L/'ComposeAndroidStock03_yKnFHA'
# Select by verified receipt, not by a screenshot-transcribed directory name.
PIN='9ac957da1c2b5062b0247c4afdaf732365b40290a8d84d9f07c7d5ff81de2244'
BUILDER='2d0ac036986c0f256b9f327810c25c1dde6d5839956580d3283e0e0f146cb926'
def sha(p):
    with p.open('rb') as f: return hashlib.file_digest(f,'sha256').hexdigest()
subprocess.run(['sha256sum','-c','admitted.sha256'],cwd=Q,check=True)
reg=Q/'gradle/verification-metadata.xml'; rh=sha(reg)
valid=[]
for d in L.glob('Bundle06C_*'):
    try:
        r=json.loads((d/'receipt.json').read_text()); e=r['evidence']
        if r['version']=='06C' and r['result']=='PASS' and r['original_unchanged'] and e['good']['aab_sha256']==PIN and all(e[n]['accepted'] and sha(d/(n+'.log'))==e[n]['log_sha256'] for n in ('good','mutant')): valid.append(d)
    except (OSError,ValueError,KeyError): pass
assert len(valid)==1,'HOLD unique 06C receipt'
pins={}
for a in E.parse(reg).getroot().iter():
    if a.tag.split('}')[-1]=='artifact': pins.setdefault(a.get('name'),set()).update(z.get('value','').lower() for z in a if z.tag.split('}')[-1]=='sha256')
cp=[Path(x) for x in (valid[0]/'classpath.txt').read_text().strip().split(os.pathsep)]
assert cp and all(p.is_file() and p.suffix=='.jar' for p in cp),'HOLD classpath'
ph={str(p):sha(p) for p in cp}
missing=[p.name for p in cp if ph[str(p)] not in pins.get(p.name,set())]
assert not missing,'HOLD unpinned classpath '+','.join(missing)
bs=[p for p in cp if p.name=='builder-8.7.3.jar' and ph[str(p)]==BUILDER]
assert len(bs)==1,'HOLD builder pin'
with zipfile.ZipFile(bs[0]) as z: assert {'com/android/tools/r8/R8.class','com/android/tools/r8/D8.class'}<=set(z.namelist())
# Put the admitted builder first to bind the compiler entrypoints to it.
cp=os.pathsep.join(str(p) for p in bs+[p for p in cp if p not in bs])
lib=L/'DoorbellSDK_FIX03_r65g5u84/sdk/platforms/android-35/android.jar'; lh=sha(lib)
D=Path(tempfile.mkdtemp(prefix='R8_06D_',dir=L)); print('LAB='+str(D),flush=True)
def run(name,args):
    p=subprocess.run(args,cwd=D,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,timeout=180)
    (D/(name+'.log')).write_text(p.stdout)
    if p.returncode:
        print('\n'.join(p.stdout.splitlines()[-12:]),flush=True)
        raise SystemExit('HOLD '+name+' rc='+str(p.returncode))
    return p.stdout
java=['java','-Xmx512m','-cp',cp]; r8=java+['com.android.tools.r8.R8']; d8=java+['com.android.tools.r8.D8']
print('R8:',run('version',r8+['--version']).strip(),flush=True)
package='com.gpos.r8lab'; s=D/'src'; s.mkdir(); classes=D/'classes'; classes.mkdir()
src={'Entry':'public final class Entry { public static int compute(int n) { return Helper.adjust(n); } }','Helper':'public final class Helper { public static int adjust(int n) { return n*3+1; } }','Unused':'public final class Unused { public static int unused(int n) { return n-99; } }'}
for n,t in src.items(): (s/(n+'.java')).write_text('package '+package+';\n'+t+'\n')
run('javac',['javac','--release','8','-d',str(classes)]+[str(s/(n+'.java')) for n in src])
jar=D/'specimen.jar'
with zipfile.ZipFile(jar,'x') as z:
    for p in sorted(classes.rglob('*.class')): z.write(p,p.relative_to(classes).as_posix())
jh=sha(jar)
rules=D/'keep.pro'; rules.write_text('-keep,allowoptimization class '+package+'.Entry { public static int compute(int); }\n-keep,allowobfuscation class '+package+'.Helper { public static int adjust(int); }\n')
for n in ('baseline','good'): (D/n).mkdir()
common=['--release','--min-api','29','--lib',str(lib)]
run('baseline',d8+common+['--output',str(D/'baseline'),str(jar)])
mp=D/'mapping.txt'
run('good',r8+common+['--pg-conf',str(rules),'--pg-map-output',str(mp),'--output',str(D/'good'),str(jar)])
def dex_classes(p):
    b=p.read_bytes(); assert b[:4]==b'dex\n' and len(b)>=112
    u=lambda o:struct.unpack_from('<I',b,o)[0]
    assert u(32)==len(b) and u(36)==112 and u(40)==0x12345678
    sn,so,tn,to,cn,co=[u(o) for o in (56,60,64,68,96,100)]
    assert so+sn*4<=len(b) and to+tn*4<=len(b) and co+cn*32<=len(b)
    names=set()
    for i in range(cn):
        t=u(co+32*i); assert t<tn
        st=u(to+4*t); assert st<sn
        pos=u(so+4*st); assert pos<len(b)
        for _ in range(5):
            a=b[pos]; pos+=1
            if a<128: break
        else: raise ValueError('invalid uleb128')
        name=b[pos:b.index(b'\x00',pos)].decode('ascii'); names.add(name)
    assert len(names)==cn
    return names
def desc(n): return 'L'+n.replace('.','/')+';'
entry,helper,dead=[desc(package+'.'+n) for n in ('Entry','Helper','Unused')]
base=dex_classes(D/'baseline/classes.dex'); good=dex_classes(D/'good/classes.dex')
assert {entry,helper,dead}<=base,'HOLD baseline not established'
print('D8 BASELINE PASS',flush=True)
mm=re.findall(r'^'+re.escape(package)+r'\.Helper -> ([\w.$]+):$',mp.read_text(),re.M)
assert len(mm)==1 and desc(mm[0])!=helper,'HOLD missing renamed Helper mapping'
renamed=desc(mm[0])
def inspect(names):
    return {'entry_kept':entry in names,'unused_removed':dead not in names,'helper_renamed':helper not in names and renamed in names}
a=inspect(good); b=inspect(base)
assert all(a.values()),'HOLD good '+str(a)
print('R8 SHRINK / OBFUSCATE PASS',flush=True)
assert b=={'entry_kept':True,'unused_removed':False,'helper_renamed':False},'HOLD negative '+str(b)
print('MUTANT UNSHRUNK DEX REJECTED PASS',flush=True)
assert sha(jar)==jh and sha(reg)==rh and sha(lib)==lh and all(sha(Path(p))==h for p,h in ph.items()),'HOLD stock changed'
(D/'receipt.json').write_text(json.dumps({'project':'Lil Baker / Donkey Test #1','version':'06D','result':'PASS','builder_sha256':BUILDER,'classpath_sha256':ph,'sdk_sha256':lh,'input_sha256':jh,'good':a,'negative':b,'baseline_classes':sorted(base),'good_classes':sorted(good),'files':{str(p.relative_to(D)):sha(p) for p in D.rglob('*') if p.is_file()},'scope':'direct R8 DEX shrink and obfuscation; optimization enabled but not measured; ART and Gradle release minify not run','owner_gate':'no signing/install/release'},indent=2)+'\n')
print('GPOS_06D_R8_INSTRUMENT_PASS')
