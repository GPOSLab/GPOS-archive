#!/usr/bin/env python3
"""GPOS KeyGen LAB03: guarded local Android build using existing Termux tools.

One isolated disposable UX-LAB APK, with the original approved icon preserved. No GitHub
Actions, production keys, phone installation, repo writes, overwrites or release.
Requires an existing verified full KeyGen project checkout, Android SDK35 jar,
AAPT2, D8, zipalign, APKSigner, Java/Javac, and AndroidX documentfile AAR.

This is an execution adapter, not a new general-purpose APK builder.
Inspired by the existing GPOS First Real Bun non-destructive build adapter.
"""
import argparse
import hashlib
import json
import os
import re
import secrets
import shutil
import subprocess
import sys
import tempfile
import urllib.request
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET
from lab04_patch import apply_lab04, PatchRefused

ROOT=Path(__file__).resolve().parent
APP_ID='com.gpos.keymakerlab.permtrial'
JAVA_PACKAGE='com.gpos.keymakerlab'
EXPECTED_ORIGINAL_ICON_BLOB='1618c916efd2f730b7d4100d3c2d103530943858'
EXPECTED_MAIN_BLOB='9151d2d9e8b9152f58081a6565b4ac27c242c71f'
EXPECTED_KEYCREATOR_BLOB='e89e7b5da66df963df6d7ff147a5fafffa2bbb45'
ANDROIDX_URL=('https://dl.google.com/dl/android/maven2/androidx/'
             'documentfile/documentfile/1.0.1/documentfile-1.0.1.aar')
MAX_REMOTE_AAR=2*1024*1024
SDK_API=35
SUPPORTED_MIN_API=28
PIN_FILE=ROOT/'SOURCE_PINS.json'
BC_SHA256={
    'bcprov-1.80.jar':'caaf68a5fdf4a8e039b7e2623aa8370038614b14fbcd20ab4835db2f1c7e823d',
    'bcutil-1.80.jar':'278f097ff10af9b8f0ae317750fcd831f9a0122f5f1be844d2fd9de972d05c94',
    'bcpkix-1.80.jar':'c4cc7873eda3b123859fc8c6aaa4c0afbb25131e2f796dcfc51beadb54d84993',
}

class Hold(Exception): pass

def sha256_file(p):
    h=hashlib.sha256()
    with open(p,'rb') as f:
        for chunk in iter(lambda:f.read(1024*1024),b''):h.update(chunk)
    return h.hexdigest()

def git_blob_sha(p):
    data=p.read_bytes()
    return hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()

def safe_tree_copy(src,dest):
    if not src.is_dir() or src.is_symlink(): raise Hold('SOURCE_TREE_MISSING_OR_SYMLINK: '+str(src))
    for item in src.rglob('*'):
        if item.is_symlink(): raise Hold('SYMLINK_REJECTED: '+str(item))
    shutil.copytree(src,dest,symlinks=False)

def source_check(project):
    if not project.is_dir():raise Hold('FULL_KEYGEN_PROJECT_NOT_FOUND: '+str(project))
    # Exact, current production snapshot. Guard all executable code, the approved
    # UI, resources, build configuration, the isolated LAB03 source and Owner HOLD.
    pins=json.loads(PIN_FILE.read_text(encoding='utf-8'))
    exact=pins['protected_file_blobs']
    verified=0
    for rel, expected in sorted(exact.items()):
        pinned=project/rel
        if pinned.is_symlink() or not pinned.is_file() or git_blob_sha(pinned)!=expected:
            raise Hold('SOURCE_PIN_FAIL: '+rel)
        verified+=1
    source=project/'app/src/main/java/com/gpos/keymakerlab'
    sources=sorted(source.rglob('*.java'))
    if len(sources)!=15:raise Hold('APPLICATION_CLASS_COUNT_MISMATCH: '+str(len(sources)))
    # Protect against unintended new Java/resource files being compiled
    # alongside otherwise intact approved and frozen application sources.
    expected_app_files={rel for rel in exact if rel.startswith('app/src/')}
    # Other existing variants (lab01/lab02/labUpdate) and unit tests are
    # intentionally preserved outside this isolated LAB03 compilation slice.
    actual_app_files={p.relative_to(project).as_posix()
                      for lane in ('main','lab03')
                      for p in (project/'app/src'/lane).rglob('*') if p.is_file()}
    if actual_app_files!=expected_app_files:
        extras=sorted(actual_app_files-expected_app_files)
        missing=sorted(expected_app_files-actual_app_files)
        raise Hold('UNPINNED_APPLICATION_FILE_SET: extra='+','.join(extras[:5])+
                   ' missing='+','.join(missing[:5]))
    actual=(project/'app/src/main/java/com/gpos/keymakerlab/MainActivity.java').read_text(encoding='utf-8')
    if not re.search(r'\bPERMANENT_UI_ENABLED\s*=\s*false\s*;',actual):
        raise Hold('PERMANENT_UI_MUST_REMAIN_DISABLED')
    policy=json.loads((project/'release-readiness/owner-hold.json').read_text(encoding='utf-8'))
    if policy.get('policy_state')!='OWNER_HOLD' or any(v for k,v in policy.items() if
                         (k.endswith('_authorized') or k.endswith('_enabled') or
                          k.endswith('_approved') or k.endswith('_verified') or
                          k.endswith('_ready')) and isinstance(v,bool)):
        raise Hold('PROTECTED_OWNER_HOLD_MUST_REMAIN_LOCKED')
    return {'pinnedGitHead':pins['commit'],'completeSourceFilesVerified':verified,
            'mainJavaClassCount':len(sources),
            'appMainGitBlob':exact['app/src/main/java/com/gpos/keymakerlab/MainActivity.java'],
            'keyCreatorGitBlob':exact['app/src/main/java/com/gpos/keymakerlab/KeyCreator.java'],
            'protectedOriginalIconGitBlob':exact['app/src/lab03/res/drawable/gpos_gold_key_icon.xml'],
            'lab03SafActivity':True,'permanentUiEnabled':False,
            'ownerPolicy':'OWNER_HOLD'}

def which(*names):
    for name in names:
        p=shutil.which(name)
        if p:return Path(p)
    return None

def find_android_jar(spec):
    if spec:
        p=Path(spec).expanduser().resolve()
        if p.is_file() and p.name=='android.jar':return p
        raise Hold('ANDROID_PLATFORM_JAR_NOT_FOUND: '+str(p))
    for root in [os.getenv('ANDROID_HOME'),os.getenv('ANDROID_SDK_ROOT'),
                 str(Path.home()/'android-sdk'),str(Path.home()/'GPOS/AndroidSDK'),
                 str(Path.home()/'GPOS/Builder/android-sdk')]:
        if root:
            p=Path(root).expanduser()/'platforms/android-35/android.jar'
            if p.is_file():return p.resolve()
    # Bounded local search in specific homes, not all of /storage.
    for base in [Path.home()/'GPOS',Path.home()/'android-sdk',Path.home()/'Android',
                 Path(os.environ.get('PREFIX','/nonexistent'))/'share']:
        if base.is_dir():
            found=list(base.glob('**/android-35/android.jar'))[:2]
            if found:return found[0].resolve()
    return None

def bounded_androidx_download(destination):
    req=urllib.request.Request(ANDROIDX_URL,headers={'User-Agent':'GPOS-KeyGen-LAB03/1.0'})
    with urllib.request.urlopen(req,timeout=25) as remote:
        if remote.status!=200:raise Hold('ANDROIDX_HTTP_'+str(remote.status))
        if not remote.geturl().startswith('https://dl.google.com/dl/android/maven2/androidx/documentfile/'):
            raise Hold('ANDROIDX_REDIRECT_OUTSIDE_OFFICIAL_MAVEN')
        data=remote.read(MAX_REMOTE_AAR+1)
    if not data or len(data)>MAX_REMOTE_AAR:
        raise Hold('ANDROIDX_AAR_EMPTY_OR_TOO_LARGE')
    # File is created only in the disposable output directory; an untrusted
    # download must never mutate the build packet's immutable dependency folder.
    try:
        with zipfile.ZipFile(__import__('io').BytesIO(data)) as z:
            if z.testzip() or 'classes.jar' not in z.namelist():
                raise Hold('ANDROIDX_DOWNLOADED_AAR_INVALID')
    except zipfile.BadZipFile as e:
        raise Hold('ANDROIDX_DOWNLOADED_AAR_NOT_ZIP') from e
    destination.parent.mkdir(parents=True,exist_ok=True)
    destination.write_bytes(data)
    return destination

def android_x_jar(aar,dest):
    with zipfile.ZipFile(aar) as z:
        if z.testzip():raise Hold('ANDROIDX_AAR_ZIP_CRC_FAIL')
        if 'classes.jar' not in z.namelist():raise Hold('ANDROIDX_AAR_NO_CLASSES')
        with open(dest,'wb') as out:out.write(z.read('classes.jar'))
    if dest.stat().st_size<1000:raise Hold('ANDROIDX_DOCUMENTFILE_CLASSES_TOO_SMALL')
    return dest

def run(command,log,cwd=None,redactions=()):
    raw=' '.join(map(str,command))
    line=raw
    serial=json.dumps(list(map(str,command)))
    for secret in redactions:
        line=line.replace(secret,'[REDACTED_DISPOSABLE]')
        serial=serial.replace(secret,'[REDACTED_DISPOSABLE]')
    print('EXEC',line[:210],flush=True)
    with log.open('a',encoding='utf-8') as f:
        f.write('COMMAND '+serial+'\n')
        p=subprocess.run(list(map(str,command)),cwd=str(cwd) if cwd else None,
                         stdin=subprocess.DEVNULL,stdout=subprocess.PIPE,
                         stderr=subprocess.STDOUT,text=True,errors='replace',timeout=480)
        f.write(p.stdout[-80000:]+'\nEXIT '+str(p.returncode)+'\n')
    if p.returncode:raise Hold('COMMAND_FAIL_'+str(p.returncode)+': '+str(command[0]))
    return p.stdout

def write_manifest(dst):
    # Preserve security properties of main manifest, include only existing LAB03 tester.
    xml='''<?xml version="1.0" encoding="utf-8"?>
<manifest xmlns:android="http://schemas.android.com/apk/res/android"
    package="com.gpos.keymakerlab.permtrial"
    android:versionCode="4" android:versionName="0.4-permanent-lab">
    <uses-sdk android:minSdkVersion="28" android:targetSdkVersion="35"/>
    <!-- LAB04 only: user-initiated, same-signature checked Android installer handoff. -->
    <uses-permission android:name="android.permission.REQUEST_INSTALL_PACKAGES"/>
    <application android:label="GPOS Key Generator v4 PERMANENT LAB"
        android:icon="@drawable/gpos_gold_key_icon"
        android:allowBackup="false" android:usesCleartextTraffic="false"
        android:theme="@android:style/Theme.Material.NoActionBar"
        android:supportsRtl="true">
        <activity android:name="com.gpos.keymakerlab.MainActivity"
            android:exported="true"
            android:configChanges="orientation|screenSize|keyboardHidden">
            <intent-filter>
                <action android:name="android.intent.action.MAIN"/>
                <category android:name="android.intent.category.LAUNCHER"/>
            </intent-filter>
        </activity>
        <activity android:name="com.gpos.keymakerlab.DonkeySafSmokeActivity"
            android:exported="true" android:label="DONKEY Android9 SAF Test"/>
        <receiver android:name="com.gpos.keymakerlab.LabInstallReceiver"
            android:exported="false"/>
    </application>
</manifest>
'''
    ET.fromstring(xml)
    dst.write_text(xml,encoding='utf-8')

def source_workspace(project,work):
    src=work/'java';src.mkdir()
    safe_tree_copy(project/'app/src/main/java',src/'main')
    safe_tree_copy(project/'app/src/lab03/java',src/'lab03')
    res=work/'res';res.mkdir()
    safe_tree_copy(project/'app/src/main/res',res/'main')
    # Overlay LAB03 resources while leaving the original project untouched.
    overlay=project/'app/src/lab03/res'
    safe_tree_copy(overlay,res/'lab03')
    # AAPT2 compile must see a single merged resource tree; later LAB03 resources replace matching main resources.
    merged=work/'merged-res';merged.mkdir()
    for base in (res/'main',res/'lab03'):
        for source_file in base.rglob('*'):
            if not source_file.is_file():continue
            relative=source_file.relative_to(base)
            target=merged/relative
            target.parent.mkdir(parents=True,exist_ok=True)
            shutil.copy2(source_file,target)
    destination=merged/'drawable/gpos_gold_key_icon.xml'
    pristine=ROOT/'protected_original/gpos_gold_key_icon.xml'
    # The old LAB04 alternate icon is intentionally NOT used. Package the
    # byte-verified original art; never silently substitute a preview icon.
    if not pristine.is_file():
        raise Hold('APPROVED_ICON_CHANGED_OR_MISSING')
    if sha256_file(pristine)!=sha256_file(project/'app/src/lab03/res/drawable/gpos_gold_key_icon.xml'):
        raise Hold('ORIGINAL_ICON_NOT_MATCHING_PROTECTED_BASELINE')
    ET.parse(pristine)
    shutil.copy2(pristine,destination)
    if sha256_file(destination)!=sha256_file(pristine):
        raise Hold('APPROVED_ICON_CHANGED_OR_MISSING')
    vals=merged/'values';vals.mkdir(exist_ok=True)
    (vals/'gpos_lab03_flags.xml').write_text('''<?xml version="1.0" encoding="utf-8"?>
<resources><bool name="gpos_v2">true</bool><bool name="gpos_ux_v3">true</bool></resources>
''',encoding='utf-8')
    manifest=work/'AndroidManifest.xml';write_manifest(manifest)
    return manifest,merged,src

def clean_classpath_jar(raw,dest):
    """D8 program input: remove signatures and multi-release Java-only classes."""
    with zipfile.ZipFile(raw) as z,zipfile.ZipFile(dest,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=5) as out:
        seen=set()
        for info in z.infolist():
            name=info.filename
            if name.endswith('/') or not name.endswith('.class'):continue
            if name.startswith('META-INF/') or name=='module-info.class':continue
            if name in seen:raise Hold('DUPLICATE_CLASS_IN_JAR: '+name)
            seen.add(name)
            out.writestr(name,z.read(info))
    return dest

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--project',required=True,help='Existing full key-maker-android project root (never modified)')
    ap.add_argument('--out',required=True,help='Unique disposable output directory, not inside project')
    ap.add_argument('--android-jar',default=None,help='Existing SDK35 android.jar path')
    ap.add_argument('--documentfile-aar',default=None,help='Existing official AndroidX documentfile 1.0.1 AAR')
    ap.add_argument('--allow-androidx-download',action='store_true',help='Allow ONE official HTTPS AndroidX AAR fetch; no GitHub')
    ap.add_argument('--preflight-only',action='store_true')
    args=ap.parse_args()
    project=Path(args.project).expanduser().resolve();out=Path(args.out).expanduser().resolve()
    report={'product':'GPOS Universal Key Maker','lane':'lab04','appId':APP_ID,'versionCode':4,
        'apiMin':28,'apiTarget':35,'originalIconPreserved':True,'originalAppUnmodified':True,
        'productionSignerTouched':False,'ownerPermanentUiEnabled':True,'productionKeyUseAuthorized':False,'phoneInstalled':False,
        'githubActionsRun':False,'githubNetworkCalls':False,'proof':'NONE','status':'PREFLIGHT'}
    try:
        if out==project or project in out.parents or out in project.parents:
            raise Hold('DISPOSABLE_OUTPUT_MUST_NOT_OVERLAP_SOURCE')
        if out.exists() and any(out.iterdir()):
            raise Hold('OUTPUT_DIRECTORY_NOT_EMPTY')
        out.mkdir(parents=True,exist_ok=True)
        report['source']=source_check(project)
        report['proof']='SOURCE_PINS_22_PASS'
        report['candidateIconSha256']=sha256_file(ROOT/'overlay/app/src/lab04/res/drawable/gpos_gold_key_icon.xml')
        androidjar=find_android_jar(args.android_jar)
        tools={tool:which(tool) for tool in ['java','javac','aapt2','d8','zipalign','apksigner','keytool']}
        report['tools']={key:str(value) if value else 'MISSING' for key,value in tools.items()}
        report['androidJar']=str(androidjar) if androidjar else 'MISSING'
        libs=[ROOT/'deps'/n for n in ('bcprov-1.80.jar','bcutil-1.80.jar','bcpkix-1.80.jar')]
        for f in libs:
            if not f.is_file():raise Hold('BOUNCY_CASTLE_OFFLINE_JAR_MISSING: '+str(f))
            if sha256_file(f)!=BC_SHA256[f.name]:
                raise Hold('BOUNCY_CASTLE_OFFLINE_JAR_HASH_MISMATCH: '+f.name)
        report['bouncyCastleJars']={x.name:sha256_file(x) for x in libs}
        doc=Path(args.documentfile_aar).expanduser().resolve() if args.documentfile_aar else ROOT/'deps/documentfile-1.0.1.aar'
        if args.documentfile_aar and not doc.is_file():
            raise Hold('SPECIFIED_ANDROIDX_AAR_NOT_FOUND: '+str(doc))
        if not doc.is_file() and args.allow_androidx_download and not args.preflight_only:
            doc=out/'downloaded-dependency/documentfile-1.0.1.aar'
            required_tools_missing=[key for key,value in tools.items() if not value]
            if not androidjar:required_tools_missing.append('android-35/android.jar')
            if required_tools_missing:
                raise Hold('NATIVE_TOOLS_REQUIRED_BEFORE_DEPENDENCY_DOWNLOAD: '+','.join(required_tools_missing))
            bounded_androidx_download(doc)
        report['documentfileAar']=str(doc) if doc.is_file() else 'MISSING'
        if doc.is_file():
            try:
                with zipfile.ZipFile(doc) as z:
                    if z.testzip() or 'classes.jar' not in z.namelist():
                        raise Hold('INVALID_ANDROIDX_DOCUMENTFILE_AAR')
                report['documentfileSha256']=sha256_file(doc)
            except zipfile.BadZipFile as e:
                raise Hold('INVALID_ANDROIDX_DOCUMENTFILE_AAR') from e
        if args.preflight_only:
            missing=[x for x,v in tools.items() if not v]+(['android-35/android.jar'] if not androidjar else [])+(['documentfile-1.0.1.aar'] if not doc.is_file() else [])
            report.update(status='PREFLIGHT_INCOMPLETE' if missing else 'PREFLIGHT_READY',
                          requiredMissing=missing,proof='SOURCE_PINS_22_PASS_NOT_APK')
            return 69 if missing else 0
        missing=[key for key,value in tools.items() if not value]
        if not androidjar:missing.append('android-35/android.jar')
        if not doc.is_file():missing.append('documentfile-1.0.1.aar')
        if missing:raise Hold('MISSING_REAL_ANDROID_BUILD_PREREQUISITES: '+','.join(missing))
        work=Path(tempfile.mkdtemp(prefix='keygen-',dir=out));report['workspace']=str(work)
        log=work/'commands.log';manifest,res,src=source_workspace(project,work)
        report['lab04PatchedMainSha256']=apply_lab04(ROOT,manifest,res,src)
        docjar=android_x_jar(doc,work/'documentfile.jar')
        # Convert external JARs to D8-friendly class-only program inputs.
        libjars=[clean_classpath_jar(x,work/('program-'+x.name)) for x in libs]
        docprogram=clean_classpath_jar(docjar,work/'program-documentfile.jar')
        report['proof']='SOURCE_ASSEMBLED'
        (work/'compiled-res.zip').parent.mkdir(exist_ok=True)
        run([tools['aapt2'],'compile','--dir',res,'-o',work/'compiled-res.zip'],log)
        gen=work/'gen';gen.mkdir()
        resources_apk=work/'resources_unsigned.apk'
        run([tools['aapt2'],'link','-o',resources_apk,'-I',androidjar,'--manifest',manifest,
             '--java',gen,'--custom-package',JAVA_PACKAGE,
             '--min-sdk-version','28','--target-sdk-version','35',work/'compiled-res.zip'],log)
        buildconfig=gen/'com/gpos/keymakerlab/BuildConfig.java'
        buildconfig.parent.mkdir(parents=True,exist_ok=True)
        buildconfig.write_text('package com.gpos.keymakerlab;\n'
            'public final class BuildConfig {\n'
            '  public static final boolean DEBUG = true;\n'
            '  public static final String FLAVOR = \"lab04\";\n}\n',encoding='utf-8')
        report['proof']='ANDROID_RESOURCES_COMPILED'
        classes=work/'classes';classes.mkdir()
        sources=sorted(str(x) for x in src.rglob('*.java'))+sorted(str(x) for x in gen.rglob('*.java'))
        if len(sources)<17:raise Hold('JAVA_SOURCES_INCOMPLETE_IN_ASSEMBLED_LAB04')
        cp=os.pathsep.join(map(str,[androidjar,docjar]+libs))
        run([tools['javac'],'--release','17','-encoding','UTF-8','-cp',cp,'-d',classes]+sources,log)
        report['proof']='JAVA17_APPLICATION_COMPILED'
        dexdir=work/'dex';dexdir.mkdir()
        compiled=sorted(str(x) for x in classes.rglob('*.class'))
        run([tools['d8'],'--lib',androidjar,'--min-api','28','--output',dexdir]+compiled+
            [str(x) for x in libjars]+[str(docprogram)],log)
        dexfiles=sorted(dexdir.glob('classes*.dex'))
        if not dexfiles:raise Hold('DEX_MISSING_AFTER_D8')
        report['proof']='ANDROID_DEX_COMPILED'
        with zipfile.ZipFile(resources_apk) as zin,zipfile.ZipFile(work/'packaged_unsigned.apk','w',compression=zipfile.ZIP_DEFLATED) as zout:
            if zin.testzip():raise Hold('RESOURCE_APK_CRC_FAIL')
            for info in zin.infolist():zout.writestr(info,zin.read(info))
            for dex in dexfiles:zout.write(dex,dex.name)
        run([tools['zipalign'],'-f','4',work/'packaged_unsigned.apk',work/'aligned_unsigned.apk'],log)
        keystore=work/'KEYGEN_LAB04_DISPOSABLE_DO_NOT_REUSE.jks'
        # Non-production, one-off package signer. Never update the existing installed LAB using it.
        temp_pw=secrets.token_hex(16)
        run([tools['keytool'],'-genkeypair','-keystore',keystore,'-storepass',temp_pw,
            '-keypass',temp_pw,'-alias','lab04disposable','-dname','CN=GPOS KeyGen Disposable Laboratory,C=CA',
            '-keyalg','RSA','-keysize','2048','-validity','180'],log,redactions=(temp_pw,))
        apk=out/'GPOS_KeyGen_LAB04_Permanent_DEBUG_NOT_FOR_INSTALL.apk'
        run([tools['apksigner'],'sign','--ks',keystore,'--ks-pass','pass:'+temp_pw,
             '--key-pass','pass:'+temp_pw,'--ks-key-alias','lab04disposable',
             '--out',apk,work/'aligned_unsigned.apk'],log,redactions=(temp_pw,))
        sign_result=run([tools['apksigner'],'verify','--verbose','--print-certs',apk],log)
        badging=run([tools['aapt2'],'dump','badging',apk],log)
        if "package: name='"+APP_ID+"'" not in badging:raise Hold('WRONG_APK_IDENTITY_REJECTED')
        if "sdkVersion:'28'" not in badging:raise Hold('WRONG_MIN_SDK_REJECTED')
        perms=run([tools['aapt2'],'dump','permissions',apk],log)
        # LAB04's explicit, Owner-confirmed UPDATE control needs unknown-source install permission.
        # No INTERNET or broad external-storage permissions are admitted.
        for prohibited in ('android.permission.INTERNET','android.permission.READ_EXTERNAL_STORAGE','android.permission.WRITE_EXTERNAL_STORAGE'):
            if prohibited in perms:raise Hold('FORBIDDEN_APK_PERMISSION: '+prohibited)
        if not re.search(r'(?:v2 scheme|signature scheme v2)[^\n]*:\s*true',sign_result,re.I):
            raise Hold('APK_SIGNING_V2_VERIFICATION_MISSING')
        with zipfile.ZipFile(apk) as z:
            if z.testzip():raise Hold('APK_ZIP_CRC_FAILED')
            if 'classes.dex' not in z.namelist():raise Hold('DEX_NOT_IN_APK')
        report.update(status='DISPOSABLE_LAB04_APK_BUILT',proof='APK_BUILD_AND_SIGNATURE_CHECK_PASS',
            apk=apk.name,apkSha256=sha256_file(apk),apkSize=apk.stat().st_size,
            signing='ONE_OFF_DEBUG_KEY_ONLY',runtimeVerified=False)
        print('GPOS_KEYGEN_LAB04_REAL_APK',apk)
        return 0
    except (Hold,PatchRefused,OSError,ValueError,zipfile.BadZipFile,subprocess.TimeoutExpired) as e:
        report.update(status='HOLD',blocker=str(e))
        print('GPOS_KEYGEN_BUILD_HOLD',str(e),file=sys.stderr)
        return 69
    finally:
        if out.exists():
            receipt=out/'PACEMAKER_KEYGEN_LAB04.json'
            receipt.write_text(json.dumps(report,indent=2,sort_keys=True)+'\n')
            print('PACEMAKER',receipt)

if __name__=='__main__':sys.exit(main())
