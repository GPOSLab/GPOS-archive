#!/usr/bin/env python3
"""P4A supplemental inspection; no APK build, install, key access or network."""
from pathlib import Path
import hashlib,json,os,shutil,subprocess,tempfile,zipfile,xml.etree.ElementTree as E
L=Path.home()/'GPOS/LilBaker'
APK='06f898b3b8806557116e49b44f01fe28c25c506a28cbb84ff62c9072bb24bea0'
PINS={'GoldenCore.java': 'a824390abbb353fd7d3549310a1dfa4a6bf751c94e9c6c9d457fb8aa8738b221', 'CouchRecipe.java': 'b11180f3610060cbd3938a7ba58dec216b4d2d4fc994b94eba6b217cc5d6808b', 'NativeRecipes.java': 'd5f8d0737fdf2b549d3904efc8edb4e145d62e6fecaed752fe17ba7bfddad495', 'MainActivity.kt': '8b74cbb45834801e93727bd9d0c4210e9639fdf80d1909f70b31d6850d331936', 'P4Probe.kt': '0123398ffb844c59c34a3b3af2ea0ee341a8a134b73993eefff097301916306c'}
COORDS={'mockito-core-5.14.1.jar':'org.mockito:mockito-core:5.14.1','byte-buddy-1.15.3.jar':'net.bytebuddy:byte-buddy:1.15.3','byte-buddy-agent-1.15.3.jar':'net.bytebuddy:byte-buddy-agent:1.15.3','objenesis-3.3.jar':'org.objenesis:objenesis:3.3'}
def sha(p):
 with p.open('rb') as f:
  h=hashlib.sha256()
  for b in iter(lambda:f.read(1048576),b''):h.update(b)
  return h.hexdigest()
def need(ok,msg):
 if not ok:raise RuntimeError(msg)
def one(items,label):
 need(len(items)==1,'unique '+label+' required');return items[0]
def run(d,task,env):
 log=d/(task+'.log');print('RUN',task,flush=True)
 with log.open('w') as f:
  r=subprocess.run(['sh',str(G),'--offline','--dependency-verification=strict','--no-daemon','--max-workers=1','-Dorg.gradle.native=false','--console=plain',task],cwd=d,env=env,stdout=f,stderr=subprocess.STDOUT,timeout=900)
 print('EXIT',r.returncode,flush=True)
 if r.returncode:print('\n'.join(log.read_text(errors='replace').splitlines()[-15:]),flush=True)
 return r.returncode,sha(log)
TEST=r"""package com.gpos.pocketabomination;
import org.junit.Test;
import static org.junit.Assert.*;
import static org.mockito.Mockito.*;
public class ProductTest {
 @Test public void fact(){GoldenCore.Memory m=mock(GoldenCore.Memory.class);when(m.read()).thenReturn("Tea");assertEquals("DRINK=Tea; MUSIC=Jazz",NativeRecipes.select("FACT",m).text);verify(m).read();verifyNoMoreInteractions(m);}
 @Test public void fault(){GoldenCore.Memory m=mock(GoldenCore.Memory.class);when(m.read()).thenThrow(new IllegalStateException("fixture"));assertEquals("HOLD_MEMORY",NativeRecipes.select("SIMPLE",m).route);verify(m).read();verifyNoMoreInteractions(m);}
 @Test public void scope(){GoldenCore.Memory m=mock(GoldenCore.Memory.class);assertEquals("HOLD_SCOPE",NativeRecipes.select("AI",m).route);verifyNoInteractions(m);}
 @Test public void couch(){GoldenCore.Memory m=mock(GoldenCore.Memory.class);when(m.read()).thenReturn("Coffee");assertEquals("Alex, enjoy a quiet night on the couch with coffee and jazz.",NativeRecipes.select("A4_SERIOUS",m).text);verify(m).read();verifyNoMoreInteractions(m);}
 @Test public void mood(){String s=NativeRecipes.select("PLAYFUL",()->"Tea").text;assertTrue("MUTANT_WITNESS",s.contains(Boolean.getBoolean("gpos.mutant")?"watch the evening light":"teapot is in the band"));}
}
"""
def main():
 global G
 D=Path(tempfile.mkdtemp(prefix='PocketAbominationP4QA01_',dir=L));print('LAB:',D,flush=True)
 rec={'status':'HOLD','scope':'supplemental JVM and scoped NewApi lint; no APK build or Android runtime'}
 def save(): (D/'receipt.json').write_text(json.dumps(rec,indent=2)+'\n')
 try:
  P=one([p for p in L.glob('PocketAbomination04A_*') if (p/'build/outputs/apk/release/PocketAbomination04A-release-unsigned.apk').is_file() and sha(p/'build/outputs/apk/release/PocketAbomination04A-release-unsigned.apk')==APK],'P4A APK');a=P/'build/outputs/apk/release/PocketAbomination04A-release-unsigned.apk';r=json.loads((P/'receipt.json').read_text());need(r['status']=='P4A_UNSIGNED_PASS' and r['sha256']==APK and r['source_sha256']==PINS,'P4A receipt')
  J=P/'src/main/java/com/gpos/pocketabomination';need(all(sha(J/n)==h for n,h in PINS.items()),'P4A source pin')
  S=one(list(L.glob('DoorbellStock_v01_*')),'Gradle stock');G=S/'gradle-8.10.2/bin/gradle';SDK=L/'DoorbellSDK_FIX03_r65g5u84/sdk';Q=L/'ComposeAndroidStock03_yKnFHA';reg='gradle/verification-metadata.xml';need(sha(P/reg)==sha(Q/reg)==r['register'],'register');subprocess.run(['sha256sum','-c','admitted.sha256'],cwd=Q,check=True,stdout=subprocess.DEVNULL)
  need(sha(S/'gradle-bin.zip')=='31c55713e40233a8303827ceb42ca48a47267a0ad4bab9177123121e71524c26','Gradle archive pin')
  protected={str(p):sha(p) for p in [a,P/'receipt.json',P/'build.gradle',P/'settings.gradle',P/'gradle.properties',P/reg,Q/reg]+[p for p in (P/'src').rglob('*') if p.is_file()]}
  stock=one([p for p in L.glob('MayyaMockitoStock03_*') if (p/'stock.json').is_file() and json.loads((p/'stock.json').read_text()).get('result')=='CANDIDATE'],'Mockito stock');rows=json.loads((stock/'stock.json').read_text());need(not rows['errors'] and len(rows['artifacts'])==4 and {x['name']:x['coordinate'] for x in rows['artifacts']}==COORDS,'Mockito stock receipt')
  T=D/'jvm';(T/'libs').mkdir(parents=True);(T/'gradle').mkdir();shutil.copyfile(P/reg,T/reg)
  with zipfile.ZipFile(S/'gradle-bin.zip') as z:
   for n in ('junit-4.13.2.jar','hamcrest-core-1.3.jar'):
    m=one([x for x in z.namelist() if x.startswith('gradle-8.10.2/lib/') and x.rsplit('/',1)[-1]==n],n);(T/'libs'/n).write_bytes(z.read(m))
  for row in rows['artifacts']:
   n=row['name'];b=stock/n;need(b.stat().st_size==row['bytes'] and sha(b)==row['sha256'],'Mockito jar '+n);shutil.copyfile(b,T/'libs'/n)
  M=T/'src/main/java/com/gpos/pocketabomination';M.mkdir(parents=True)
  for n in ('GoldenCore.java','CouchRecipe.java','NativeRecipes.java'):shutil.copyfile(J/n,M/n)
  K=T/'src/test/java/com/gpos/pocketabomination';K.mkdir(parents=True);(K/'ProductTest.java').write_text(TEST)
  X=T/'src/test/resources/mockito-extensions';X.mkdir(parents=True);(X/'org.mockito.plugins.MockMaker').write_text('mock-maker-subclass\n')
  (T/'settings.gradle').write_text("rootProject.name='PocketP4QA01'\n");(T/'gradle.properties').write_text('org.gradle.jvmargs=-Xmx512m -Dfile.encoding=UTF-8\norg.gradle.workers.max=1\n');(T/'build.gradle').write_text("plugins { id 'java' }\ndependencies { testImplementation fileTree(dir: 'libs', include: ['*.jar']) }\ntest { useJUnit(); systemProperty 'gpos.mutant','false' }\ntasks.register('mutantTest', Test) { testClassesDirs = sourceSets.test.output.classesDirs; classpath = sourceSets.test.runtimeClasspath; useJUnit(); systemProperty 'gpos.mutant','true' }\n")
  env=dict(os.environ,GRADLE_USER_HOME=str(S/'gradle-home'),ANDROID_HOME=str(SDK),ANDROID_SDK_ROOT=str(SDK))
  for task in ('test','mutantTest'):
   rc,h=run(T,task,env);xml=one(list((T/'build/test-results'/task).glob('TEST-*.xml')),task+' XML');s=E.parse(xml).getroot();cases=s.findall('testcase');fail=[c for c in cases if c.find('failure') is not None];ok=len(cases)==5 and s.get('errors')=='0' and s.get('skipped')=='0' and ((rc==0 and not fail) if task=='test' else (rc!=0 and len(fail)==1 and fail[0].get('name')=='mood' and 'MUTANT_WITNESS' in (fail[0].find('failure').get('message') or '')));rec[task]={'pass':ok,'log_sha256':h,'xml_sha256':sha(xml)};save();need(ok,task+' report');print(task,'PASS',flush=True)
  V=D/'lint';V.mkdir();(V/'gradle').mkdir()
  for n in ('settings.gradle','gradle.properties','build.gradle',reg):shutil.copyfile(P/n,V/n)
  shutil.copytree(P/'src',V/'src')
  with (V/'build.gradle').open('a') as f:f.write("\nandroid { lint { checkOnly += ['NewApi']; abortOnError = true; xmlReport = true; xmlOutput = file('lint-result.xml') } }\n")
  rc,h=run(V,'lintRelease',env);xml=V/'lint-result.xml';issues=E.parse(xml).getroot().findall('issue');ok=rc==0 and not issues;rec['lint']={'pass':ok,'log_sha256':h,'xml_sha256':sha(xml),'issues':len(issues)};save();need(ok,'NewApi lint report');need(all(sha(Path(n))==v for n,v in protected.items()) and sha(T/reg)==sha(V/reg)==r['register'],'protected originals');rec['status']='P4_QA01_PASS';save();print('P4_QA01_PASS; ORIGINALS VERIFIED; NO APK BAKE',flush=True)
 except BaseException as e:
  rec['reason']=str(e);save();print('P4_QA01 HOLD:',e,flush=True);raise SystemExit(1)
if __name__=='__main__':main()
