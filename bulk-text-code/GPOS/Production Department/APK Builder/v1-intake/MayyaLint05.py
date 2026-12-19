from pathlib import Path
import hashlib,os,shutil,subprocess,tempfile,json
import xml.etree.ElementTree as E
L=Path.home()/'GPOS/LilBaker'
Q=L/'ComposeAndroidStock03_yKnFHA'
P=L/'NativeGradle04_9MZ5vf'
S=list(L.glob('DoorbellStock_v01_*'))
assert len(S)==1,'HOLD Gradle stock selection'
S=S[0]
subprocess.run(['sha256sum','-c','admitted.sha256'],cwd=Q,check=True)
def sha(p):
    with p.open('rb') as f: return hashlib.file_digest(f,'sha256').hexdigest()
A=P/'build/outputs/apk/release/GPOSNativeGradle04-release-unsigned.apk'
assert sha(A)=='cefc36121a9ac197aa7177dcfd161ebcdcc8a03be3497dc7b9e3a1c9c7e6a1c1'
assert sha(P/'gradle/verification-metadata.xml')==sha(Q/'gradle/verification-metadata.xml')
G=S/'gradle-8.10.2/bin/gradle'
SDK=L/'DoorbellSDK_FIX03_r65g5u84/sdk'
assert G.is_file() and (SDK/'platforms/android-35/android.jar').is_file()
D=Path(tempfile.mkdtemp(prefix='MayyaLint05_',dir=L))
print('LAB='+str(D),flush=True)
env=dict(os.environ,GRADLE_USER_HOME=str(S/'gradle-home'),ANDROID_HOME=str(SDK),ANDROID_SDK_ROOT=str(SDK))
results={}
for label in ('good','mutant'):
    d=D/label; d.mkdir(); (d/'gradle').mkdir()
    for n in ('settings.gradle','gradle.properties','build.gradle','gradle/verification-metadata.xml'):
        shutil.copyfile(P/n,d/n)
    shutil.copytree(P/'src',d/'src')
    with (d/'build.gradle').open('a') as f:
        f.write("\nandroid { lint { checkOnly += ['NewApi']; abortOnError = true; xmlReport = true; xmlOutput = file('lint-result.xml') } }\n")
    src=d/'src/main/java/com/gpos/native03/ApiProbe.java'
    call='w.setDecorFitsSystemWindows(false);'
    if label=='good': call='if (android.os.Build.VERSION.SDK_INT >= 30) '+call
    src.write_text('package com.gpos.native03;\npublic class ApiProbe {\n public void apply(android.view.Window w) {\n  '+call+'\n }\n}\n')
    log=d/'lint.log'; report=d/'lint-result.xml'
    with log.open('w') as f:
        rc=subprocess.run(['sh',str(G),'--offline','--dependency-verification=strict','--no-daemon','--max-workers=1','-Dorg.gradle.native=false','--console=plain','lintRelease'],cwd=d,env=env,stdout=f,stderr=subprocess.STDOUT).returncode
    try:
        root=E.parse(report).getroot(); issues=root.findall('issue')
        if label=='good': ok=root.tag=='issues' and rc==0 and not issues
        else:
            ok=root.tag=='issues' and rc==1 and len(issues)==1 and issues[0].get('id')=='NewApi' and issues[0].get('severity') in ('Error','Fatal') and 'setDecorFitsSystemWindows' in issues[0].get('message','') and any(x.get('file','').endswith('ApiProbe.java') for x in issues[0].findall('location'))
    except (OSError,E.ParseError): ok=False
    ok=ok and sha(d/'gradle/verification-metadata.xml')==sha(Q/'gradle/verification-metadata.xml')
    results[label]={'exit':rc,'accepted':ok,'log_sha256':sha(log),'xml_sha256':sha(report) if report.is_file() else None,'probe_sha256':sha(src)}
    print(label.upper()+(' LINT PASS' if ok else ' HOLD'),flush=True)
    if not ok:
        print('\n'.join(log.read_text().splitlines()[-20:]),flush=True); break
passed=len(results)==2 and all(x['accepted'] for x in results.values())
(D/'receipt.json').write_text(json.dumps({'project':'Lil Baker / Donkey Test #1','version':'MayyaLint05','claim':'detect unguarded API30 call on minSdk29','tool_env':'AGP 8.7.3 / Gradle 8.10.2 / Termux','method':'guarded and unguarded API call','result':'PASS' if passed else 'HOLD','defect_class':'NONE' if passed else 'UNCLASSIFIED','evidence':results,'retest':'inspect retained lint logs/XML','owner_gate':'no APK signing/install/release'},indent=2)+'\n')
assert passed,'HOLD Lint qualification'
print('GPOS_LINT_NEWAPI_INSTRUMENT_PASS')
print('LAB='+str(D))
