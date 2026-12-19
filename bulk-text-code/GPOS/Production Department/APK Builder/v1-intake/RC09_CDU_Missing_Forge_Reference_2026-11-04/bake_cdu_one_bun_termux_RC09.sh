#!/data/data/com.termux/files/usr/bin/bash
# GPOS CDU Media Player -- one bounded original-code16-derived PARALLEL TEST bake.
# Prepared source-only on 2026-11-04. DO NOT claim this script has run on Grandma.
# Source project arrives via existing authenticated/pinned GPOS shelf, never a manual Owner ZIP.
# No installed-app modification, no original source mutation, no production signing identity.
set -euo pipefail
umask 077
hold(){ printf 'CDU_BAKE_HOLD=%s\n' "$*" >&2; exit 69; }
[ "$#" -eq 1 ] || hold 'expected one admitted source directory'
PROJECT="$1"
[ -d "$PROJECT" ] && [ ! -L "$PROJECT" ] || hold 'source not a plain directory'
[ -f "$PROJECT/GPOS_CDU_TEST_INPUT_RECEIPT.json" ] || hold 'missing source admission receipt'
command -v python3 >/dev/null || hold 'python3 missing in existing Termux'
command -v sha256sum >/dev/null || hold 'sha256sum missing'
command -v unzip >/dev/null || hold 'unzip missing'
command -v jar >/dev/null || hold 'jar missing'
# TOOL002 T2-A03: report all missing compiler commands in one preflight, not one-by-one.
MISSING_COMMANDS=()
for c in aapt2 javac d8 apksigner keytool; do
  command -v "$c" >/dev/null || MISSING_COMMANDS+=("$c")
done
[ "${#MISSING_COMMANDS[@]}" -eq 0 ] || hold "existing compiler commands missing together: ${MISSING_COMMANDS[*]}"
# The original app and keystore live elsewhere; never read or write their signing key.
BUILDER="$HOME/GPOS/Builder/APKBuilder"
ORIGINAL_AAR="$HOME/GPOS/Projects/GPOSMediaPlayer/deps/libvlc-all-3.7.6.aar"
AAR_PIN='6b438ab75eb3b307d9699f4594c043f46b0a9a697521bd03729c02c0a400eb8a'
AAR=""
# Full original player/deps are read-only; never overwrite/repair them in place.
if [ -e "$ORIGINAL_AAR" ] || [ -L "$ORIGINAL_AAR" ]; then
  [ -f "$ORIGINAL_AAR" ] && [ ! -L "$ORIGINAL_AAR" ] && [ -s "$ORIGINAL_AAR" ] || hold 'original libVLC path unsafe or empty'
  [ "$(sha256sum "$ORIGINAL_AAR" | cut -d' ' -f1)" = "$AAR_PIN" ] || hold 'original libVLC AAR failed historical SHA pin'
  unzip -tqq "$ORIGINAL_AAR" || hold 'original libVLC AAR ZIP CRC failed'
  AAR="$ORIGINAL_AAR"
  printf 'CDU_TOOL002_AAR=REUSE_ORIGINAL_HASH_PIN_PASS\n'
else
  printf 'CDU_TOOL002_AAR=ORIGINAL_NOT_FOUND_WILL_USE_VERIFIED_PRIVATE_SOURCE\n'
fi
# Reuse official SDK35 platform android.jar from existing KeyGen before any download.
# The SAME official platform jar is also the Android resource library for AAPT2 link.
# Do not require Termux's alternate $PREFIX/share/aapt/android.jar.
API=""
# KeyGen's actual shelf: $HOME/GPOS/LilBaker_KeyGen/sdk/platforms/android-35/android.jar.
# Only known prior GPOS/SDK roots are searched; no broad recursive scan, no original modifications.
for candidate in \
  "$BUILDER/cache/android-api35-official.jar" \
  "$HOME/GPOS/LilBaker_KeyGen/sdk/platforms/android-35/android.jar" \
  "$HOME/GPOS/AndroidSDK/platforms/android-35/android.jar" \
  "$HOME/android-sdk/platforms/android-35/android.jar" \
  "$HOME/sdk/platforms/android-35/android.jar"; do
  [ -e "$candidate" ] || continue
  [ -f "$candidate" ] && [ ! -L "$candidate" ] || hold 'SDK35 candidate is not a safe regular file'
  if python3 - "$candidate" <<'GPOS_CHECK_EXISTING_SDK35'
import os,sys,zipfile
f=sys.argv[1]
if os.path.getsize(f)<1_000_000:raise SystemExit(40)
with zipfile.ZipFile(f) as z:
 if 'android/app/Activity.class' not in z.namelist() or z.testzip() is not None:raise SystemExit(41)
GPOS_CHECK_EXISTING_SDK35
  then
    API="$candidate"
    printf 'CDU_BAKE_REUSE_EXISTING_SDK35=%s\n' "$candidate"
    break
  fi
  hold 'previous SDK35 jar failed validation; refusing alternate silently'
done
# Validate exact digests for every staged source member, including the manifest, icon, code, and inert build wrapper.
python3 - "$PROJECT" <<'PY' || hold 'source admission declined'
import hashlib,json,pathlib,sys,xml.etree.ElementTree as ET
p=pathlib.Path(sys.argv[1]); receipt=json.loads((p/'GPOS_CDU_TEST_INPUT_RECEIPT.json').read_text())
if receipt.get('status')!='SOURCE_READY_BUILD_NOT_RUN' or receipt.get('parallel_test_package')!='com.gpos.mediaplayer.cdu':raise SystemExit(10)
expected=receipt['generated_file_digests']
found={}
for f in p.rglob('*'):
    if f.is_symlink():raise SystemExit(11)
    if f.is_file() and f.name!='GPOS_CDU_TEST_INPUT_RECEIPT.json':
        found[str(f.relative_to(p))]=hashlib.sha256(f.read_bytes()).hexdigest()
if expected!=found:raise SystemExit(12)
root=ET.parse(p/'AndroidManifest.xml').getroot();A='{http://schemas.android.com/apk/res/android}'
if root.get('package')!='com.gpos.mediaplayer.cdu' or root.get(A+'versionCode')!='1':raise SystemExit(13)
if (p/'build-media-player.sh').read_text().find('exit 69')<0:raise SystemExit(14)
if len(list((p/'src/com/gpos/mediaplayer/cdu').glob('*.java')))!=16:raise SystemExit(15)
print('CDU_SOURCE_ID_AND_HASHES_PASS',len(found))
PY
# Existing GPOS private Scratch; never stage in the old original project or normal Android Downloads.
WORK_ROOT="$HOME/GPOS/LilBaker"
[ -d "$HOME/GPOS" ] && [ ! -L "$HOME/GPOS" ] || hold 'private GPOS root unavailable'
if [ -e "$WORK_ROOT" ] && [ -L "$WORK_ROOT" ]; then hold 'LilBaker path is symlink'; fi
mkdir -p "$WORK_ROOT"
WORK="$(mktemp -d "$WORK_ROOT/CDU_TEST_ONE_BUN_XXXXXXXX")"
[ -n "$WORK" ] && [ -d "$WORK" ] || hold 'private scratch creation failed'
mkdir -p "$WORK/project" "$WORK/classes" "$WORK/dex" "$WORK/native/lib/arm64-v8a" "$WORK/apk" "$WORK/gen" "$WORK/aar" "$WORK/out"
# Reuse original Media Player/KeyGen zipalign compatibility helper when the native command is absent.
# This is a DEBUG APK-only fallback, not proof of Android SDK zipalign equivalence.
# Stored solely in this new, isolated Lil Baker scratch directory. Never changes PATH on Grandma permanently.
if ! command -v zipalign >/dev/null 2>&1;then
  mkdir -p "$WORK/bin"
  cat > "$WORK/bin/zipalign_compat.py" <<'GPOS_ZIPALIGN_COMPAT_PINNED_SOURCE'
#!/usr/bin/env python3
"""GPOS isolated ZIP alignment adapter for a test APK, not the Android SDK zipalign binary.

Supports exactly `-f -p 4 input.apk output.apk`, preserves compressed/STORED modes,
aligns noncompressed members to 4 bytes and stored .so payloads to 4096.
Remains explicitly a test/debug alternative, never a claim of official zipalign conformance.
"""
from pathlib import Path
import struct, sys, zipfile


def data_offset(fp, info):
    fp.seek(info.header_offset)
    header = fp.read(30)
    if len(header) != 30 or header[:4] != b'PK\x03\x04':
        raise ValueError('invalid ZIP local header')
    name_len, extra_len = struct.unpack_from('<HH', header, 26)
    return info.header_offset + 30 + name_len + extra_len


def main(argv):
    if len(argv) != 6 or argv[1:4] != ['-f', '-p', '4']:
        raise ValueError('supported usage: zipalign -f -p 4 INPUT OUTPUT')
    source, target = Path(argv[4]), Path(argv[5])
    if source.resolve() == target.resolve():
        raise ValueError('source and destination must differ')
    if target.exists():
        raise ValueError('output exists; no overwrite')
    if not source.is_file():
        raise ValueError('input missing')
    with zipfile.ZipFile(source) as origin, zipfile.ZipFile(target, 'w', allowZip64=True) as dest:
        if origin.testzip():
            raise ValueError('source ZIP CRC failure')
        for entry in origin.infolist():
            # Reject Zip64 and suspicious paths for this isolated small APK.
            if entry.file_size > 1024 * 1024 * 1024:
                raise ValueError('unexpected large ZIP entry')
            path = Path(entry.filename)
            if path.is_absolute() or '..' in path.parts:
                raise ValueError('path traversal in ZIP member')
            z = zipfile.ZipInfo(entry.filename, date_time=entry.date_time)
            z.compress_type = entry.compress_type
            z.external_attr = entry.external_attr
            z.create_system = entry.create_system
            z.comment = entry.comment
            z.extra = entry.extra
            if not entry.is_dir() and entry.compress_type == zipfile.ZIP_STORED:
                alignment = 4096 if entry.filename.startswith('lib/') and entry.filename.endswith('.so') else 4
                encoded_name = entry.filename.encode('utf-8')
                pad = (-(dest.fp.tell() + 30 + len(encoded_name) + len(z.extra))) % alignment
                if pad and pad < 4:
                    pad += alignment
                if pad:
                    z.extra += struct.pack('<HH', 0xA11E, pad - 4) + bytes(pad - 4)
            dest.writestr(z, origin.read(entry))
    with zipfile.ZipFile(target) as zf, target.open('rb') as fp:
        if zf.testzip():
            raise ValueError('output ZIP CRC failure')
        for entry in zf.infolist():
            if entry.is_dir() or entry.compress_type != zipfile.ZIP_STORED:
                continue
            align = 4096 if entry.filename.startswith('lib/') and entry.filename.endswith('.so') else 4
            if data_offset(fp, entry) % align:
                raise ValueError(f'offset unaligned {entry.filename}')
    print('GPOS_ZIP_ALIGN_DEBUG_PASS')


if __name__ == '__main__':
    try:
        main(sys.argv)
    except (OSError, ValueError, zipfile.BadZipFile) as e:
        print('ZIPALIGN_HOLD', e, file=sys.stderr)
        sys.exit(69)
GPOS_ZIPALIGN_COMPAT_PINNED_SOURCE
  HELPER_SHA="$(sha256sum "$WORK/bin/zipalign_compat.py" | cut -d' ' -f1)"
  [ "$HELPER_SHA" = '3712f3e2e12a0fb4b02a4e6ffa73a2b860e3dbacc10c46fcaba053ab4d4d06eb' ] || hold 'recovered zipalign compatibility helper failed SHA pin'
  printf '#!/bin/sh\nexec python3 "%s" "$@"\n' "$WORK/bin/zipalign_compat.py" > "$WORK/bin/zipalign"
  chmod 0700 "$WORK/bin/zipalign"
  export PATH="$WORK/bin:$PATH"
  printf 'CDU_BAKE_REUSED_EXISTING_ZIPALIGN_COMPAT=SHA_PIN_PASS\n'
fi
command -v zipalign >/dev/null 2>&1 || hold 'ZIP alignment tool unavailable after guarded fallback'
# T2-A05: qualify a read-only original VLC AAR or obtain exactly 3.7.6 into PRIVATE scratch.
# No manual Owner ZIP, no changes to original deps, no implicit version upgrade.
# Public Maven artifact is ~93MB; must pass the original historical SHA256 before use.
if [ -z "$AAR" ]; then
  mkdir -p "$WORK/deps"
  AAR="$WORK/deps/libvlc-all-3.7.6.aar"
  python3 - "$AAR" "$AAR_PIN" <<'GPOS_FETCH_PINNED_VLC' || hold 'pinned VLC 3.7.6 unavailable; no original files modified'
import hashlib,pathlib,shutil,sys,urllib.request,zipfile
out=pathlib.Path(sys.argv[1]);expected=sys.argv[2]
if out.exists() or out.is_symlink():raise SystemExit('AAR_HOLD=exclusive private target not empty')
if shutil.disk_usage(out.parent).free<360*1024*1024:raise SystemExit('AAR_HOLD=insufficient private disk space (360MiB required)')
url='https://repo.maven.apache.org/maven2/org/videolan/android/libvlc-all/3.7.6/libvlc-all-3.7.6.aar'
print('CDU_TOOL002_AAR=FETCH_PINNED_VIDEOLAN_PRIVATE_BUILD_INGREDIENT',flush=True)
try:
 req=urllib.request.Request(url,headers={'User-Agent':'GPOS-CDU-Test-Bakery/1'})
 with urllib.request.urlopen(req,timeout=150) as response,out.open('xb') as fp:
  if response.status!=200 or response.geturl()!=url:raise ValueError('unexpected HTTPS response/redirect')
  h=hashlib.sha256();size=0
  while True:
   block=response.read(1024*256)
   if not block:break
   size+=len(block)
   if size>105_000_000:raise ValueError('AAR exceeds bounded size')
   h.update(block);fp.write(block)
 if size<70_000_000 or h.hexdigest()!=expected:raise ValueError('original libVLC 3.7.6 SHA pin mismatch')
 with zipfile.ZipFile(out) as z:
  expected_members={'classes.jar','jni/arm64-v8a/libc++_shared.so','jni/arm64-v8a/libvlc.so','jni/arm64-v8a/libvlcjni.so'}
  if not expected_members.issubset(z.namelist()) or z.testzip() is not None:raise ValueError('libVLC AAR missing JNI/class payload or bad CRC')
 print('CDU_TOOL002_AAR=OFFICIAL_376_SHA256_AND_ZIP_PASS',flush=True)
except Exception as exc:
 print('CDU_TOOL002_AAR_HOLD='+str(exc),file=sys.stderr)
 try:out.unlink()
 except FileNotFoundError:pass
 raise SystemExit(69)
GPOS_FETCH_PINNED_VLC
fi
[ -f "$AAR" ] && [ -s "$AAR" ] && [ ! -L "$AAR" ] || hold 'pinned libVLC AAR not available'
# If the official SDK35 JAR contains platform resources it can be passed directly to
# `aapt2 link -I`, per the Android Developers AAPT2 command-line documentation.
# This avoids the unrelated/missing Termux $PREFIX/share/aapt/android.jar shim.
# If no previously installed SDK35 is found, reuse the proven KeyGen official-source method.
# Download only into this NEW private scratch (no user-visible ZIP and no persistent Termux upgrade).
# Official Google Android 35 r02 archive SHA1 is pinned to the already established KeyGen launcher contract.
if [ -z "$API" ]; then
  printf 'CDU_BAKE_SDK35=NOT_FOUND_IN_EXISTING_GPOS_SHELVES\n'
  API="$WORK/sdk35/android.jar"
  mkdir -p "$WORK/sdk35"
  python3 - "$WORK/sdk35" <<'GPOS_FETCH_OFFICIAL_SDK35' || hold 'official Android35 platform download or hash validation failed'
import hashlib,os,pathlib,shutil,sys,urllib.request,zipfile
out=pathlib.Path(sys.argv[1]);out.mkdir(exist_ok=True)
if shutil.disk_usage(out).free<240*1024*1024:raise SystemExit('SDK35_HOLD=insufficient private disk space')
uri='https://dl.google.com/android/repository/platform-35_r02.zip'
expected='0988cacad01b38a18a47bac14a0695f246bc76c1b06c0eeb8eb0dc825ab0c8e0'
archive=out/'platform-35_r02.zip'
print('CDU_BAKE_SDK35=FETCH_OFFICIAL_GOOGLE_ARCHIVE_IN_PRIVATE_SCRATCH',flush=True)
try:
 request=urllib.request.Request(uri,headers={'User-Agent':'GPOS-CDU-Test-Bakery/1'})
 with urllib.request.urlopen(request,timeout=60) as response, archive.open('xb') as fp:
  total=0
  h=hashlib.sha1()
  while True:
   block=response.read(1024*256)
   if not block:break
   total+=len(block)
   if total>70_000_000:raise ValueError('official SDK35 archive exceeds 70MB bound')
   h.update(block);fp.write(block)
 if total<30_000_000 or h.hexdigest()!=expected:raise ValueError('official SDK35 archive SHA1 mismatch')
 with zipfile.ZipFile(archive) as z:
  members=[x for x in z.infolist() if x.filename.endswith('/android.jar') and not x.is_dir()]
  if len(members)!=1:raise ValueError('SDK35 archive has unexpected android.jar count')
  jar=out/'android.jar'
  with z.open(members[0]) as inp,jar.open('xb') as dst:shutil.copyfileobj(inp,dst)
 with zipfile.ZipFile(jar) as z:
  if jar.stat().st_size<1_000_000 or 'android/app/Activity.class' not in z.namelist() or z.testzip() is not None:raise ValueError('invalid official Android35 jar')
 print('CDU_BAKE_SDK35=OFFICIAL_GOOGLE_SHA1_PIN_PASS',flush=True)
except Exception as exc:
 print('CDU_BAKE_SDK35_HOLD='+str(exc),file=sys.stderr)
 raise SystemExit(69)
finally:
 if archive.exists():archive.unlink()
GPOS_FETCH_OFFICIAL_SDK35
fi
[ -f "$API" ] && [ -s "$API" ] && [ ! -L "$API" ] || hold 'qualified official Android35 compilation jar not present'
RESOURCE_JAR="$API"
# AAPT2 will link with the identical official SDK35 jar used for Java/D8, no Termux alternate resource JAR.
python3 - "$RESOURCE_JAR" <<'GPOS_CHECK_RESOURCE_JAR' || hold 'official SDK35 resource table not in qualified compilation jar'
import sys,zipfile
with zipfile.ZipFile(sys.argv[1]) as z:
 names=set(z.namelist())
 if 'resources.arsc' not in names or 'android/app/Activity.class' not in names:raise SystemExit(1)
GPOS_CHECK_RESOURCE_JAR
printf 'CDU_TOOL002_RESOURCE_JAR=REUSED_OFFICIAL_ANDROID35\n'
printf 'CDU_TOOL002_PRECOMPILE=PASS tools+source+libVLC+SDK35+resources+zipalign\n'
cp -a "$PROJECT/." "$WORK/project/"
# TOOL002 T2-A04/A05 / Jenny+Jerry: recovered original CODE16 contains a missing
# UI Forge trial reference drawable. Do NOT manufacture an image or alter the
# original carrier/approved CDU visual layout. The test-only, private build
# adds one alias to an EXISTING CDU background so javac can compile the dormant,
# non-exported Forge activity; it is not proof of original Forge visual fidelity.
# The physical APK remains held for Owner installation approval and UI QA.
FORGE_ALIAS="$WORK/project/res/values/cdu_test_forge_reference_alias.xml"
[ ! -e "$FORGE_ALIAS" ] && [ ! -L "$FORGE_ALIAS" ] || hold 'exclusive TEST fallback resource path occupied'
cat > "$FORGE_ALIAS" <<'GPOS_TEST_FORGE_REF_ALIAS'
<?xml version="1.0" encoding="utf-8"?>
<resources>
  <!-- TEST-only fallback: original ui_forge_player_ref.webp unavailable/corrupt. -->
  <drawable name="ui_forge_player_ref">@drawable/cdu_background</drawable>
</resources>
GPOS_TEST_FORGE_REF_ALIAS
printf 'CDU_TOOL002_FORGE_BACKGROUND=TEST_ONLY_ALIAS_DORMANT_ACTIVITY_ORIGINAL_ART_NOT_RECOVERED\n'
# Use existing original AAR only as a READ-ONLY input. Extract in our unique disposable workspace.
unzip -p "$AAR" classes.jar > "$WORK/libvlc.jar"
[ -s "$WORK/libvlc.jar" ] || hold 'libVLC classes.jar absent'
for so in libc++_shared.so libvlc.so libvlcjni.so; do
  unzip -p "$AAR" "jni/arm64-v8a/$so" > "$WORK/native/lib/arm64-v8a/$so" || hold "AAR native lib absent $so"
  [ -s "$WORK/native/lib/arm64-v8a/$so" ] || hold "AAR native lib empty $so"
done
unzip -q "$AAR" 'assets/*' -d "$WORK/aar" || hold 'AAR asset extraction failed'
# Android resource link: the original API35 build recipe, but with entirely isolated output.
aapt2 compile --dir "$WORK/project/res" -o "$WORK/apk/compiled-res.zip"
LINK=(aapt2 link -o "$WORK/apk/base.apk" -I "$RESOURCE_JAR" --manifest "$WORK/project/AndroidManifest.xml" --java "$WORK/gen" --min-sdk-version 23 --target-sdk-version 35 "$WORK/apk/compiled-res.zip")
if [ -d "$WORK/aar/assets" ]; then LINK+=(-A "$WORK/aar/assets"); fi
"${LINK[@]}"
# TOOL002 T2-A04: check Java resource symbols against ACTUAL aapt2-generated R.java
# rather than trusting hand-counted XML names. A missing symbol fails once with
# a complete report before javac, avoiding another unexpected compiler miss.
python3 - "$WORK/project/src" "$WORK/gen" <<'GPOS_T2_GENERATED_R_GUARD' || hold 'generated Android R.java symbols do not cover source references'
import pathlib,re,sys
src=pathlib.Path(sys.argv[1]);gen=pathlib.Path(sys.argv[2]);rfiles=list(gen.rglob('R.java'))
if len(rfiles)!=1:
 print('CDU_TOOL002_R_GUARD_HOLD=EXPECTED_ONE_GENERATED_R',file=sys.stderr);raise SystemExit(69)
r=rfiles[0].read_text(encoding='utf-8',errors='replace')
blocks={}
for match in re.finditer(r'public\s+static\s+final\s+class\s+(\w+)\s*\{([^{}]*)\}',r,re.S):
 kind=match.group(1);body=match.group(2)
 blocks[kind]=set(re.findall(r'\b(?:int|int\[\])\s+(\w+)\s*(?:=|;)',body))
refs=set()
for f in src.rglob('*.java'):
 data=re.sub(r'(?m)^\s*//.*$','',f.read_text(encoding='utf-8'))
 for kind,key in re.findall(r'(?<!android\.)\bR\.(\w+)\.(\w+)\b',data):
  refs.add((kind,key))
missing=sorted((kind,key) for kind,key in refs if key not in blocks.get(kind,set()))
if missing:
 for kind,key in missing:print(f'CDU_TOOL002_MISSING_R_SYMBOL={kind}.{key}',file=sys.stderr)
 raise SystemExit(69)
print('CDU_TOOL002_GENERATED_R_GUARD=PASS',len(refs),'symbols',flush=True)
GPOS_T2_GENERATED_R_GUARD
mapfile -d '' SOURCES < <(find "$WORK/project/src" "$WORK/gen" -name '*.java' -type f -print0)
[ "${#SOURCES[@]}" -ge 16 ] || hold 'Java sources missing after resource link'
javac -encoding UTF-8 -Xlint:-options --release 8 -classpath "$API:$WORK/libvlc.jar" -d "$WORK/classes" "${SOURCES[@]}"
mapfile -d '' CLASSFILES < <(find "$WORK/classes" -name '*.class' -type f -print0)
[ "${#CLASSFILES[@]}" -gt 0 ] || hold 'no compiled classes'
d8 --lib "$API" --min-api 23 --output "$WORK/dex" "${CLASSFILES[@]}" "$WORK/libvlc.jar"
[ -s "$WORK/dex/classes.dex" ] || hold 'classes.dex absent'
cp "$WORK/apk/base.apk" "$WORK/apk/with-dex.apk"
(
  cd "$WORK/dex"
  mapfile -d '' dexfiles < <(find . -maxdepth 1 -name 'classes*.dex' -type f -print0)
  [ "${#dexfiles[@]}" -gt 0 ] || exit 70
  jar uf "$WORK/apk/with-dex.apk" "${dexfiles[@]}"
)
(
  cd "$WORK/native"
  jar uf "$WORK/apk/with-dex.apk" lib/arm64-v8a/libc++_shared.so lib/arm64-v8a/libvlc.so lib/arm64-v8a/libvlcjni.so
)
zipalign -f -p 4 "$WORK/apk/with-dex.apk" "$WORK/apk/aligned.apk"
# TEST-only signer continuity: a NEW isolated private identity, NEVER the original media keystore.
# It is created once for CDU TEST and reused so a later TEST build can update the TEST app.
# Do not upload/export this keystore, do not use it for production or the installed code16 player.
TEST_KEY_DIR="$WORK_ROOT/CDU_Test_Signer"
[ ! -L "$TEST_KEY_DIR" ] || hold 'TEST signer dir symlink'
mkdir -p "$TEST_KEY_DIR"
TEST_KEY="$TEST_KEY_DIR/cdu-test-only.jks"
if [ -e "$TEST_KEY" ]; then
  [ -f "$TEST_KEY" ] && [ ! -L "$TEST_KEY" ] || hold 'TEST signer identity not a regular file'
else
  keytool -genkeypair -noprompt -keystore "$TEST_KEY" -storepass android -keypass android \
    -alias cdutest -dname 'CN=GPOS CDU TEST ONLY,O=GPOS,C=CA' -keyalg RSA -keysize 2048 -validity 3650 >/dev/null 2>&1
fi
keytool -list -keystore "$TEST_KEY" -storepass android -alias cdutest >/dev/null 2>&1 || hold 'TEST signer admission refused'
FINAL="$WORK/out/CDU-Media-Player-v0.1-TEST.apk"
apksigner sign --ks "$TEST_KEY" --ks-pass pass:android --key-pass pass:android --ks-key-alias cdutest --out "$FINAL" "$WORK/apk/aligned.apk"
apksigner verify --verbose "$FINAL"
BADGING="$(aapt2 dump badging "$FINAL")"
printf '%s\n' "$BADGING" | grep -q "package: name='com.gpos.mediaplayer.cdu' versionCode='1'" || hold 'signed APK wrong package/version'
printf '%s\n' "$BADGING" | grep -q "launchable-activity: name='com.gpos.mediaplayer.cdu.MainActivity'" || hold 'signed APK missing launcher'
for file in classes.dex lib/arm64-v8a/libvlc.so lib/arm64-v8a/libvlcjni.so lib/arm64-v8a/libc++_shared.so;do
  unzip -Z1 "$FINAL" | grep -Fxq "$file" || hold "signed APK missing payload $file"
done
APK_HASH="$(sha256sum "$FINAL" | cut -d' ' -f1)"
# Existing owner-visible shelves; no writes to RELEASED/ARCHIVE/INSTALLED or installed packages.
VISIBLE="$HOME/storage/shared/GPOS"
for parent in "$HOME/storage" "$HOME/storage/shared" "$VISIBLE" "$VISIBLE/APKs" "$VISIBLE/APKs/TEST";do
  [ -d "$parent" ] && [ ! -L "$parent" ] || hold "existing GPOS visible parent unavailable or symlink: $parent"
done
DEST="$VISIBLE/APKs/TEST/CDUMediaPlayer"
mkdir -p "$DEST"
[ ! -L "$DEST" ] || hold 'TEST destination symlink'
INBOX="$VISIBLE/Downloads"
[ -d "$INBOX" ] && [ ! -L "$INBOX" ] || hold 'canonical GPOS Downloads unavailable'
NAME="CDU-Media-Player-v0.1-TEST-${APK_HASH:0:12}.apk"
# Exclusive no-overwrite delivery, checksum checked; only exact newly created files removed on failure.
python3 - "$FINAL" "$DEST/$NAME" "$INBOX/$NAME" "$APK_HASH" <<'PY' || hold 'owner-visible TEST delivery failed'
import hashlib,os,pathlib,shutil,sys
source=pathlib.Path(sys.argv[1]); outputs=[pathlib.Path(s) for s in sys.argv[2:4]]; expected=sys.argv[4]
if hashlib.sha256(source.read_bytes()).hexdigest()!=expected:raise SystemExit('HASH_CHANGED_IN_SCRATCH')
created=[]
try:
 for p in outputs:
  fd=os.open(str(p),os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600)
  created.append(p)
  with os.fdopen(fd,'wb') as out,source.open('rb') as src:
   shutil.copyfileobj(src,out,1024*1024);out.flush();os.fsync(out.fileno())
  if hashlib.sha256(p.read_bytes()).hexdigest()!=expected:raise ValueError('COPY_SHA_MISMATCH')
except Exception:
 for p in created:
  try:p.unlink()
  except OSError:pass
 raise
print('CDU_SHELVES_HASH_MATCH',len(created))
PY
# A receipt, not a claim of install/playback; signed TEST only.
printf 'CDU_TEST_NATIVE_APK=PASS\nPACKAGE=com.gpos.mediaplayer.cdu\nVERSION_CODE=1\nSIGNER=CDU_PRIVATE_TEST_ONLY_REUSED\nAPK_SHA256=%s\nTEST_SHELF=%s\nINSTALLER_SHELF=%s\nINSTALL=NOT_RUN\nPLAYBACK=NOT_TESTED\n' \
  "$APK_HASH" "$DEST/$NAME" "$INBOX/$NAME" | tee "$WORK/out/CDU_TEST_BAKE_RECEIPT.txt"
printf 'CDU_BAKE_WORKSPACE=%s\n' "$WORK"
