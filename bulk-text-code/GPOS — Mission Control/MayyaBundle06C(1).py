from pathlib import Path
import hashlib, json, os, re, shutil, subprocess, tempfile, zipfile
L=Path.home()/'GPOS/LilBaker'; Q=L/'ComposeAndroidStock03_yKnFHA'
P=L/'Bundle06B_1cC25Q'; S=list(L.glob('DoorbellStock_v01_*'))
PIN='9ac957da1c2b5062b0247c4afdaf732365b40290a8d84d9f07c7d5ff81de2244'
def sha(p):
    with p.open('rb') as f: return hashlib.file_digest(f,'sha256').hexdigest()
assert len(S)==1 and S[0].is_dir(),'HOLD stock selection'
S=S[0]; G=S/'gradle-8.10.2/bin/gradle'
subprocess.run(['sha256sum','-c','admitted.sha256'],cwd=Q,check=True)
reg=Q/'gradle/verification-metadata.xml'; pinreg=sha(reg)
r=json.loads((P/'receipt.json').read_text()); a=(P/r['aab']).resolve()
assert a.is_relative_to(P.resolve()) and r['result']=='PASS' and r['sha256']==sha(a)==PIN
assert sha(P/'bake.log')==r['log_sha256'] and sha(P/'gradle/verification-metadata.xml')==r['register_sha256']==pinreg
D=Path(tempfile.mkdtemp(prefix='Bundle06C_',dir=L)); print('LAB='+str(D),flush=True)
(D/'gradle').mkdir(); shutil.copyfile(reg,D/'gradle/verification-metadata.xml')
(D/'settings.gradle').write_text("rootProject.name = 'GPOSBundle06C'\n")
(D/'gradle.properties').write_text('org.gradle.jvmargs=-Xmx768m\norg.gradle.daemon=false\norg.gradle.workers.max=1\n')
(D/'build.gradle').write_text('''buildscript {
 repositories { google(); mavenCentral() }
 dependencies { classpath 'com.android.tools.build:gradle:8.7.3' }
}
tasks.register('exportBundleClasspath') {
 doLast {
  def cfg = buildscript.configurations.classpath
  def matches = cfg.resolvedConfiguration.resolvedArtifacts.findAll { it.moduleVersion.id.group == 'com.android.tools.build' && it.name == 'bundletool' }
  assert matches.size() == 1 && matches[0].moduleVersion.id.version == '1.17.1'
  file('classpath.txt').text = cfg.asPath
 }
}
''')
env=dict(os.environ,GRADLE_USER_HOME=str(S/'gradle-home'))
with (D/'resolve.log').open('w') as f:
    rc=subprocess.run(['sh',str(G),'--offline','--dependency-verification=strict','--no-daemon','--max-workers=1','-Dorg.gradle.native=false','--console=plain','exportBundleClasspath'],cwd=D,env=env,stdout=f,stderr=subprocess.STDOUT).returncode
if rc: print('\n'.join((D/'resolve.log').read_text().splitlines()[-15:])); raise SystemExit('HOLD classpath')
cp=(D/'classpath.txt').read_text().strip(); assert cp
m=D/'mutant.aab'
with zipfile.ZipFile(a) as src, zipfile.ZipFile(m,'x') as dst:
    assert src.testzip() is None and 'BundleConfig.pb' in src.namelist()
    for info in src.infolist():
        if info.filename!='BundleConfig.pb': dst.writestr(info,src.read(info))
with zipfile.ZipFile(a) as src, zipfile.ZipFile(m) as dst:
    assert dst.testzip() is None and set(dst.namelist())==set(src.namelist())-{'BundleConfig.pb'}
    assert all(src.read(n)==dst.read(n) for n in dst.namelist())
results={}
for name,path in [('good',a),('mutant',m)]:
    p=subprocess.run(['java','-Xmx512m','-cp',cp,'com.android.tools.build.bundletool.BundleToolMain','validate','--bundle='+str(path)],cwd=D,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,timeout=120)
    log=D/(name+'.log'); log.write_text(p.stdout)
    if name=='good': ok=p.returncode==0 and 'App Bundle information' in p.stdout and 'Feature module: base' in p.stdout
    else: ok=p.returncode!=0 and 'BundleConfig.pb' in p.stdout and bool(re.search(r'missing|not found|must contain|does not contain|required|no bundleconfig',p.stdout,re.I)) and not re.search(r'NoClassDefFoundError|ClassNotFoundException|OutOfMemoryError|UnsupportedClassVersionError',p.stdout)
    results[name]={'exit':p.returncode,'accepted':ok,'log_sha256':sha(log),'aab_sha256':sha(path)}
    print(name.upper()+(' PASS' if ok else ' HOLD'),flush=True)
    if not ok: print('\n'.join(p.stdout.splitlines()[-12:])); break
unchanged=sha(a)==PIN and sha(reg)==sha(D/'gradle/verification-metadata.xml')==pinreg
passed=unchanged and len(results)==2 and all(v['accepted'] for v in results.values())
(D/'receipt.json').write_text(json.dumps({'project':'Lil Baker / Donkey Test #1','version':'06C','claim':'Bundletool 1.17.1 validation detects missing BundleConfig.pb','result':'PASS' if passed else 'HOLD','original_unchanged':unchanged,'evidence':results,'owner_gate':'no signing/install/release'},indent=2)+'\n')
assert passed,'HOLD inspect retained logs'
print('GPOS_06C_BUNDLETOOL_INSTRUMENT_PASS')
print('LAB='+str(D))
