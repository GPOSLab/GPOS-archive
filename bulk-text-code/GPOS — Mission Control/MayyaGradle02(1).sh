#!/data/data/com.termux/files/usr/bin/bash
(
set -euo pipefail
python3 - <<'PY'
from pathlib import Path
import hashlib,json,os,shutil,subprocess,tempfile,zipfile
import xml.etree.ElementTree as E
L=Path.home()/'GPOS/LilBaker'
Q=L/'ComposeAndroidStock03_yKnFHA'
S=list(L.glob('DoorbellStock_v01_*'))
assert len(S)==1,'HOLD stock selection'
S=S[0]
subprocess.run(['sha256sum','-c','admitted.sha256'],cwd=Q,check=True)
def sha(p):
    with p.open('rb') as f: return hashlib.file_digest(f,'sha256').hexdigest()
A=S/'gradle-bin.zip'
assert sha(A)=='31c55713e40233a8303827ceb42ca48a47267a0ad4bab9177123121e71524c26'
names=('junit-4.13.2.jar','hamcrest-core-1.3.jar')
with zipfile.ZipFile(A) as z:
    pins={}
    for n in names:
        m=[x for x in z.namelist() if x.startswith('gradle-8.10.2/lib/') and x.rsplit('/',1)[-1]==n]
        assert len(m)==1,n
        pins[n]=hashlib.sha256(z.read(m[0])).hexdigest()
    G=S/'gradle-8.10.2/bin/gradle'
    assert G.read_bytes()==z.read('gradle-8.10.2/bin/gradle')
P=[]
for p in L.glob('MayyaJUnit01_*'):
    try:
        r=json.loads((p/'receipt.json').read_text())
        if r['result']=='PASS' and r['jars']==pins and sha(p/'StockTest.java')=='59bed4a210bd3cf37922eebdba0949b8fcbbee1d0045922ca5c43f35837fa0e9' and all(sha(p/n)==pins[n] for n in names) and all(r['evidence'][k]['accepted'] and sha(p/(k+'.log'))==r['evidence'][k]['log_sha256'] for k in ('good','mutant')):
            P.append(p)
    except (OSError,ValueError,KeyError): pass
assert len(P)==1,'HOLD qualified JUnit lab selection'
D=Path(tempfile.mkdtemp(prefix='MayyaGradle02_',dir=L))
print('LAB='+str(D),flush=True)
for n in names: shutil.copyfile(P[0]/n,D/n)
(D/'src/test/java').mkdir(parents=True)
shutil.copyfile(P[0]/'StockTest.java',D/'src/test/java/StockTest.java')
(D/'gradle').mkdir()
base=Q/'gradle/verification-metadata.xml'
shutil.copyfile(base,D/'gradle/verification-metadata.xml')
(D/'settings.gradle').write_text("rootProject.name='MayyaGradle02'\n")
(D/'gradle.properties').write_text('org.gradle.jvmargs=-Xmx512m -Dfile.encoding=UTF-8\norg.gradle.workers.max=1\n')
(D/'build.gradle').write_text('''plugins { id 'java' }
dependencies { testImplementation files('junit-4.13.2.jar','hamcrest-core-1.3.jar') }
test { useJUnit(); systemProperty 'gpos.mutant','false' }
tasks.register('mutantTest', Test) {
    testClassesDirs = sourceSets.test.output.classesDirs
    classpath = sourceSets.test.runtimeClasspath
    useJUnit()
    systemProperty 'gpos.mutant','true'
}
''')
env=dict(os.environ,GRADLE_USER_HOME=str(S/'gradle-home'))
results={}
for task in ('test','mutantTest'):
    cmd=['sh',str(G),'--offline','--dependency-verification=strict','--no-daemon','--max-workers=1','-Dorg.gradle.native=false','--console=plain',task]
    log=D/(task+'.log')
    with log.open('w') as f: rc=subprocess.run(cmd,cwd=D,env=env,stdout=f,stderr=subprocess.STDOUT).returncode
    xml=D/'build/test-results'/task/'TEST-StockTest.xml'
    try:
        t=E.parse(xml).getroot(); cases=t.findall('testcase')
        failed=[c for c in cases if c.find('failure') is not None]
        expected=task=='mutantTest'
        ok=(t.tag=='testsuite' and t.get('tests')=='3' and t.get('errors')=='0' and t.get('skipped')=='0' and t.get('failures')==str(int(expected)) and sorted(c.get('name') for c in cases)==['normal','overdraw','zero'] and len(failed)==int(expected) and not any(c.find('error') is not None or c.find('skipped') is not None for c in cases))
        if expected:
            ok=ok and rc==1 and failed[0].get('name')=='normal' and 'GPOS_STOCK_REGRESSION expected:<7> but was:<13>' in (failed[0].find('failure').get('message','') or '')
        else: ok=ok and rc==0
    except (OSError,E.ParseError,IndexError): ok=False
    results[task]={'exit':rc,'accepted':bool(ok),'log_sha256':sha(log),'xml_sha256':sha(xml) if xml.is_file() else None}
    if not ok:
        print('\n'.join(log.read_text().splitlines()[-24:]),flush=True)
        print('HOLD '+task,flush=True)
        break
    print(task+' XML PASS',flush=True)
assert sha(base)==sha(D/'gradle/verification-metadata.xml'),'HOLD register changed'
passed=len(results)==2 and all(x['accepted'] for x in results.values())
(D/'receipt.json').write_text(json.dumps({'project':'Lil Baker / Donkey Test #1','version':'MayyaGradle02','claim':'Gradle detects controlled regression and emits XML','tool_env':'Gradle 8.10.2 / Termux JVM','method':'baseline and mutant tasks','result':'PASS' if passed else 'HOLD','defect_class':'NONE' if passed else 'UNCLASSIFIED','evidence':results,'retest':'inspect logs/XML on HOLD','owner_gate':'no APK installation or release','jars':pins},indent=2)+'\n')
assert passed,'HOLD Gradle test instrument'
print('GPOS_GRADLE_TEST_XML_PASS 3/3 + 1/1 defect detected')
print('LAB='+str(D))
PY
)
