from pathlib import Path
import hashlib,json,zipfile,tempfile,subprocess,re
L=Path.home()/'GPOS/LilBaker'
def sha(b): return hashlib.sha256(b).hexdigest()
coords={'mockito-core-5.14.1.jar':'org.mockito:mockito-core:5.14.1',
'byte-buddy-1.15.3.jar':'net.bytebuddy:byte-buddy:1.15.3',
'byte-buddy-agent-1.15.3.jar':'net.bytebuddy:byte-buddy-agent:1.15.3',
'objenesis-3.3.jar':'org.objenesis:objenesis:3.3'}
P=[]
for p in L.glob('MayyaMockitoStock03_*'):
    try:
        r=json.loads((p/'stock.json').read_text())
        if r['result']=='CANDIDATE' and not r['errors']: P.append((p,r))
    except (OSError,ValueError,KeyError): pass
assert len(P)==1,'HOLD stock selection'
p,r=P[0]; rows=r['artifacts']
assert len(rows)==4 and {x['name']:x['coordinate'] for x in rows}==coords
blobs={}
for x in rows:
    g,a,v=x['coordinate'].split(':'); n=x['name']
    rel=g.replace('.','/')+'/'+a+'/'+v+'/'+n
    assert x['sources']==[u+rel for u in ('https://repo.maven.apache.org/maven2/','https://repo1.maven.org/maven2/')]
    b=(p/n).read_bytes()
    assert len(b)==x['bytes'] and sha(b)==x['sha256'],n
    blobs[n]=b
S=list(L.glob('DoorbellStock_v01_*/gradle-bin.zip'))
assert len(S)==1,'HOLD archive selection'
with S[0].open('rb') as f: assert hashlib.file_digest(f,'sha256').hexdigest()=='31c55713e40233a8303827ceb42ca48a47267a0ad4bab9177123121e71524c26'
with zipfile.ZipFile(S[0]) as z:
    for n in ('junit-4.13.2.jar','hamcrest-core-1.3.jar'):
        m=[x for x in z.namelist() if x.startswith('gradle-8.10.2/lib/') and x.rsplit('/',1)[-1]==n]
        assert len(m)==1,n
        blobs[n]=z.read(m[0])
D=Path(tempfile.mkdtemp(prefix='MayyaMockito04_',dir=L))
print('LAB='+str(D),flush=True)
for n,b in blobs.items(): (D/n).write_bytes(b)
(D/'mockito-extensions').mkdir()
(D/'mockito-extensions/org.mockito.plugins.MockMaker').write_text('mock-maker-subclass\n')
(D/'SupplierTest.java').write_text('''import org.junit.Test;
import static org.junit.Assert.*;
import static org.mockito.Mockito.*;
public class SupplierTest {
 public static class Supplier {
  public int stock() { throw new AssertionError("REAL SUPPLIER CALLED"); }
 }
 static int available(Supplier s) {
  try { return s.stock(); }
  catch (IllegalStateException e) { return Boolean.getBoolean("gpos.mutant") ? -2 : -1; }
 }
 @Test public void goodDelivery() {
  Supplier s=mock(Supplier.class);
  assertEquals(Supplier.class,s.getClass().getSuperclass());
  when(s.stock()).thenReturn(7);
  assertEquals(7,available(s)); verify(s).stock(); verifyNoMoreInteractions(s);
 }
 @Test public void failedDelivery() {
  Supplier s=mock(Supplier.class);
  when(s.stock()).thenThrow(new IllegalStateException("offline"));
  assertEquals("GPOS_SUPPLIER_REGRESSION",-1,available(s));
  verify(s).stock(); verifyNoMoreInteractions(s);
 }
 @Test public void emptyDelivery() {
  Supplier s=mock(Supplier.class);
  when(s.stock()).thenReturn(0);
  assertEquals(0,available(s)); verify(s).stock(); verifyNoMoreInteractions(s);
 }
}
''')
cp='.:'+':'.join(blobs)
subprocess.run(['javac','-cp',cp,'SupplierTest.java'],cwd=D,check=True)
results={}
for name,opts in [('good',[]),('mutant',['-Dgpos.mutant=true'])]:
    q=subprocess.run(['java',*opts,'-cp',cp,'org.junit.runner.JUnitCore','SupplierTest'],cwd=D,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)
    (D/(name+'.log')).write_text(q.stdout)
    ok=(q.returncode==0 and 'OK (3 tests)' in q.stdout) if name=='good' else (q.returncode==1 and bool(re.search(r'Tests run:\s*3,\s*Failures:\s*1',q.stdout)) and '1) failedDelivery(SupplierTest)' in q.stdout and 'java.lang.AssertionError: GPOS_SUPPLIER_REGRESSION expected:<-1> but was:<-2>' in q.stdout)
    results[name]={'exit':q.returncode,'accepted':ok,'log_sha256':sha((D/(name+'.log')).read_bytes())}
    print(name.upper()+(' PASS' if ok else ' HOLD'),flush=True)
    if not ok: print(q.stdout,flush=True); break
passed=len(results)==2 and all(x['accepted'] for x in results.values())
(D/'receipt.json').write_text(json.dumps({'project':'Lil Baker / Donkey Test #1','version':'MayyaMockito04','claim':'subclass mocks, exception injection, interaction verification and regression detection','tool_env':'Mockito 5.14.1 / Termux JVM','method':'baseline and controlled fallback mutation','result':'PASS' if passed else 'HOLD','defect_class':'NONE' if passed else 'UNCLASSIFIED','retest':'inspect retained logs','owner_gate':'no APK install or release','evidence':results,'jars':{n:sha(b) for n,b in blobs.items()},'stock_receipt_sha256':sha((p/'stock.json').read_bytes()),'source_sha256':sha((D/'SupplierTest.java').read_bytes())},indent=2)+'\n')
assert passed,'HOLD Mockito instrument; inspect logs'
print('GPOS_MOCKITO_INSTRUMENT_PASS 3/3 + 1/1 defect detected')
print('LAB='+str(D))
