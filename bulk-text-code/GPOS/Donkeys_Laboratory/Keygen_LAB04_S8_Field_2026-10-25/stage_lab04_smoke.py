#!/usr/bin/env python3
"""GPOS Keygen LAB04: Owner-supervised smoke installation staging only.
NO installation; NO production key; NO existing-source changes.
"""
from pathlib import Path
import hashlib, re, subprocess, sys

def hold(reason):
    raise SystemExit('HOLD: '+reason)

def tool(*args):
    p=subprocess.run(args, text=True, capture_output=True)
    if p.returncode:
        hold('TOOL_FAILED '+args[0]+' '+(p.stderr.strip()[:120] or str(p.returncode)))
    return p.stdout

base=Path.home()/'GPOS/LilBaker_KeyGen/runs/LAB04_20261025_214136'
apk=base/'GPOS_KeyGen_LAB04_Permanent_DEBUG_NOT_FOR_INSTALL.apk'
expected='9a4452edaa538f74cabd1b46a6df2b4c6480c5afc9ab413266516e13623c6515'
package='com.gpos.keymakerlab.permtrial'
if not apk.is_file() or apk.is_symlink(): hold('SIGNED_APK_NOT_FOUND')
if hashlib.sha256(apk.read_bytes()).hexdigest()!=expected: hold('APK_SHA256_CHANGED')
print('APK_SHA256_PASS', flush=True)
packages=tool('pm','list','packages')
if 'Exception' in packages or 'Error:' in packages: hold('PACKAGE_MANAGER_UNTRUSTED')
if 'package:'+package in packages.splitlines(): hold('EXISTING_PERMTRIAL_INSTALLED_DO_NOT_OVERWRITE')
print('EXISTING_PERMTRIAL_ABSENT',flush=True)
badging=tool('aapt2','dump','badging',str(apk))
if not re.search(r"^package: name='com\.gpos\.keymakerlab\.permtrial' versionCode='4'\b",badging,re.M):
    # aapt2 prints: package: name='...' versionCode='4' versionName='...'
    if not ("package: name='"+package+"'" in badging and "versionCode='4'" in badging):
        hold('APK_ID_OR_VERSION_MISMATCH')
manifest=tool('aapt2','dump','xmltree',str(apk),'--file','AndroidManifest.xml')
if not re.search(r'minSdkVersion[^\n]*=28(?:\s|$)',manifest):hold('MINIMUM_SDK_NOT_ANDROID9')
if not re.search(r'targetSdkVersion[^\n]*=35(?:\s|$)',manifest):hold('TARGET_SDK_CHANGED')
permissions=tool('aapt2','dump','permissions',str(apk))
actual=re.findall(r"uses-permission:\s+name='([^']+)'",permissions)
if set(actual)!={'android.permission.REQUEST_INSTALL_PACKAGES'}: hold('UNEXPECTED_APK_PERMISSIONS')
tool('apksigner','verify','--min-sdk-version','28','--max-sdk-version','28',str(apk))
print('ANDROID9_APK_ID_SDK_PERMISSIONS_SIGNATURE_PASS',flush=True)
downloads=Path.home()/'storage/downloads'
if not downloads.is_dir() or downloads.is_symlink():hold('TERMUX_DOWNLOADS_STORAGE_NOT_AVAILABLE')
out=downloads/'GPOS_KeyMaker_LAB04_S8_SMOKE.apk'
if out.is_symlink():hold('DOWNLOAD_TARGET_IS_SYMLINK')
if out.exists():
    if not out.is_file() or hashlib.sha256(out.read_bytes()).hexdigest()!=expected:
        hold('DOWNLOAD_TARGET_EXISTS_DIFFERENT_NO_OVERWRITE')
    print('EXISTING_DOWNLOAD_COPY_VERIFIED',flush=True)
else:
    try:
        with apk.open('rb') as source, out.open('xb') as target:
            while True:
                part=source.read(1024*1024)
                if not part:break
                target.write(part)
    except OSError as e: hold('DOWNLOAD_COPY_ERROR '+str(e)[:90])
    if hashlib.sha256(out.read_bytes()).hexdigest()!=expected:hold('DOWNLOAD_COPY_HASH_FAILED')
    print('COPIED_TO_DOWNLOADS_VERIFIED',flush=True)
print('STAGED_ONLY_NOT_INSTALLED',flush=True)
print('OPEN_IN_MY_FILES: Internal storage > Download > '+out.name,flush=True)
