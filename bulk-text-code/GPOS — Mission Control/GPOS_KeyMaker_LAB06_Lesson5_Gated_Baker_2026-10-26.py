#!/data/data/com.termux/files/usr/bin/python3
"""GPOS KeyGen LAB06, one-file guarded candidate, no installation or release.

Run without flags: PREPARE only (no Android build, no apk). --bake-once makes
ONE isolated disposable APK in Grandma's TEST shelf AFTER actual Lesson 5
source-contract checks and independent Android APK inspection succeed.

This does not enable permanent signing-key creation, change any installed
application, replace existing sources, upload secrets or run cloud CI.
"""
from __future__ import annotations
import argparse, base64, hashlib, json, os, re, shutil, subprocess, sys, tempfile, time, zipfile, zlib
from pathlib import Path

# Filled from exact source files by local packager. Never use this source template on the phone.
PACK = {'prepare_lab06_lesson5.py': {'z': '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', 'sha': '532aac53a238dbe60193af52e6cba1bfdce6d9722c521a540a22b5379fb5ca99', 'size': 4623}, 'lab06_shared_form_patch.py': {'z': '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', 'sha': '21c69a9699caf5f86292c03f8e02dc536ec76177247f791f7fdeac4368f7886b', 'size': 9922}, 'test_lab06_shared_form.py': {'z': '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', 'sha': '1e3f536b7fc9522eebcea86901259a02ea089b7244e4c6de8f4c975604412383', 'size': 7033}, 'run_lab06_java_child.py': {'z': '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', 'sha': '5840f80bfd074abbaad1e3024667a2c0dc9b79a0359b73b8236b2887178e5f51', 'size': 6115}, 'keygen_lab06_handoff_contract.py': {'z': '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', 'sha': 'cb2cfc389ad9e8335a4567b73ad2de9621ec12e53bed9069607754c8086bca0d', 'size': 5977}, 'LAB06_CHECKMARK_CARD_RECEIPT_2026-10-26.json': {'z': 'eNp1k11P2zAUhu/5FVGvB/L3x+4K7aBb1U7AmLiy7GObhLVJlKSdKsR/n5NWm1jgwrJ8/Pr4Oe+xX86ybOJtFyafswlBRJxjdE7E5FMfbzvb7dp+53G+XK5/nqJQ1YO8rXYNhMyWPvtq9zZru53LIC82PqvKzeGorg9dXpXmqDWQB/jVmtq2fVqsBslzOmz6wybsQ9n9LxKDqLRdsQ8mXdZUhTdQbetiM2Cs1vfm9sdq8p6s2ZVdsR3L6vzQFmA3plWmC203FoRma8uepvpdhsY8nSy6WS9nJxuOFVVN8VSUKVPdhDY0++CTrGt2YRDFxNgX8ZIWabmxDgnT5rYJ3sSq2aYiO8gv6sNfTZ85t4SLoSEYhLZaaA028qgE0QQQjSog4oFTEUAKLCVhMkqNo4w+WGBUqCiVEm4gHXK6QzeAaE3IEHs9bk366s2I60MiHGhM9zoZQXNCQnAQrBIaYcK1RSRYpLRLQCwwED6oyEBLLhBjmFBFx0QSUfqGKPXsBDQ8jOFBfcjDFUNRIRc9ksw6Z61PiIgwIaRNXnlINAmM8jRTp0hiJ0pJLFXgkeMxj8CYv+FZTi8Ty9fpw9Rc3SyWM/Mwv118WVxN7xfr1cVzW5Xvo3lKtKcoVRKdAupFMkfb5AmjiHnpgpbgMecMotCKeeUwi8IxzyC118oxWnL1Ddn19/Wd+TZ/vJ6vzJFytrhLsenlcm6uprcz8+9HX2z9+5iKRwEQcbKJiwhceMmR4IgrCgE77jnSFqRUkQschSQCI6uJhohS6wgZY1LN0JHzrB+vZ38AicgzbA==', 'sha': '0b6df8ceee9ae2f15fb44a16ec113c677d167cb4de9f0812b7b31f58d51f4c04', 'size': 1125}}
PIN_LAB05='558ec2fe6510d7686e02192ecece74ac48dacabc0db66221a307fa00d32876b6'
PIN_LAB05_NATIVE_BUILDER='01340c27de65b426b3177701fd042d014e955bed1b99377f87fbcaf6911e1972'
PIN_LAB05_COMPACT_PATCH='80480d1aab0ee1c2bfed2ac00ff46f5eda99672a3c77f7e7151a8d9941f29123'
PIN_ICON='ba5561c4983430c27323d9f5d7a242631943fb9eee10eac6f9a70e1fe5aa806a'
PACKAGE='com.gpos.keymakerlab.sharedtrial'
NAME='GPOS_KeyMaker_LAB06_Shared_TEMP_NOT_FOR_RELEASE.apk'

class Hold(Exception):pass

def sha(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for block in iter(lambda:f.read(65536),b''):h.update(block)
    return h.hexdigest()

def decode(name):
    x=PACK[name]
    blob=zlib.decompress(base64.b64decode(x['z']))
    if len(blob)!=x['size'] or hashlib.sha256(blob).hexdigest()!=x['sha']:
        raise Hold('EMBEDDED_MODULE_IDENTITY_HOLD: '+name)
    return blob

def assert_origins(base):
    old=base/'LAB05_Compact_Temp_Source'
    orig=base/'recipe'
    app=base/'key-maker-android'
    lab05=Path.home()/'storage/shared/GPOS/Downloads/GPOS_KeyMaker_LAB05_Compact_Temp_S8_Baker_2026-10-26.py'
    for p in (old,orig,app):
        if not p.is_dir() or p.is_symlink():raise Hold('EXISTING_LAB05_OR_SOURCE_MISSING: '+str(p))
    for p,want in ((lab05,PIN_LAB05),(old/'build_keygen_lab04.py',PIN_LAB05_NATIVE_BUILDER),
                   (old/'compact_ui_patch.py',PIN_LAB05_COMPACT_PATCH),
                   (old/'protected_original/gpos_gold_key_icon.xml',PIN_ICON),
                   (orig/'protected_original/gpos_gold_key_icon.xml',PIN_ICON)):
        if not p.is_file() or p.is_symlink() or sha(p)!=want:
            raise Hold('PIN_OR_MISSING_ORIGINAL: '+p.name)
    pins=json.loads((old/'SOURCE_PINS.json').read_text('utf-8'))
    if pins.get('commit')!='d03750cb2c6ee2433bb88bd8c1c33dd1872a1ea3':
        raise Hold('WRONG_SOURCE_COMMIT')
    return old,app,lab05

def clean_origins(old):
    for entry in old.rglob('*'):
        if entry.is_symlink():raise Hold('OLD_RECIPE_SYMLINK_REFUSED')

def prepare(base):
    old,app,lab05=assert_origins(base)
    clean_origins(old)
    # Package self-test before any new GPOS folder is created.
    for name in PACK: decode(name)
    target=base/'LAB06_Shared_Form_Lesson5_Source'
    builder_py=decode('prepare_lab06_lesson5.py').decode('utf-8')
    module={'__name__':'gpos_lab06_preparer'}
    exec(compile(builder_py,'<pinned-lab06-builder-preparer>','exec'),module)
    expected=module['prepare_builder']((old/'build_keygen_lab04.py').read_text('utf-8')).encode('utf-8')
    if target.exists():
        if not target.is_dir() or target.is_symlink():raise Hold('LAB06_CLONE_PATH_IS_NOT_DIRECTORY')
        # Idempotent resume ONLY if the candidate has precisely the expected files.
        if not (target/'build_keygen_lab04.py').is_file() or (target/'build_keygen_lab04.py').read_bytes()!=expected:
            raise Hold('EXISTING_LAB06_CLONE_DIFFERENT_DO_NOT_OVERWRITE')
    else:
        # One fresh copy of the existing recipe. Never mutate LAB05 or the original project.
        shutil.copytree(old,target,symlinks=False)
        (target/'build_keygen_lab04.py').write_bytes(expected)
    for name in ('lab06_shared_form_patch.py','test_lab06_shared_form.py',
                 'run_lab06_java_child.py','keygen_lab06_handoff_contract.py',
                 'LAB06_CHECKMARK_CARD_RECEIPT_2026-10-26.json'):
        p=target/name;expected_bytes=decode(name)
        if p.exists():
            if not p.is_file() or p.is_symlink() or p.read_bytes()!=expected_bytes:
                raise Hold('LAB06_CHILD_EXISTING_FILE_COLLISION: '+name)
        else:p.write_bytes(expected_bytes)
    sys.path.insert(0,str(target))
    from keygen_lab06_handoff_contract import qualify,HandoffHold
    receipt=json.loads((target/'LAB06_CHECKMARK_CARD_RECEIPT_2026-10-26.json').read_text('utf-8'))
    try:result=qualify(target,receipt,lab05,replay=True)
    except HandoffHold as e:raise Hold('LESSON5_SOURCE_QA_HOLD: '+str(e)) from e
    if result.get('result')!='PASS_SOURCE_HANDOFF_ONLY':raise Hold('HANDOFF_SCOPE_NOT_SOURCE_ONLY')
    return target,app,result

def inspect_native(apk,receipt,work):
    if not apk.is_file() or apk.is_symlink():raise Hold('LAB06_NATIVE_APK_MISSING')
    if receipt.get('status')!='DISPOSABLE_LAB06_APK_BUILT' or receipt.get('appId')!=PACKAGE:
        raise Hold('NATIVE_RECEIPT_ID_OR_STATUS_FAIL')
    if (receipt.get('versionCode')!=6 or receipt.get('apiMin')!=28 or
        receipt.get('productionKeyUseAuthorized') is not False or
        receipt.get('lab06PermanentCreationApproved') is not False or
        receipt.get('phoneInstalled') is not False or
        receipt.get('signing')!='ONE_OFF_DEBUG_KEY_ONLY' or
        receipt.get('runtimeVerified') is not False):
        raise Hold('NATIVE_RECEIPT_SAFETY_OR_SCOPE_FAIL')
    if not isinstance(receipt.get('lab06SharedFormMainSha256'),dict):
        raise Hold('LAB06_SOURCE_PATCH_WITNESS_MISSING')
    if receipt.get('apkSha256')!=sha(apk) or receipt.get('apkSize')!=apk.stat().st_size:
        raise Hold('NATIVE_APK_RECEIPT_HASH_FAIL')
    # Native checks are rerun INDEPENDENTLY of the builder's own PASS string.
    sign=subprocess.run(['apksigner','verify','--min-sdk-version','28','--max-sdk-version','28','--verbose',str(apk)],capture_output=True,text=True,timeout=45)
    if sign.returncode or not re.search(r'(?:v2 scheme|v3 scheme|signature scheme v[23])[^\n]*:\s*true',sign.stdout,re.I):
        raise Hold('ANDROID9_SIGNATURE_INDEPENDENT_FAIL')
    badging=subprocess.run(['aapt2','dump','badging',str(apk)],capture_output=True,text=True,timeout=30)
    if badging.returncode or "package: name='"+PACKAGE+"'" not in badging.stdout:
        raise Hold('SIGNED_APK_PACKAGE_MISMATCH')
    if "sdkVersion:'28'" not in badging.stdout or "targetSdkVersion:'35'" not in badging.stdout:
        raise Hold('SIGNED_APK_SDK_MISMATCH')
    perms=subprocess.run(['aapt2','dump','permissions',str(apk)],capture_output=True,text=True,timeout=30)
    if perms.returncode or any(s in perms.stdout for s in ('android.permission.INTERNET','android.permission.READ_EXTERNAL_STORAGE','android.permission.WRITE_EXTERNAL_STORAGE')):
        raise Hold('FORBIDDEN_APK_PERMISSION')
    with zipfile.ZipFile(apk) as z:
        if z.testzip() or 'classes.dex' not in z.namelist():raise Hold('APK_CRC_OR_DEX_FAIL')
    source=Path(receipt['workspace'])/'java/main/com/gpos/keymakerlab/MainActivity.java'
    if source.is_symlink() or not source.is_file():raise Hold('ASSEMBLED_NATIVE_SOURCE_MISSING')
    s=source.read_text('utf-8')
    for term in ('LAB06_PERMANENT_CREATION_APPROVED = false;', 'createButton.setText("CREATE PERMANENT KEY")',
                 'if (!LAB06_PERMANENT_CREATION_APPROVED)'):
        if term not in s:raise Hold('ASSEMBLED_NATIVE_UI_MISSING: '+term)
    if 'section(page, "6  PERMANENT KEY • ENCRYPTED BACKUP")' in s:
        raise Hold('DUPLICATE_PERMANENT_CREATION_SECTION')
    return {'result':'NATIVE_SIGNED_APK_STRUCTURAL_PASS','hash_sha256':sha(apk),
            'package':PACKAGE,'minSdk':28,'targetSdk':35,'build_receipt_hash':sha(work/'PACEMAKER_KEYGEN_LAB04.json'),
            'source_hash':sha(source),'android_real_ui':'NOT_TESTED',
            'physical_s8_test':'NOT_TESTED','permanent_key_creation':'OWNER_HOLD',
            'install_permission':'NOT_GRANTED','release_permission':'NOT_GRANTED'}

def bake_once(base,source,app,preflight):
    sdk=base/'sdk/platforms/android-35/android.jar'
    candidates=sorted((base/'runs').glob('LAB04_*/downloaded-dependency/documentfile-1.0.1.aar'),reverse=True)
    aar=next((p for p in candidates if p.is_file()),None)
    if not sdk.is_file() or aar is None:raise Hold('EXISTING_ANDROID_SDK_OR_AAR_MISSING_NO_DOWNLOAD')
    for name in ('python3','javac','java','aapt2','d8','apksigner','keytool'):
        if not shutil.which(name):raise Hold('EXISTING_ANDROID_TOOL_MISSING: '+name)
    os.environ['PATH']=str(base/'bin')+os.pathsep+os.environ.get('PATH','')
    if not shutil.which('zipalign'):raise Hold('EXISTING_ZIPALIGN_MISSING')
    run=base/'runs'/('LAB06_'+time.strftime('%Y%m%d_%H%M%S'))
    if run.exists():raise Hold('LAB06_NEW_RUN_COLLISION')
    run.mkdir(parents=True)
    args=['python3',str(source/'build_keygen_lab04.py'),'--project',str(app),
          '--out',str(run),'--android-jar',str(sdk),'--documentfile-aar',str(aar)]
    p=subprocess.run(args,check=False)
    if p.returncode:raise Hold('LAB06_NATIVE_BUILD_HOLD exit='+str(p.returncode)+' run='+str(run))
    receipt_path=run/'PACEMAKER_KEYGEN_LAB04.json'
    if not receipt_path.is_file():raise Hold('NATIVE_BUILD_RECEIPT_MISSING')
    receipt=json.loads(receipt_path.read_text('utf-8'))
    apk=run/NAME
    native=inspect_native(apk,receipt,run)
    test=Path.home()/'storage/shared/GPOS/APKs/TEST/KeyMaker'/NAME
    if not test.parent.is_dir():raise Hold('EXISTING_TEST_FOLDER_MISSING_NO_CREATE')
    if test.exists():
        if test.is_symlink() or not test.is_file() or sha(test)!=sha(apk):raise Hold('TEST_SHELF_COLLISION_DO_NOT_OVERWRITE')
    else:shutil.copyfile(apk,test)
    if sha(test)!=sha(apk):raise Hold('TEST_SHELF_COPY_INTEGRITY_HOLD')
    report={'lesson5_handoff':preflight,'native':native,'test_shelf_sha256':sha(test),
            'installed':False,'release':'OWNER_HOLD','key_creation':'OWNER_HOLD'}
    (run/'LAB06_LESSON5_TEST_SHELF_RECEIPT.json').write_text(json.dumps(report,indent=2)+'\n','utf-8')
    print('LAB06_SIGNED_TEST_SHELF_VERIFIED',test)
    print('LAB06_APK_SHA256',sha(test))
    print('LAB06_UI_RUNTIME_HOLD / OWNER_INSTALL_HOLD')

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--bake-once',action='store_true',help='One isolated native TEST APK; never installs or releases')
    args=p.parse_args()
    base=Path.home()/'GPOS/LilBaker_KeyGen'
    try:
        source,app,report=prepare(base)
        print('LESSON5_SOURCE_GATE_PASS',report['executed'])
        print('LAB06_NEW_RECIPE_PREPARED',source)
        if args.bake_once:bake_once(base,source,app,report)
        else:print('LAB06_PREPARED_ONLY -- no native build, no APK, no install')
    except (Hold,ValueError,PermissionError,FileNotFoundError,subprocess.TimeoutExpired) as e:
        print('LAB06_HOLD',str(e),file=sys.stderr)
        return 69
    return 0
if __name__=='__main__':raise SystemExit(main())
