#!/data/data/com.termux/files/usr/bin/python3
"""GPOS KeyGen LAB06 FIX01, one-file guarded candidate, no installation or release.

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
PACK = {'prepare_lab06_lesson5.py': {'z': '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', 'sha': '6016701e8f02435cf79a2f498f41cb8ecf3cf465e323cf40d5f78d85bdfb967d', 'size': 4353}, 'lab06_shared_form_patch.py': {'z': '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', 'sha': '21c69a9699caf5f86292c03f8e02dc536ec76177247f791f7fdeac4368f7886b', 'size': 9922}, 'test_lab06_shared_form.py': {'z': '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', 'sha': '7b01afb956c65ebfdeef0fd90cf2cd0101cad0f07c21711b465e97042c0a2633', 'size': 7092}, 'run_lab06_java_child.py': {'z': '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', 'sha': '5840f80bfd074abbaad1e3024667a2c0dc9b79a0359b73b8236b2887178e5f51', 'size': 6115}, 'keygen_lab06_handoff_contract.py': {'z': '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', 'sha': 'f03626561ce01d22a50f0160917ea2cbbc542e32f0f778e55d1cf9a1bc37f949', 'size': 6200}, 'LAB06_CHECKMARK_CARD_RECEIPT_2026-10-26.json': {'z': 'eNp1k99P2zAQgN/5K6I+D+SfZ3tvhXbQrWonYEw8WfbZpmVtUiVppwrxv89Jq02s8BBFPn8+f3eXvJwVxSC4Ng4+FwNGGJxTcs5g8KmLN61rt0238zieTuc/j1GsNj3eVNsaY+HKUHx1O1c07dYXuFiuQlGVq/2B3uzbRVXaA2txEfFXYzeu6dJS3SPP+bDtDtu4i2X7PwQ9VLp2uYs2X1ZXy2CxWm+Wq15jNr+3tz9mg/ewelu2y/UptlnsmyW6lW20bWPTngKxXruys6l+l7G2T8cW3cyno2MbDhVV9fJpWeZMmzo2sd7FkLG23sYeStmxK+IlL/Jy5TwB2yxcHYNNVb3ORba4uNjs/zJd5oVjEvqBUATjDBiDLsmkgRmGhCcdCQsoOURUQJViQiVlaFIpRIeCg05Ka/C9aZ/T79texBjG+tjrYWvQVW9PvD40Up5Ql7yRgCCjz/fFRFIwBBPDQCih6AJJRCGjilIvMmUUEVnbMeD81EgR89Yoz+wo1H8Y/Qf1oY/UgiRNsghRwnnvXKCREyYAlMuXBjReGUe4zG/uNePgmdaKKh1lkvTUByiVb3ymw8vs8nX4MLRXN5PpyD6MbydfJlfD+8l8dvHcVOX7aoEzEzjJlSSvkQdg0RkHIQpORFA+9wUDlVJgAqNF0J6KBF4EgXm8Tp2qMSHemF1/n9/Zb+PH6/HMHixHk7scG15Ox/ZqeDuy//7oi3V4X1PLBIiJ5jZJSCghKElAEqk5RuplkMQ4VEonCTSBYkCJM8xgHjLhjJ1qciPIwfOse17P/gCR+zRh', 'sha': 'cf8510666af77b573a310f3796aa4e0ea71f8630b71d2c7aaad05d94ca6f747d', 'size': 1125}}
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
    target=base/'LAB06_Shared_Form_Lesson5_Source_FIX01'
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

def verify_android_sdk_manifest(output):
    # Exact namespace, typed attribute, and numeric value as emitted by aapt2.
    pairs=re.findall(r'(?m)^\s*A:\s+https?://schemas\.android\.com/apk/res/android:'
                     r'(minSdkVersion|targetSdkVersion)\(0x[0-9a-fA-F]{8}\)=(\d+)\s*$',output)
    return pairs.count(('minSdkVersion','28'))==1 and pairs.count(('targetSdkVersion','35'))==1 and len(pairs)==2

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
    # Source-of-truth: the binary manifest, not badging's optional sdkVersion line.
    # Fail closed on missing, duplicated, or mismatching declarations.
    manifest=subprocess.run(['aapt2','dump','xmltree',str(apk),'--file','AndroidManifest.xml'],
                            capture_output=True,text=True,timeout=30)
    if manifest.returncode or not verify_android_sdk_manifest(manifest.stdout):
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
