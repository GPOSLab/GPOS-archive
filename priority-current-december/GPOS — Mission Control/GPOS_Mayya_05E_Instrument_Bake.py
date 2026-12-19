#!/usr/bin/env python3
"""GPOS Mayya 05E: unsigned self-instrumenting specimen, no install or signing."""
from pathlib import Path
import hashlib, json, os, shutil, subprocess, tempfile, zipfile, struct, re
PACKAGE='com.gpos.mayya.instrument05e.lab01'
GRADLE="buildscript {\n    repositories { google(); mavenCentral() }\n    dependencies { classpath 'com.android.tools.build:gradle:8.7.3' }\n}\napply plugin: 'com.android.application'\nrepositories {\n    google { content { includeGroupByRegex('androidx[.].*'); includeGroupByRegex('com[.]android[.].*'); includeGroup('com.android'); includeGroup('com.google.android.material') } }\n    mavenCentral { content { excludeGroupByRegex('androidx[.].*'); excludeGroupByRegex('com[.]android[.].*'); excludeGroup('com.android'); excludeGroup('com.google.android.material') } }\n}\nandroid {\n    namespace 'com.gpos.mayya.instrument05e.lab01'\n    compileSdk 35\n    defaultConfig {\n        applicationId 'com.gpos.mayya.instrument05e.lab01'\n        minSdk 29\n        targetSdk 35\n        versionCode 1\n        versionName '0.1'\n    }\n    compileOptions {\n        sourceCompatibility JavaVersion.VERSION_1_8\n        targetCompatibility JavaVersion.VERSION_1_8\n    }\n    buildTypes { release { minifyEnabled false; signingConfig null } }\n}"
MANIFEST='<manifest xmlns:android="http://schemas.android.com/apk/res/android">\n    <application android:label="GPOS Mayya Instrumentation Lab" android:allowBackup="false" android:usesCleartextTraffic="false" />\n    <instrumentation android:name="com.gpos.mayya.instrument05e.lab01.MayyaProbe" android:targetPackage="com.gpos.mayya.instrument05e.lab01" android:label="GPOS Mayya Probe" />\n</manifest>\n'
JAVA='package com.gpos.mayya.instrument05e.lab01;\nimport android.app.Activity;\nimport android.app.Instrumentation;\nimport android.os.Bundle;\nimport android.os.Build;\npublic final class MayyaProbe extends Instrumentation {\n    private String mode;\n    @Override public void onCreate(Bundle args) {\n        super.onCreate(args);\n        mode = args == null ? null : args.getString("mode");\n        start();\n    }\n    static int calculate(int a, int b, boolean mutant) {\n        return a + b + (mutant ? 1 : 0);\n    }\n    @Override public void onStart() {\n        Bundle r = new Bundle();\n        r.putString("mode", mode == null ? "missing" : mode);\n        try {\n            String pkg = getTargetContext().getPackageName();\n            r.putString("target", pkg);\n            r.putInt("sdk", Build.VERSION.SDK_INT);\n            if (!"com.gpos.mayya.instrument05e.lab01".equals(pkg) || Build.VERSION.SDK_INT != 29 || !("good".equals(mode) || "mutant".equals(mode))) {\n                r.putString("verdict", "HOLD_SCOPE");\n                finish(Activity.RESULT_CANCELED, r);\n                return;\n            }\n            int actual = calculate(7, 6, "mutant".equals(mode));\n            r.putInt("expected", 13);\n            r.putInt("actual", actual);\n            boolean ok = actual == 13;\n            r.putString("verdict", ok ? "PASS" : "ASSERTION_FAIL");\n            finish(ok ? Activity.RESULT_OK : Activity.RESULT_CANCELED, r);\n        } catch (RuntimeException e) {\n            r.putString("verdict", "HOLD_EXCEPTION");\n            r.putString("exception_class", e.getClass().getName());\n            finish(Activity.RESULT_CANCELED, r);\n        }\n    }\n}\n'
def require(ok, why):
    if not ok: raise RuntimeError("HOLD: " + why)
def sha(p):
    with p.open('rb') as f: return hashlib.file_digest(f, 'sha256').hexdigest()
def run(args, **kw):
    return subprocess.run(args, check=True, **kw)
def main():
    os.umask(0o077)
    L=Path.home()/'GPOS/LilBaker'
    Q=L/'ComposeAndroidStock03_yKnFHA'
    S=list(L.glob('DoorbellStock_v01_*'))
    require(len(S)==1, 'unique Gradle stock required')
    S=S[0]
    G=S/'gradle-8.10.2/bin/gradle'
    SDK=L/'DoorbellSDK_FIX03_r65g5u84/sdk'
    AAPT=shutil.which('aapt2')
    require(G.is_file() and (SDK/'platforms/android-35/android.jar').is_file() and AAPT, 'existing equipment missing')
    require(sha(S/'gradle-bin.zip')=='31c55713e40233a8303827ceb42ca48a47267a0ad4bab9177123121e71524c26','Gradle archive fingerprint')
    run(['sha256sum','-c','admitted.sha256'],cwd=Q,stdout=subprocess.DEVNULL)
    M=Q/'gradle/verification-metadata.xml'; pin=sha(M)
    D=Path(tempfile.mkdtemp(prefix='MayyaInstrument05E_',dir=L))
    print('LAB='+str(D),flush=True)
    (D/'gradle').mkdir()
    shutil.copyfile(M,D/'gradle/verification-metadata.xml')
    src=D/'src/main/java'/Path(*PACKAGE.split('.')); src.mkdir(parents=True)
    (src/'MayyaProbe.java').write_text(JAVA)
    (D/'src/main/AndroidManifest.xml').write_text(MANIFEST)
    (D/'settings.gradle').write_text("rootProject.name = 'GPOSMayyaInstrument05E'\n")
    (D/'gradle.properties').write_text('org.gradle.jvmargs=-Xmx768m -Dfile.encoding=UTF-8\norg.gradle.daemon=false\norg.gradle.workers.max=1\nandroid.useAndroidX=true\nandroid.aapt2FromMavenOverride='+AAPT+'\n')
    (D/'build.gradle').write_text(GRADLE+'\n')
    env=dict(os.environ,GRADLE_USER_HOME=str(S/'gradle-home'),ANDROID_HOME=str(SDK),ANDROID_SDK_ROOT=str(SDK))
    log=D/'bake.log'
    with log.open('w') as f:
        rc=subprocess.run(['sh',str(G),'--offline','--dependency-verification=strict','--no-daemon','--max-workers=1','-Dorg.gradle.native=false','--console=plain','assembleRelease'],cwd=D,env=env,stdout=f,stderr=subprocess.STDOUT).returncode
    if rc!=0:
        print('\n'.join(log.read_text(errors='replace').splitlines()[-25:]))
        raise RuntimeError('HOLD: Gradle failed; preserve log')
    a=list((D/'build/outputs/apk/release').glob('*-unsigned.apk'))
    require(len(a)==1,'unique unsigned APK'); A=a[0]
    with zipfile.ZipFile(A) as z:
        names=z.namelist()
        require(z.testzip() is None and len(names)==len(set(names)), 'APK ZIP integrity')
        require({'classes.dex','AndroidManifest.xml'}<=set(names),'manifest and DEX')
        require(('L'+PACKAGE.replace('.','/')+'/MayyaProbe;').encode() in z.read('classes.dex'),'probe descriptor')
        require(not any(n.startswith('lib/') for n in names),'unexpected native libs')
        require(not any(n.upper().startswith('META-INF/') and n.upper().endswith(('.SF','.RSA','.DSA','.EC')) for n in names),'unexpected v1 signer')
        with A.open('rb') as raw:
            if z.start_dir>=16:
                raw.seek(z.start_dir-16)
                require(raw.read(16)!=b'APK Sig Block 42','unexpected APK signing block')
    def dump(kind,*extra):
        t=run([AAPT,'dump',kind,str(A),*extra],capture_output=True,text=True).stdout
        (D/(kind+'.txt')).write_text(t); return t
    bad=dump('badging'); tree=dump('xmltree','--file','AndroidManifest.xml'); perms=dump('permissions')
    require("package: name='"+PACKAGE+"'" in bad and "sdkVersion:'29'" in bad,'package/API badging')
    require('E: instrumentation' in tree and PACKAGE+'.MayyaProbe' in tree and any('targetPackage' in ln and PACKAGE in ln for ln in tree.splitlines()),'self-target instrumentation manifest')
    require(not re.search(r'\buses-permission',tree) and not re.search(r'\buses-permission',perms),'unexpected permissions')
    require(sha(M)==pin==sha(D/'gradle/verification-metadata.xml'),'register unchanged')
    receipt={'result':'UNSIGNED_BAKE_PASS','package':PACKAGE,'apk':str(A),'apk_sha256':sha(A),'apk_bytes':A.stat().st_size,'source_sha256':sha(src/'MayyaProbe.java'),'manifest_sha256':sha(D/'src/main/AndroidManifest.xml'),'register_sha256':pin,'log_sha256':sha(log),'runtime':'NOT_RUN','signing':'NOT_RUN','install':'NOT_RUN'}
    (D/'receipt.json').write_text(json.dumps(receipt,indent=2)+'\n')
    print('APK='+str(A));print('SHA256='+receipt['apk_sha256']);print('BYTES='+str(receipt['apk_bytes']));print('GPOS_MAYYA_05E_UNSIGNED_BAKE_PASS')
if __name__=='__main__': main()
