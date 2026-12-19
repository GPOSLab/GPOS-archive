#!/data/data/com.termux/files/usr/bin/bash
(
set -euo pipefail
python3 - <<'PY'
from pathlib import Path
import hashlib, json, re, shutil, subprocess, tempfile
import xml.etree.ElementTree as E
L=Path.home()/'GPOS/LilBaker'
Q=L/'ComposeAndroidStock03_yKnFHA'
S=list(L.glob('DoorbellStock_v01_*'))
if len(S)!=1: raise SystemExit('HOLD: ambiguous Gradle stock')
subprocess.run(['sha256sum','-c','admitted.sha256'],cwd=Q,check=True)
root=E.parse(Q/'gradle/verification-metadata.xml').getroot()
stock=S[0]; cache=stock/'gradle-home/caches/modules-2/files-2.1'
import zipfile
archive=stock/'gradle-bin.zip'
with archive.open('rb') as f:
    dist_sha=hashlib.file_digest(f,'sha256').hexdigest()
assert dist_sha=='31c55713e40233a8303827ceb42ca48a47267a0ad4bab9177123121e71524c26', 'HOLD Gradle archive fingerprint'
archive_pins={}
with zipfile.ZipFile(archive) as z:
    for name in ('junit-4.13.2.jar','hamcrest-core-1.3.jar'):
        entries=[x for x in z.namelist() if x.startswith('gradle-8.10.2/lib/') and x.rsplit('/',1)[-1]==name]
        assert len(entries)==1, 'HOLD archive member: '+name
        archive_pins[name]=hashlib.sha256(z.read(entries[0])).hexdigest()
print('GPOS_GRADLE_ARCHIVE_JAR_PINS_READY',flush=True)
chosen={}; missing=[]
for g,m,v in [('junit','junit','4.13.2'),('org.hamcrest','hamcrest-core','1.3')]:
    name=f'{m}-{v}.jar'
    pins={h.get('value') for c in root.findall('{*}components/{*}component') if (c.get('group'),c.get('name'),c.get('version'))==(g,m,v) for a in c.findall('{*}artifact') if a.get('name')==name for h in a.findall('{*}sha256')}
    files=list((cache/g/m/v).glob('*/'+name))+list((stock/'gradle-8.10.2/lib').glob('**/'+name))
    assert not pins or pins=={archive_pins[name]}, 'HOLD conflicting existing pin: '+name
    pins={archive_pins[name]}
    matches=[f for f in files if hashlib.sha256(f.read_bytes()).hexdigest() in pins]
    print(f'{name}: found={len(files)} pinned={len(pins)} matched={len(matches)}',flush=True)
    if len(pins)==1 and matches: chosen[name]=matches[0]
    else: missing.append(name)
if missing: raise SystemExit('HOLD UNQUALIFIED_TEST_STOCK: '+', '.join(missing))
D=Path(tempfile.mkdtemp(prefix='MayyaJUnit01_',dir=L))
for n,f in chosen.items(): shutil.copyfile(f,D/n)
cp='.:junit-4.13.2.jar:hamcrest-core-1.3.jar'
(D/'StockTest.java').write_text('''import org.junit.Test;
import static org.junit.Assert.*;
class Stock {
 static int remaining(int total,int order) {
  if(order<0 || order>total) throw new IllegalArgumentException();
  return Boolean.getBoolean("gpos.mutant") ? total+order : total-order;
 }
}
public class StockTest {
 @Test public void normal() { assertEquals("GPOS_STOCK_REGRESSION",7,Stock.remaining(10,3)); }
 @Test public void zero() { assertEquals(10,Stock.remaining(10,0)); }
 @Test(expected=IllegalArgumentException.class) public void overdraw() { Stock.remaining(2,3); }
}
''')
print('LAB='+str(D),flush=True)
subprocess.run(['javac','-cp',cp,'StockTest.java'],cwd=D,check=True)
results={}
for label,opts in [('good',[]),('mutant',['-Dgpos.mutant=true'])]:
    p=subprocess.run(['java',*opts,'-cp',cp,'org.junit.runner.JUnitCore','StockTest'],cwd=D,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)
    (D/(label+'.log')).write_text(p.stdout)
    if label=='good':
        ok=p.returncode==0 and 'OK (3 tests)' in p.stdout
    else:
        ok=p.returncode==1 and bool(re.search(r'Tests run:\s*3,\s*Failures:\s*1',p.stdout)) and '1) normal(StockTest)' in p.stdout and 'java.lang.AssertionError: GPOS_STOCK_REGRESSION expected:<7> but was:<13>' in p.stdout
    results[label]={'exit':p.returncode,'accepted':ok,'log_sha256':hashlib.sha256((D/(label+'.log')).read_bytes()).hexdigest()}
    print(label.upper()+(' PASS' if ok else ' HOLD'),flush=True)
    if not ok: print(p.stdout,flush=True)
receipt={'project':'Lil Baker / Donkey Test #1','version':'MayyaJUnit01','claim':'detect controlled arithmetic regression','tool_env':'JUnit 4.13.2 / Termux JVM','method':'baseline and controlled arithmetic mutation','result':'PASS' if all(r['accepted'] for r in results.values()) else 'HOLD','defect_class':'NONE' if all(r['accepted'] for r in results.values()) else 'UNCLASSIFIED','retest':'inspect saved logs if HOLD','evidence':results,'jars':{n:hashlib.sha256((D/n).read_bytes()).hexdigest() for n in chosen},'source_sha256':hashlib.sha256((D/'StockTest.java').read_bytes()).hexdigest(),'owner_gate':'no APK installation or release'}
receipt['stock_provenance']={'gradle_archive_sha256':dist_sha,'archive_jar_pins':archive_pins}
(D/'receipt.json').write_text(json.dumps(receipt,indent=2)+'\n')
if not all(r['accepted'] for r in results.values()): raise SystemExit('HOLD HARNESS: inspect saved logs')
print('GPOS_JUNIT_INSTRUMENT_PASS 3/3 + 1/1 defect detected')
print('LAB='+str(D))
PY
)
