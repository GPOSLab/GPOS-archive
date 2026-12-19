#!/data/data/com.termux/files/usr/bin/python3
"""GPOS Key Maker LAB05 compact; one-off temporary signer, on Grandma, local only.
Source-pinned LAB04 Pocket Bakery descendant; never replaces or edits LAB04, BETA, source,
production signer, or any installed app. Only OWNER installs the resulting APK.
"""
import os,sys,json,shutil,hashlib,base64,zlib,subprocess,time,zipfile
from pathlib import Path

PACK = {'build_keygen_lab04.py': {'z': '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', 'sha': '01340c27de65b426b3177701fd042d014e955bed1b99377f87fbcaf6911e1972', 'size': 24009}, 'compact_ui_patch.py': {'z': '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', 'sha': '80480d1aab0ee1c2bfed2ac00ff46f5eda99672a3c77f7e7151a8d9941f29123', 'size': 10425}}
REQUIRED_BUILDER_SHA = '8a36f8fdb705633b68e05bfa40798455a50b6c0d9591944e06fecc4bf2f61f9e'
ORIGINAL_ICON_SHA = 'ba5561c4983430c27323d9f5d7a242631943fb9eee10eac6f9a70e1fe5aa806a'
class Hold(Exception):pass

def sha(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for block in iter(lambda:f.read(65536),b''):h.update(block)
    return h.hexdigest()

def main():
    h=Path.home(); base=h/'GPOS/LilBaker_KeyGen'
    old=base/'recipe'; source=base/'key-maker-android'
    old_builder=old/'build_keygen_lab04.py'
    if not old_builder.is_file() or not source.is_dir():
        raise Hold('Existing Lil Baker recipe or verified source missing; do not re-download blindly')
    original=old_builder.read_text(encoding='utf-8')
    observed=sha(old_builder)
    # The original v7 APK build has a locally known zipalign flag edit.
    # Both states must retain their exact source-pin/security contract and icon fix.
    required=['SOURCE_PINS.json','OWNER_HOLD','APPROVED_ICON_CHANGED_OR_MISSING',
              'ORIGINAL_ICON_NOT_MATCHING_PROTECTED_BASELINE',
              'KeyCreator','apply_lab04','zipalign']
    if any(term not in original for term in required):
        raise Hold('Unrecognized Baker builder; source and key guards are not intact')
    if observed!=REQUIRED_BUILDER_SHA:
        if 'APPROVED_ICON_CHANGED_OR_MISSING' not in original or 'ET.parse(pristine)' not in original:
            raise Hold('Unexpected builder revision; require exact status and source proof')
        print('BAKER_LOCAL_PATCH_PRESENT',observed)
    if not (old/'lab04_patch.py').is_file() or not (old/'SOURCE_PINS.json').is_file():
        raise Hold('Original signed/pinned LAB04 recipe missing')
    if not (source/'app/src/main/java/com/gpos/keymakerlab/MainActivity.java').is_file():
        raise Hold('Pinned source file not present')
    pin=json.loads((old/'SOURCE_PINS.json').read_text())
    if pin.get('commit')!='d03750cb2c6ee2433bb88bd8c1c33dd1872a1ea3':
        raise Hold('Original source commit mismatch')
    pristine=old/'protected_original/gpos_gold_key_icon.xml'
    if not pristine.is_file() or sha(pristine)!=ORIGINAL_ICON_SHA:
        raise Hold('Original protected icon has drifted')
    # Always make a fresh separate recipe directory, never alter the working v7.
    dest=base/'LAB05_Compact_Temp_Source'
    created=False
    if dest.exists():
        # Idempotent resume only for byte-identical qualified clone, no overwrites.
        if dest.is_symlink() or not dest.is_dir():raise Hold('Existing LAB05 destination invalid')
    else:
        for path in old.rglob('*'):
            if path.is_symlink():raise Hold('Symlink in source recipe')
        shutil.copytree(old,dest)
        created=True
    for filename,info in PACK.items():
        data=zlib.decompress(base64.b64decode(info['z']))
        if len(data)!=info['size'] or hashlib.sha256(data).hexdigest()!=info['sha']:
            raise Hold('Embedded recipe hash mismatch '+filename)
        target=dest/filename
        if created:target.write_bytes(data)
        elif not target.is_file() or sha(target)!=info['sha']:
            raise Hold('Existing LAB05 recipe differs: '+filename)
    # The clone must contain only the frozen, original golden-key icon.
    overlay=dest/'overlay/app/src/lab04/res/drawable/gpos_gold_key_icon.xml'
    overlay.parent.mkdir(parents=True,exist_ok=True)
    if created:shutil.copy2(dest/'protected_original/gpos_gold_key_icon.xml',overlay)
    elif not overlay.is_file() or sha(overlay)!=ORIGINAL_ICON_SHA:
        raise Hold('Existing LAB05 icon differs; never overwrite')
    for filename,info in PACK.items():
        if sha(dest/filename)!=info['sha']:raise Hold('Installed recipe hash mismatch')
    if sha(overlay)!=ORIGINAL_ICON_SHA:raise Hold('Overlay original icon mismatch')
    for name in ('python3','javac','java','aapt2','d8','apksigner','keytool'):
        if not shutil.which(name):raise Hold('Required Termux build tool missing: '+name)
    os.environ['PATH']=str(base/'bin')+os.pathsep+os.environ.get('PATH','')
    if not shutil.which('zipalign'):raise Hold('Existing Media Player zipalign helper missing')
    candidates=sorted((base/'runs').glob('LAB04_*/downloaded-dependency/documentfile-1.0.1.aar'),reverse=True)
    aar=next((p for p in candidates if p.is_file()),None)
    if aar is None:
        # No surprise network access; owner can choose official AndroidX fetch explicitly later.
        raise Hold('Previous approved AndroidX documentfile AAR not found in LAB04 run')
    with zipfile.ZipFile(aar) as z:
        if z.testzip() or 'classes.jar' not in z.namelist():raise Hold('Old AndroidX AAR invalid')
    jar=base/'sdk/platforms/android-35/android.jar'
    if not jar.is_file():raise Hold('Existing SDK35 android.jar missing')
    run=base/'runs'/('LAB05_'+time.strftime('%Y%m%d_%H%M%S'))
    if run.exists():raise Hold('Run directory collision')
    run.mkdir(parents=True)
    print('AUSWEISE_SOURCE',source)
    print('LAB05_RECIPE',dest)
    print('RUN',run)
    command=['python3',str(dest/'build_keygen_lab04.py'),
             '--project',str(source),'--out',str(run),
             '--android-jar',str(jar),'--documentfile-aar',str(aar)]
    result=subprocess.run(command,env=os.environ.copy(),check=False)
    receipt=run/'PACEMAKER_KEYGEN_LAB04.json'
    if not receipt.is_file():raise Hold('Builder did not emit receipt, exit='+str(result.returncode))
    report=json.loads(receipt.read_text())
    if result.returncode or report.get('status')!='DISPOSABLE_LAB04_APK_BUILT':
        raise Hold('Native build stopped: '+str(report.get('blocker') or report.get('status')))
    apk=run/'GPOS_KeyMaker_LAB05_Compact_TEMP_NOT_FOR_RELEASE.apk'
    if not apk.is_file() or sha(apk)!=report.get('apkSha256'):
        raise Hold('APK missing or signer hash failed')
    # Verify APK was admitted for Android 9 before copying, not installing it.
    verify=subprocess.run(['apksigner','verify','--min-sdk-version','28','--max-sdk-version','28','--verbose',str(apk)],capture_output=True,text=True)
    if verify.returncode:raise Hold('Android9 APK signature failed: '+verify.stdout[-400:])
    dump=subprocess.run(['aapt2','dump','badging',str(apk)],capture_output=True,text=True)
    if dump.returncode or "package: name='com.gpos.keymakerlab.compacttrial'" not in dump.stdout:
        raise Hold('Disposable package identity mismatch')
    phone=h/'storage/shared/GPOS/APKs/TEST/KeyMaker'
    if not phone.parent.is_dir():raise Hold('Expected GPOS/APKs/TEST folder missing')
    phone.mkdir(parents=True,exist_ok=True)
    final=phone/'GPOS_KeyMaker_LAB05_Compact_TEMP_S8.apk'
    if final.exists():
        if sha(final)!=sha(apk):raise Hold('Existing LAB05 test APK differs; do not overwrite')
    else:shutil.copyfile(apk,final)
    if sha(final)!=sha(apk):raise Hold('Final TEST folder copy verification failed')
    print('LAB05_APK_BUILT_OK',str(apk))
    print('LAB05_APK_IN_TEST_FOLDER',str(final))
    print('LAB05_APK_SHA256',sha(final))
    print('LAB05_ANDROID9_SIGNATURE_OK')
    print('LAB05_PRODUCTION_KEY_CREATED NO')
    print('LAB05_AUTO_INSTALL NO')
    return 0

if __name__=='__main__':
    try:sys.exit(main())
    except (Hold,OSError,ValueError,KeyError,zipfile.BadZipFile) as e:
        print('LAB05_HOLD',str(e),file=sys.stderr)
        sys.exit(69)
