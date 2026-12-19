#!/usr/bin/env python3
"""GPOS / Donkey Laboratory: ONE disposable GPOSKEY1 -> official Android APK v2/v3 test.

READ BEFORE USE: No production/Owner signing keys; no phone installation; no network;
no GitHub; no production Keydrainer custody registration. This independently qualified
lab-only harness runs solely with fake passwords and synthetic key material. It
uses original byte-pinned GPOS source, the FIX02 bridge and local Android Build-Tools.
Run only after the Owner permits this exact local synthetic signing check.

Expected source tree (no protected source is modified):
 recovered_qualified/KeyCreator.java
 recovered_original/DonkeyEncryptedBackup.java
 GposKeygenEncryptedSignerPort.java
 GPOS_GPOSKEY1_JvmBridgeFixture.java
 deps/bcprov-1.80.jar, deps/bcpkix-1.80.jar, deps/bcutil-1.80.jar
"""
from __future__ import annotations
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import zipfile

# Pinned against existing GPOS FIX02 / Donkey receipts. DO NOT update silently.
PINS = {
    'recovered_qualified/KeyCreator.java': '57ffe870900005d4e63dd65ab7571296b99f667298dcd6a655460c7afbc7a1dd',
    'recovered_original/DonkeyEncryptedBackup.java': '349d877be738aa8a7796a38317ae5884682d3fc8b07fd5cad2f7894685eb7edc',
    'GposKeygenEncryptedSignerPort.java': 'a31d6b11282526ff7a95c685e83e7f0b61cdc9e95e2fffa68c0f2cc3673e0939',
    'GPOS_GPOSKEY1_JvmBridgeFixture.java': '4bc3f9b7a470f683d412823f87cde04fbc9e2d8f60474ecdab0da936cfd656a3',
    'deps/bcprov-1.80.jar': 'caaf68a5fdf4a8e039b7e2623aa8370038614b14fbcd20ab4835db2f1c7e823d',
    'deps/bcpkix-1.80.jar': 'c4cc7873eda3b123859fc8c6aaa4c0afbb25131e2f796dcfc51beadb54d84993',
    'deps/bcutil-1.80.jar': '278f097ff10af9b8f0ae317750fcd831f9a0122f5f1be844d2fd9de972d05c94',
}
PACKAGE = 'com.gpos.keymakerlab.signingbridgeprobe'  # New, isolated specimen; never LAB06.
LAB_KEY_PASS = 'GPOS-SYNTHETIC-KEY-2026-NOT-SECRET!'
LAB_ARCHIVE_PASS = 'GPOS-SYNTHETIC-BACKUP-2026-NOT-SECRET!'

class Stop(Exception):
    pass

def sha(path):
    h = hashlib.sha256()
    with Path(path).open('rb') as f:
        for buf in iter(lambda: f.read(65536), b''):
            h.update(buf)
    return h.hexdigest()

def demand(condition, code):
    if not condition:
        raise Stop(code)

def invoke(argv, *, env=None, expected_ok=True):
    result = subprocess.run([str(x) for x in argv], capture_output=True, text=True, env=env)
    if expected_ok and result.returncode != 0:
        # No stderr: vendor tools sometimes echo password-file paths / private contexts.
        raise Stop('TOOL_FAILURE_' + Path(str(argv[0])).name.upper())
    if not expected_ok and result.returncode == 0:
        raise Stop('INVALID_SIGNATURE_UNEXPECTEDLY_ACCEPTED')
    return result

def tool_preflight(source, android_jar):
    for command in ('java', 'javac', 'keytool', 'aapt2', 'zipalign', 'apksigner'):
        demand(shutil.which(command), 'MISSING_NATIVE_OR_JDK_TOOL_' + command.upper())
    demand(android_jar.is_file(), 'MISSING_ANDROID_PLATFORM_JAR')
    demand(source.is_dir(), 'MISSING_PINNED_SOURCE_ROOT')
    for rel, expected in PINS.items():
        p = source/rel
        demand(p.is_file() and not p.is_symlink() and sha(p) == expected,
               'PINNED_SOURCE_OR_JAR_MISMATCH_' + Path(rel).name)
    for name in ('GposKeygenEncryptedSignerPort.java', 'GPOS_GPOSKEY1_JvmBridgeFixture.java'):
        demand((source/name).is_file() and not (source/name).is_symlink(), 'MISSING_BRIDGE_SOURCE_' + name)
    return True

def find_platform_jar(explicit):
    if explicit:
        return Path(explicit).expanduser().resolve()
    roots = [os.environ.get('ANDROID_HOME'), os.environ.get('ANDROID_SDK_ROOT'),
             str(Path.home()/'android-sdk'), str(Path.home()/'GPOS/LilBaker_KeyGen')]
    for root in filter(None, roots):
        p = Path(root).expanduser()
        for candidate in (p/'platforms/android-35/android.jar', p/'platforms/android-34/android.jar',
                          p/'android.jar', p/'sdk/platforms/android-35/android.jar'):
            if candidate.is_file():
                return candidate.resolve()
    return Path('/missing/android.jar')

def private_text(path, content):
    fd = os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    with os.fdopen(fd, 'w', encoding='utf-8') as stream:
        stream.write(content+'\n')

def native_trial(source, android_jar):
    tool_preflight(source, android_jar)  # Fail before creating ANY key or artifact.
    checks = []
    # No persistent external output: all synthetic key material, APKs and passwords vanish.
    with tempfile.TemporaryDirectory(prefix='gpos-donkey-apksigner-synthetic-', dir=None) as directory:
        work=Path(directory)
        work.chmod(0o700)
        classes = work/'classes'; classes.mkdir(mode=0o700)
        bc=source/'deps'
        cps=str(classes)+os.pathsep+str(bc/'*')
        inputs=[source/'recovered_qualified/KeyCreator.java',
                source/'recovered_original/DonkeyEncryptedBackup.java',
                source/'GposKeygenEncryptedSignerPort.java',
                source/'GPOS_GPOSKEY1_JvmBridgeFixture.java']
        invoke(['javac','-encoding','UTF-8','-cp',str(bc/'*'),'-d',classes,*inputs])
        checks.append('original pinned KeyGen and bridge compiled')
        fixture=invoke(['java','-cp',cps,'com.gpos.keymakerlab.GPOS_GPOSKEY1_JvmBridgeFixture',work])
        match_alias=re.search(r'^PUBLIC_ALIAS=(gpos-[a-z0-9-]+)$',fixture.stdout,re.M)
        match_sha=re.search(r'^PUBLIC_CERT_SHA256=([a-f0-9]{64})$',fixture.stdout,re.M)
        demand(bool(match_alias and match_sha), 'KEYGEN_SYNTHETIC_PUBLIC_RECEIPT_MISSING')
        alias, pin=match_alias.group(1),match_sha.group(1)
        envelope=work/'synthetic-gposkey1.gposkey'
        demand(envelope.is_file(), 'KEYGEN_SYNTHETIC_ENVELOPE_MISSING')
        checks.append('original KeyGen generated encrypted disposable GPOSKEY1')
        keypass=work/'private-key-password'; archivepass=work/'private-archive-password'
        private_text(keypass,LAB_KEY_PASS)
        private_text(archivepass,LAB_ARCHIVE_PASS)
        p12=work/'protected-stage.p12'
        invoke(['java','-cp',cps,'com.gpos.keymakerlab.GposKeygenEncryptedSignerPort',
                'stage',envelope,alias,pin,keypass,archivepass,p12])
        demand(p12.is_file() and p12.stat().st_mode&0o777 == 0o600, 'PRIVATE_STAGE_HOLD')
        checks.append('FIX02 port recovered the pinned signer in private staging')
        manifest=work/'AndroidManifest.xml'
        manifest.write_text('''<?xml version="1.0" encoding="utf-8"?>
<manifest xmlns:android="http://schemas.android.com/apk/res/android"
 package="'''+PACKAGE+'''" android:versionCode="1" android:versionName="0.0.1-DONKEY-ONLY">
 <uses-sdk android:minSdkVersion="28" android:targetSdkVersion="28"/>
 <application android:label="GPOS Donkey signing probe - do not install" android:hasCode="false"/>
</manifest>\n''',encoding='utf-8')
        unsigned=work/'unsigned.apk'
        invoke(['aapt2','link','-o',unsigned,'--manifest',manifest,'-I',android_jar,
                '--min-sdk-version','28','--target-sdk-version','28'])
        demand(unsigned.is_file(), 'AAPT2_APK_NOT_BUILT')
        package_badging=invoke(['aapt2','dump','badging',unsigned]).stdout
        demand("name='"+PACKAGE+"'" in package_badging and "versionCode='1'" in package_badging,
               'WRONG_DISPOSABLE_APK_ID')
        checks.append('official aapt2 assembled distinct Android9 no-code APK specimen')
        aligned=work/'aligned.apk'
        invoke(['zipalign','-f','4',unsigned,aligned])
        # Explicit pre-signature check: refuse signing anything already signed.
        presigned=invoke(['apksigner','verify','--min-sdk-version','28',aligned],expected_ok=False)
        checks.append('input APK had no acceptable prior signature')
        signed=work/'signed.apk'
        invoke(['apksigner','sign','--ks',p12,'--ks-type','PKCS12',
                '--ks-key-alias',alias,'--ks-pass','file:'+str(keypass),
                '--v1-signing-enabled','true','--v2-signing-enabled','true',
                '--v3-signing-enabled','true',
                '--min-sdk-version','28','--out',signed,aligned])
        demand(signed.is_file(), 'OFFICIAL_SIGNER_NO_OUTPUT')
        checks.append('official apksigner signed the Android9 APK with recovered GPOSKEY1 key')
        result=invoke(['apksigner','verify','--min-sdk-version','28','--max-sdk-version','28',
                       '--verbose','--print-certs',signed]).stdout
        cert=re.search(r'Signer #1 certificate SHA-256 digest:\s*([a-fA-F0-9]{64})',result)
        demand(cert is not None and cert.group(1).lower()==pin, 'ACTUAL_ANDROID_SIGNATURE_WRONG_KEY')
        v2=re.search(r'Verified using v2 scheme \(APK Signature Scheme v2\):\s*true',result,re.I)
        v3=re.search(r'Verified using v3 scheme \(APK Signature Scheme v3\):\s*true',result,re.I)
        demand(bool(v2), 'ANDROID9_V2_NOT_CONFIRMED')
        checks.append('independent official apksigner verified Android9 v2 and pinned cert')
        if v3:
            checks.append('independent official apksigner also verified v3')
        altered=work/'tampered.apk'
        with zipfile.ZipFile(signed) as archive, zipfile.ZipFile(altered,'w') as out:
            for member in archive.infolist():
                content=archive.read(member.filename)
                if member.filename=='AndroidManifest.xml':
                    content=content+b'TAMPERED'
                out.writestr(member,content)
        failure=invoke(['apksigner','verify','--min-sdk-version','28','--max-sdk-version','28',altered],
                       expected_ok=False)
        demand(failure.returncode!=0,'TAMPER_REJECTION_FAILED')
        checks.append('independent official Android verifier refused tampered signed APK')
        return {'verdict':'PASS','artifact':'DISPOSABLE_NO_CODE_APK_NOT_RETAINED',
                'scope':'official apksigner v2 API28; source bridge FIX02; NO INSTALL',
                'certificate_sha256_disposable_public':pin,
                'v2_verified':True,'v3_verified':bool(v3),
                'checks':checks,'check_count':len(checks),
                'private_keys_or_apk_retained':False,'grandma_modified':False}

def main():
    os.umask(0o077)
    parser=argparse.ArgumentParser(description='GPOS synthetic KeyGen-to-apksigner Android9 proof; never installs')
    parser.add_argument('--source-root',required=True,help='Existing qualified FIX02 source + pinned jars')
    parser.add_argument('--android-jar',help='Platform android.jar path (optional if ANDROID_HOME set)')
    args=parser.parse_args()
    try:
        print(json.dumps(native_trial(Path(args.source_root).expanduser().resolve(),
                         find_platform_jar(args.android_jar)),indent=2))
    except Stop as err:
        print(json.dumps({'verdict':'HOLD','reason':str(err),'no_success_claimed':True}))
        return 41
    return 0

if __name__=='__main__':
    raise SystemExit(main())
