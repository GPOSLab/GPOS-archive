#!/data/data/com.termux/files/usr/bin/bash
# GPOS Froggy v0.2 --- one bounded CODE16-derived TEST upgrade bake.
# Exact v0.2 source embedded below as a hash-pinned input; NO separate ZIP download.
# Source LKG/original/media/Signer remain untouched. TEST APK STAGED only, NOT installed.
# Requires the existing Froggy TEST signer and exact previous signed v0.1 APK.
# No GPOS cloud function changes, no secret export, no new signing identity.
set -euo pipefail
umask 077
hold(){ printf 'FROGGY_BAKE_HOLD=%s\n' "$*" >&2; exit 69; }
[ "$#" -eq 0 ] || hold 'no arguments expected: source already hash-pinned inside script'
command -v python3 >/dev/null || hold 'python3 missing in existing Termux'
command -v sha256sum >/dev/null || hold 'sha256sum missing'
command -v unzip >/dev/null || hold 'unzip missing'
command -v jar >/dev/null || hold 'jar missing'
MISSING_COMMANDS=()
for c in aapt2 javac d8 apksigner keytool; do
  command -v "$c" >/dev/null || MISSING_COMMANDS+=("$c")
done
[ "${#MISSING_COMMANDS[@]}" -eq 0 ] || hold "existing compiler commands missing: ${MISSING_COMMANDS[*]}"
BUILDER="$HOME/GPOS/Builder/APKBuilder"
ORIGINAL_AAR="$HOME/GPOS/Projects/GPOSMediaPlayer/deps/libvlc-all-3.7.6.aar"
AAR_PIN='6b438ab75eb3b307d9699f4594c043f46b0a9a697521bd03729c02c0a400eb8a'
AAR=""
if [ -e "$ORIGINAL_AAR" ] || [ -L "$ORIGINAL_AAR" ]; then
  [ -f "$ORIGINAL_AAR" ] && [ ! -L "$ORIGINAL_AAR" ] && [ -s "$ORIGINAL_AAR" ] || hold 'original libVLC path unsafe or empty'
  [ "$(sha256sum "$ORIGINAL_AAR" | cut -d' ' -f1)" = "$AAR_PIN" ] || hold 'original libVLC AAR historical SHA mismatch'
  unzip -tqq "$ORIGINAL_AAR" || hold 'original libVLC AAR CRC mismatch'
  AAR="$ORIGINAL_AAR"
  printf 'FROGGY_REUSED_ORIGINAL_LIBVLC=PIN_VERIFIED\n'
fi
# Prefer existing scratch AAR from the successful v0.1 bake. No refetch if pinned copy exists.
if [ -z "$AAR" ];then
  for candidate in "$HOME"/GPOS/LilBaker/CDU_TEST_ONE_BUN_*/deps/libvlc-all-3.7.6.aar;do
    [ -e "$candidate" ] || continue
    [ -f "$candidate" ] && [ ! -L "$candidate" ] || hold 'prior libVLC scratch candidate unsafe'
    if [ "$(sha256sum "$candidate" | cut -d' ' -f1)" = "$AAR_PIN" ] && unzip -tqq "$candidate";then
      AAR="$candidate"
      printf 'FROGGY_REUSED_PRIOR_TEST_LIBVLC=PIN_VERIFIED\n'
      break
    fi
  done
fi
API=""
for candidate in \
  "$BUILDER/cache/android-api35-official.jar" \
  "$HOME/GPOS/LilBaker_KeyGen/sdk/platforms/android-35/android.jar" \
  "$HOME/GPOS/AndroidSDK/platforms/android-35/android.jar" \
  "$HOME/android-sdk/platforms/android-35/android.jar" \
  "$HOME/sdk/platforms/android-35/android.jar"; do
  [ -e "$candidate" ] || continue
  [ -f "$candidate" ] && [ ! -L "$candidate" ] || hold 'SDK35 candidate unsafe'
  if python3 - "$candidate" <<'GPOS_CHECK_EXISTING_SDK35'
import os,sys,zipfile
f=sys.argv[1]
if os.path.getsize(f)<1_000_000:raise SystemExit(40)
with zipfile.ZipFile(f) as z:
 if 'android/app/Activity.class' not in z.namelist() or z.testzip() is not None:raise SystemExit(41)
GPOS_CHECK_EXISTING_SDK35
  then
    API="$candidate"
    printf 'FROGGY_REUSE_EXISTING_SDK35=%s\n' "$candidate"
    break
  fi
  hold 'SDK35 prior jar corrupt; no silent alternate'
done
# Mandatory installed TEST lineage proof, before any build/signing.
TEST_KEY="$HOME/GPOS/LilBaker/CDU_Test_Signer/cdu-test-only.jks"
[ -f "$TEST_KEY" ] && [ ! -L "$TEST_KEY" ] || hold 'prior Froggy TEST signer MISSING; do not generate a new key'
keytool -list -keystore "$TEST_KEY" -storepass android -alias cdutest >/dev/null 2>&1 || hold 'existing Froggy TEST signer inaccessible'
VISIBLE="$HOME/storage/shared/GPOS"
PRIOR_NAME="CDU-Media-Player-v0.1-TEST-7ec5c0bf238b.apk"
PRIOR=""
for prior_candidate in "$VISIBLE/APKs/TEST/CDUMediaPlayer/$PRIOR_NAME" "$VISIBLE/Downloads/$PRIOR_NAME";do
  [ -e "$prior_candidate" ] || continue
  [ -f "$prior_candidate" ] && [ ! -L "$prior_candidate" ] || hold 'prior APK path unsafe'
  PRIOR="$prior_candidate"; break
done
[ -n "$PRIOR" ] || hold 'prior exact signed v0.1 TEST APK missing; do not guess signer lineage'
PRIOR_SHA='7ec5c0bf238bb4fffdf89eb3bba9cf07b1ad94d4384c98e30333150cd2b92a04'
[ "$(sha256sum "$PRIOR" | cut -d' ' -f1)" = "$PRIOR_SHA" ] || hold 'prior signed TEST APK SHA mismatch'
# KeyGen FIX v5 learning: apksigner on Grandma may print "V3.0 Signer:"
# instead of "Signer #1 certificate SHA-256 digest:". Parse either recognized
# line only; reject zero, malformed or conflicting multiple certificate digests.
extract_apk_signer_sha256() {
  apksigner verify --min-sdk-version 28 --print-certs "$1" | python3 -c '
import re,sys
lines=sys.stdin.read().splitlines();certs=[]
for line in lines:
 line=line.strip()
 if not re.match(r"^(?:Signer #\d+ certificate SHA-256 digest:|V[23](?:\.\d+)? Signer:)",line,re.I):continue
 vals=re.findall(r"(?<![0-9a-fA-F])([0-9a-fA-F]{64})(?![0-9a-fA-F])",line)
 if len(vals)!=1:raise SystemExit("CERT_PARSE_AMBIGUOUS")
 certs.append(vals[0].lower())
if not certs or len(set(certs))!=1:raise SystemExit("CERT_MISSING_OR_CONFLICT")
print(certs[0])'
}
ORIGINAL_CERT="$(extract_apk_signer_sha256 "$PRIOR")" || hold 'prior TEST APK signer parsing failed (do not sign)'
[ "${#ORIGINAL_CERT}" -eq 64 ] || hold 'prior TEST certificate SHA256 malformed'
printf 'FROGGY_PRIOR_APK_CERT_AND_HASH=PASS\n'
# Existing GPOS private Scratch; never stage in the old original project or normal Android Downloads.
WORK_ROOT="$HOME/GPOS/LilBaker"
[ -d "$HOME/GPOS" ] && [ ! -L "$HOME/GPOS" ] || hold 'private GPOS root unavailable'
if [ -e "$WORK_ROOT" ] && [ -L "$WORK_ROOT" ]; then hold 'LilBaker path is symlink'; fi
mkdir -p "$WORK_ROOT"
WORK="$(mktemp -d "$WORK_ROOT/FROGGY_V02_ONE_BUN_XXXXXXXX")"
[ -n "$WORK" ] && [ -d "$WORK" ] || hold 'private scratch creation failed'
mkdir -p "$WORK/project" "$WORK/classes" "$WORK/dex" "$WORK/native/lib/arm64-v8a" "$WORK/apk" "$WORK/gen" "$WORK/aar" "$WORK/out"
# Decode the exact exported Library ZIP, verify its fingerprint and ALL source member hashes.
SOURCE_ZIP="$WORK/source-froggy-v02.zip"
python3 - "$0" "$SOURCE_ZIP" <<'GPOS_FROGGY_EMBEDDED_ADMISSION' || hold 'Froggy v0.2 embedded source SHA or admission failed'
import sys,pathlib,hashlib,base64,zipfile,io
script=pathlib.Path(sys.argv[1]).read_bytes()
a=b'\n__GPOS_FROGGY_ZIP_BEGIN__\n';b=b'\n__GPOS_FROGGY_ZIP_END__\n'
if script.count(a)!=1 or script.count(b)!=1:raise SystemExit('SOURCE_BOUNDARY_INVALID')
raw=base64.b64decode(script.split(a)[1].split(b)[0].replace(b'\n',b''),validate=True)
expected='0101e348024524bc003b225fc035c4072589a629e1cba37d42dc261d73f6ea56'
if hashlib.sha256(raw).hexdigest()!=expected:raise SystemExit('SOURCE_SHA_MISMATCH')
with zipfile.ZipFile(io.BytesIO(raw)) as z:
 if z.testzip():raise SystemExit('SOURCE_CRC_FAILURE')
 if any(n.startswith('/') or '..' in pathlib.PurePosixPath(n).parts or n.startswith('\\') for n in z.namelist()):raise SystemExit('UNSAFE_MEMBER')
pathlib.Path(sys.argv[2]).write_bytes(raw)
print('FROGGY_SOURCE_BUNDLE_HASH_CRC=PASS')
GPOS_FROGGY_EMBEDDED_ADMISSION
python3 - "$SOURCE_ZIP" "$WORK/project" <<'GPOS_FROGGY_EXTRACT' || hold 'Froggy v0.2 source file manifest failure'
import json,hashlib,pathlib,sys,zipfile,xml.etree.ElementTree as ET
zf=zipfile.ZipFile(sys.argv[1]);out=pathlib.Path(sys.argv[2]);receipt=json.loads(zf.read('FROGGY_V02_SOURCE_RECEIPT.json'))
if receipt.get('package')!='com.gpos.mediaplayer.cdu' or receipt.get('candidate_version_code')!=2:raise SystemExit('WRONG_RECEIPT_ID')
expected=receipt['file_manifest'];entries={}
for n in zf.namelist():
 if not n.startswith('source/CDUMediaPlayerTEST/') or n.endswith('/'):continue
 rel=n.removeprefix('source/CDUMediaPlayerTEST/')
 entries[rel]={'size':len(zf.read(n)),'sha256':hashlib.sha256(zf.read(n)).hexdigest()}
if expected!=entries:raise SystemExit('SOURCE_MEMBER_HASH_MISMATCH')
for rel in entries:
 dest=out/rel;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(zf.read('source/CDUMediaPlayerTEST/'+rel))
root=ET.parse(out/'AndroidManifest.xml').getroot();A='{http://schemas.android.com/apk/res/android}'
if root.get('package')!='com.gpos.mediaplayer.cdu' or root.get(A+'versionCode')!='2':raise SystemExit('NOT_FROGGY_V2')
if not (out/'res/values/froggy_test_missing_drawable_alias.xml').exists():raise SystemExit('ORIGINAL_MISSING_DRAWABLE_ALIAS_ABSENT')
if len(list((out/'src/com/gpos/mediaplayer/cdu').glob('*.java')))!=19:raise SystemExit('WRONG_SOURCE_CLASSES')
print('FROGGY_PROTECTED_SOURCE_MEMBERS=PASS',len(expected))
GPOS_FROGGY_EXTRACT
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
# No extra generated drawable alias: it already exists exactly once in the verified v0.2 source.
printf 'FROGGY_UI_FORGE_DORMANT_TEST_ALIAS=SOURCE_PINNED\n'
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
[ "${#SOURCES[@]}" -ge 19 ] || hold 'Java sources missing after resource link'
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
# Reuse *only* the existing Froggy v0.1 TEST signer. No generation, reset or key export.
[ -f "$TEST_KEY" ] && [ ! -L "$TEST_KEY" ] || hold 'existing Froggy TEST signer disappeared'
FINAL="$WORK/out/Froggy-Green-v0.2-TEST.apk"
apksigner sign --ks "$TEST_KEY" --ks-pass pass:android --key-pass pass:android --ks-key-alias cdutest --out "$FINAL" "$WORK/apk/aligned.apk"
apksigner verify --verbose "$FINAL" || hold 'v0.2 APK signature verification refused'
NEW_CERT="$(extract_apk_signer_sha256 "$FINAL")" || hold 'v0.2 certificate parsing failed'
[ "${#NEW_CERT}" -eq 64 ] && [ "$NEW_CERT" = "$ORIGINAL_CERT" ] || hold 'v0.2 signer differs from the v0.1 TEST lineage'
BADGING="$(aapt2 dump badging "$FINAL")"
printf '%s\n' "$BADGING" | grep -q "package: name='com.gpos.mediaplayer.cdu' versionCode='2'" || hold 'signed APK wrong package/version'
printf '%s\n' "$BADGING" | grep -q "launchable-activity: name='com.gpos.mediaplayer.cdu.MainActivity'" || hold 'signed APK has no launcher'
for file in classes.dex lib/arm64-v8a/libvlc.so lib/arm64-v8a/libvlcjni.so lib/arm64-v8a/libc++_shared.so;do
  unzip -Z1 "$FINAL" | grep -Fxq "$file" || hold "signed APK missing $file"
done
APK_HASH="$(sha256sum "$FINAL" | cut -d' ' -f1)"
# Only the existing visible GPOS TEST and Downloads shelves. No installation, no overwrite.
for parent in "$HOME/GPOS" "$HOME/storage" "$HOME/storage/shared" "$VISIBLE" "$VISIBLE/APKs" "$VISIBLE/APKs/TEST" "$VISIBLE/APKs/TEST/CDUMediaPlayer" "$VISIBLE/Downloads";do
  [ -d "$parent" ] && [ ! -L "$parent" ] || hold "existing visible shelf parent unavailable or symlink: $parent"
done
NAME="Froggy-Green-v0.2-TEST-${APK_HASH:0:12}.apk"
python3 - "$FINAL" "$VISIBLE/APKs/TEST/CDUMediaPlayer/$NAME" "$VISIBLE/Downloads/$NAME" "$APK_HASH" <<'GPOS_FROGGY_SAFE_STAGE' || hold 'TEST shelf delivery failed'
import hashlib,os,pathlib,shutil,sys
src=pathlib.Path(sys.argv[1]);outputs=[pathlib.Path(x) for x in sys.argv[2:4]];expected=sys.argv[4]
def digest(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for c in iter(lambda:f.read(1024*1024),b''):h.update(c)
 return h.hexdigest()
if digest(src)!=expected:raise SystemExit('SOURCE_APK_CHANGED')
created=[];reused=[]
try:
 for p in outputs:
  if p.is_symlink() or (p.exists() and (not p.is_file() or digest(p)!=expected)):
   raise RuntimeError('DESTINATION_OCCUPIED_UNSAFE:'+str(p))
  if p.exists():reused.append(p);continue
  fd=os.open(p,os.O_CREAT|os.O_EXCL|os.O_WRONLY|(getattr(os,'O_NOFOLLOW',0)),0o600)
  created.append(p)
  with os.fdopen(fd,'wb') as out,src.open('rb') as inp:
   shutil.copyfileobj(inp,out,1024*1024);out.flush();os.fsync(out.fileno())
  if digest(p)!=expected:raise RuntimeError('COPY_SHA_MISMATCH')
except BaseException:
 for p in created:
  try:p.unlink()
  except OSError:pass
 raise
print('FROGGY_TEST_SHELVES_SHA256_MATCH=2')
print('FROGGY_TEST_SHELVES_REUSED='+str(len(reused)))
GPOS_FROGGY_SAFE_STAGE
printf 'FROGGY_V02_NATIVE_APK=PASS\nPACKAGE=com.gpos.mediaplayer.cdu\nVERSION_CODE=2\nSIGNER=EXISTING_CDU_PRIVATE_TEST_ONLY_MATCHES_V01\nAPK_SHA256=%s\nTEST_SHELF=%s\nINSTALLER_SHELF=%s\nINSTALL=NOT_RUN\nEQ_AUDIO=NOT_TESTED\nKEYGEN_PERMANENT_SIGNER=NOT_TESTED\n' \
  "$APK_HASH" "$VISIBLE/APKs/TEST/CDUMediaPlayer/$NAME" "$VISIBLE/Downloads/$NAME" | tee "$WORK/out/FROGGY_V02_TEST_BAKE_RECEIPT.txt"
printf 'FROGGY_BAKE_WORKSPACE=%s\n' "$WORK"
exit 0
__GPOS_FROGGY_ZIP_BEGIN__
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
r7/9avH9D+8Xb3/8/uovj6f3KR5+/82a/H/04M/18XyuLj7h7XZ3ZXXOdvY/X1xD8It/ffH/UEsD
BBQAAAAIAABgZF3q/vk7eAAAAIIAAAAvAAAAc291cmNlL0NEVU1lZGlhUGxheWVyVEVTVC9idWls
ZC1tZWRpYS1wbGF5ZXIuc2glxLEKwjAQBuA9T/FbwdGAg6CDixUcBAfrA1yS0x6kSbkk2sd38Bu+
9coGqvTP52lbWae22JdELrYVtU6SdVRGw37M6K73W39EVnlLoojApWrzVT4M1yQGfJXmmRVBCrnI
AZJw7p8YLo8BPubEHU6bneFFKvYH8wNQSwMEFAAAAAgAAGBkXeO/E+b/AAAAmgEAACYAAABzb3Vy
Y2UvQ0RVTWVkaWFQbGF5ZXJURVNUL2J1aWxkLmdyYWRsZVWQQW7DIBBF9z7FNBsT1UG9QHZpsmkV
S1lWXWAYx6TYIBhkR1XuXkIsuZkFmuGL/3lDIvwE7vGsA6FnpQgB+8bgDpt4LtfwW0AqZT9EoHnI
F9hCkF47gi0MOMJeG2TO2wtK2mlfQdlEbdSmR6XFxhlxRc9DV66fLFx6/VU2IgnV7MdFE6yJhLWg
7pvjhDINbIjGVLAELD6OSzuE2GPtrcQQjpFcJHa6JqCe20gVzD16/xwvrcL0A8dHoWlvPVtk3QLL
8ssW3tb/yO9Fnbdjxj54oQy+TxIdaTuw1aE+nuDzDg11hoa8B2hFWpCCUVMHOGl6ZK/gNTdL7q14
nLfiD1BLAwQUAAAACAAAYGRd1Ec54akAAAAGAQAANgAAAHNvdXJjZS9DRFVNZWRpYVBsYXllclRF
U1QvcmVzL2RyYXdhYmxlL2Flcm9fYXBwX2JnLnhtbE2PwQqDMBBE735F2J5rEkuxiFFKS/8jJFuV
aiKbtPTzG0S0e1rmzSyzdfudRvZBCoN3CmQugKEz3g6uU/COz+MF2iarQ69nZMnrQqWdJT9YBX2M
c8V5MD1OOuSrnhs/cT2/OGHgqwZsXarlkAJCE7XrRoQmY2nqjrQd0MXNuFAFRSn+wlFTvPnRk4KD
uEspyx2alEbaaCmu4rFTdHZDhTiJM/D0Fl/qND9QSwMEFAAAAAgAAGBkXUDIYdvJAAAASAEAADcA
AABzb3VyY2UvQ0RVTWVkaWFQbGF5ZXJURVNUL3Jlcy9kcmF3YWJsZS9idXR0b25fZ3JlZW4ueG1s
TZDdbsMgDEbv+xTIvV4IWTelUUg1VX0QBF6CmpgI6M/jj0Y0ma8sf+dYmPb0nEZ2Rx+sIwmiKIEh
aWcs9RJu8fejhlO3a8OgZmSJpdAoMt5ZI2GIcW44D3rASYUizwvtJq7mK/cYeJ4By02zLJLgUUdF
/YjQ7ViqtvfKWKS4gksq4Vj+c6Py8exG5yXsRV1V4mcLkcw7Ki/iSySP590henfFlXxYE4d0q5k3
W2f1s/4+H6pN1c5T+pyVe73yFiQcXnKCWr4c1P0BUEsDBBQAAAAIAABgZF1fohcQxwAAAEgBAAA5
AAAAc291cmNlL0NEVU1lZGlhUGxheWVyVEVTVC9yZXMvZHJhd2FibGUvYnV0dG9uX25ldXRyYWwu
eG1sTZDBbsMgDIbvfQrknhfCxmGLQqpu2oMg8BLUxESGbnv80Qgl88ny/30Wpr/8LrP4Rk4hkgHV
tCCQXPSBRgP3/PX0Cpfh1KfJrigKS6mz5DkGb2DKee2kTG7CxaamzhsXF2nXm2RMss5A1KbbFhlg
dNnSOCMMJ1GqH9n6gJR3cEsNvLX/3Gw5f8Q5soGzuqpP9X6ESH6PWvWiFAhZd6fM8YY7+RN8nsqt
fj1sV1X9rK9aH6qLTOVzdu7xynsyoB9ygXq5HTT8AVBLAwQUAAAACAAAYGRdpYBrDcoAAABIAQAA
OAAAAHNvdXJjZS9DRFVNZWRpYVBsYXllclRFU1QvcmVzL2RyYXdhYmxlL2J1dHRvbl95ZWxsb3cu
eG1sTZDRbsMgDEXf+xXIe14IadWtUUilTdp/IPAS1MRE4G77/NGIJfOT5XuOhemuP/MkvjAmH0iD
qmoQSDY4T4OGO38+v8K1P3RpNAuKzFJqDbkYvNMwMi+tlMmOOJtUlXllwyzNcpMRkywzEKVp10Ua
Ilo2NEwI/UHk6oZonEfiDVxTDZf6n8sm8nuYQtTw1Cj1oZo9RHJ/kTqpY/0GQpbdiWO44UZ+e8dj
vtUtu22Len45H5vLrtoQKX/Oxj1eeU8aTg85Q51cD+p/AVBLAwQUAAAACAAAYGRdv45PSocAAAC5
AAAAOQAAAHNvdXJjZS9DRFVNZWRpYVBsYXllclRFU1QvcmVzL2RyYXdhYmxlL2NkdV9iYWNrZ3Jv
dW5kLnhtbD2OwQrDIBBE7/kK2Xvd9lYkJv2TILpNpMYNrgn9/AYJPc0wPB7Tj981qYOKRM4WHvoO
irLnEPNsYa/v2xPGoetlcRupk81iXA6FY7Cw1LoZRPELrU70tWvPK7rtg4UErw3UVUwTWSjkq8tz
Ihg6pXrhFMOf8Zy4WHi1RB/26WgOPI9gEwzdD1BLAwQUAAAACAAAYGRdViiWY/EAAAC9AQAANAAA
AHNvdXJjZS9DRFVNZWRpYVBsYXllclRFU1QvcmVzL2RyYXdhYmxlL2NkdV9mcmFtZS54bWxdkMFu
gzAQRO98hbU9FwNNQ4IwURsp/+HaG7ACtmVv2n5+AQGpcrNm3qx3pz79Dj37xhCNswLyNAOGVjlt
bCvgTtfXA5yapI6d9MhG1sZKWh2c0QI6Il9xHlWHg4zpoqfKDVz6Gw8Y+aIBWx7VPEhAQEXStj1C
kzBWKxfsuMNGBanNPQp41x4Yn5F20tDSxsxxAcfs33CSgc6ud0HAS7ErzkX5MNUYxrC6eZlf8o+H
i1avVvaZ77LL+m+k4G64cT9GUzcWNS22TV6C+7I87N/WoJd6anGjerzSctEqkfNPSjBt90x9OSI3
PMqo+Vxik/wBUEsDBBQAAAAIAABgZF3Fh20g8gAAALwBAAA2AAAAc291cmNlL0NEVU1lZGlhUGxh
eWVyVEVTVC9yZXMvZHJhd2FibGUvY2R1X2ljX25leHQueG1sjZExT8MwEIX3/Arr5hKTCqISxWml
MiCUzkgsyLLd2mpiu2cnhX9PAqGRCgOLfffdeyfZr1y/tw3pFQbjLIMsvQWirHDS2AODLu5vVrCu
krJXIjokg9iGgluJzkgGOkZfUBqEVi0P6cRT4VrK/ZGiCnRiQKaiOBsZNYPlnfQz1MocdLymvVFn
7zC+/Fh+j54uRqgSQkrPo76IxuaRR85glz0sclIPZ7Yiu/yrvl9kS1LnI3mdF+9N02xd45DBRow3
FbJ782hajh+zLER0R/Vv4fSC7JrXxqot9wzCqeOo/ho/OzMEg66zwyfSIQr6nUWVfAJQSwMEFAAA
AAgAAGBkXYYXi03SAAAAUgEAADcAAABzb3VyY2UvQ0RVTWVkaWFQbGF5ZXJURVNUL3Jlcy9kcmF3
YWJsZS9jZHVfaWNfcGF1c2UueG1sZZBBT8MwDIXv/RWWz9CsaKhQNR0SHDhsZyQuKEqyJaJNosTr
4N/TQNgkuDzb3/OTJfebj2mEWcdkvePY1CsE7aRX1h04Hml/fYeboepnLclHWJZd6oRT0VvF0RCF
jrEkjZ5EqguvpZ+YCO8s6sQKQyhNd7KKDMebtQoXaLQ9GPpLZ6tPwUd6+Y38t57PQRwqgD4IMuel
PDwJEhx37dUtbJtV0eYetm3WV9g162/YFs3WgrJ3uba34/joRx85PshcmVTHtxDtJOInAlsexH4+
NFRfUEsDBBQAAAAIAABgZF0WrwU0xwAAADABAAA2AAAAc291cmNlL0NEVU1lZGlhUGxheWVyVEVT
VC9yZXMvZHJhd2FibGUvY2R1X2ljX3BsYXkueG1sZY9Bi8IwEIXv/RXDnLuNlRW1NHVh97AHPQte
JCTRhG2TkIx1/fcqVgU9zcw37z149eK/a6HXMVnvOJbFCEE76ZV1e44H2n3McNFkda8l+QgXsUuV
cCp6qzgaolAxlqTRnUjFwAvpOybCH4s6sYEhDEt1tIoMx/GnCk9otN0beqW91cfgI63vlvfX78OI
TQZQB0HmIboeP4IEx9U0n8CynOXlGJbTvJzD5pm1s2377VsfOX7J62RSHbYh2k7EEwK71Ge3/k12
BlBLAwQUAAAACAAAYGRdynn0nfEAAAC7AQAAOgAAAHNvdXJjZS9DRFVNZWRpYVBsYXllclRFU1Qv
cmVzL2RyYXdhYmxlL2NkdV9pY19wcmV2aW91cy54bWyNkTFPwzAQhff8CuvmEOOKohDFKVIZEEpn
JBZk2W5tNbGN7aTw73FEaKTSgenefffuJPvVm8++Q6P0QVtDgRS3gKThVmhzoDDE/U0JmyarR8mj
9SiZTaiYEd5qQUHF6CqMA1eyZ6GYecFtj5k7Yi8DnhmgWVQnLaKisLoTboFK6oOKl3TU8uSsj6+/
K39Hz+dFaDKEaseiOpum5olFRmG3zu9Ru85JiXaknPRDTlaoTTqht+XuXnfd1nbWU3jkU8VcDO/O
6575r8UWordH+W/j/AByyVtt5JY5CuFjYF5eG79YnXLxdjDpD3FKAv9E0WTfUEsDBBQAAAAIAABg
ZF1ZP044xgAAADYBAAA2AAAAc291cmNlL0NEVU1lZGlhUGxheWVyVEVTVC9yZXMvZHJhd2FibGUv
Y2R1X2ljX3N0b3AueG1sZZBBb8IwDIXv/RWWz6OhE6qqqilI24EDnCdxmaIkkIg2iRJT4N+Pig4k
uDzbn/18eM3y0ncw6JisdxyLfI6gnfTKugPHE+1nFS7brBm0JB/hduxSLZyK3iqOhijUjCVpdC9S
PvFc+p6JcGRRJzYxhKmpz1aR4fi5UOEJjbYHQ690sPocfKSff8v7av0wYpsBNEGQeRyNw7cgwXFb
fpSwKapJiwo25ai758e97bov3/nIcSXHyqQ6/YZoexGvCOwWArun0GZ/UEsDBBQAAAAIAABgZF0d
dadUKQEAAGYDAAAyAAAAc291cmNlL0NEVU1lZGlhUGxheWVyVEVTVC9yZXMvZHJhd2FibGUvY2R1
X2tleS54bWzNk9FuwiAYhe99CsKuJ2J1XU3RqNtzLKz8tsQWCPxue/zRhlZjdrWb7bKHj5PTr2m5
++pa8gE+aGsE5fMFJWAqq7SpBb3g6fGZ7razMkALFVpPIm7CRhrlrVaCNohuw1ioGuhkmKd8XtmO
SXdmHgJLGd3OCCk1QkdSsgkoEd5chALELvQXGKjIhUY6uIL9k6A+TpCmbkcqcpX1Jo6fSC+VvgRB
M+UoYRNW9zkYnLihRtAivu7NGo9H21ov6AMvliu+vx6CUePRYs+zxfG2PaC35+vaT62wiS77CWNW
pcuH4iXPi9vLTqpe9kS2cMK0f4zQurs6r+vmnnq3iLZLYOov2aBuUM9699NH+Ceel3mWLQ8/euYr
fuT5Lz0/rfL1+vUvPcco/TPb2TdQSwMEFAAAAAgAAGBkXbL84b0JAQAAcAIAADkAAABzb3VyY2Uv
Q0RVTWVkaWFQbGF5ZXJURVNUL3Jlcy9kcmF3YWJsZS9jZHVfa2V5X2FjdGl2ZS54bWy1kt1OhDAQ
he/3KZp6LeVndZVQNgv4HKZpZ6FZaElb1Me3ECjqhRcmXvbMN9M5J1OcP4YevYGxUiuKkyjGCBTX
QqqW4sld75/wuTwUFnrgThvkcWVzpoTRUlDcOTfmhFjewcBstOoR1wNh440YsGTVcHlAqJAOBrQq
uXXMwevoIQt+ljMTLJTnbMdG2MH5RbHxKzDV9hvlOa6N8ssH0jAhJ0txJkaMSMCs7qUIENe9NhTf
pQ9ZlTTfOGf0bf/3XQrX+VTmYT+bm+PLpUpDc0GWJReTZHYZ7P6Po3bWQbnALWMofo7x13yNqzez
cfaYZnsRlNhKcZNUSfzHHC6n+niqf8vBS+v1lIdPUEsDBBQAAAAIAABgZF1YVWnyzQAAAGUBAAA/
AAAAc291cmNlL0NEVU1lZGlhUGxheWVyVEVTVC9yZXMvZHJhd2FibGUvY2R1X3BsYXlsaXN0X2N1
cnJlbnQueG1sZY/RTsMwDEXf+xWReabphkBb1XTaC/8REq+JlsZR4gGfTyilQuPNss898h1On3MQ
75iLp6hg13YgMBqyPk4Kbnx5PMBpbIbidEJR2Vh6HW0mbxU45tRLWYzDWZd23beGZqnTVWYsct2B
WId+ESnIaFjHKSCMjRCDoRzrDxuVtfW3omBvE8iFKBS83e6GAmUFD/vuqdu9/iKc6Yob8+Etu1qp
Kv7lDufz8eW45pK233U3KOCFFTz/zTGlO1P2k7un3oiZ5h+wqge5lB2bL1BLAwQUAAAACAAAYGRd
pLmPA8wAAABlAQAAQAAAAHNvdXJjZS9DRFVNZWRpYVBsYXllclRFU1QvcmVzL2RyYXdhYmxlL2Nk
dV9wbGF5bGlzdF9zZWxlY3RlZC54bWxlj9FuwjAMRd/7FZF5XkNRx0bVFIk/yZLQRKRxlBjY5y90
pZrYm2Wfe+TbH78nz24mZYdBQFNvgZmgULswCrjS+e0TjkPVZyujYYUNuZNBJ3RagCWKHedZWTPJ
XC/7WuHEZbzwZDJfdsCWoZtFApJRJMPoDQwVY73CFMoPK5WkdtcsYKcj8JnI6J1e7wo9JgGb5mPX
NocnQgkvZmXuTpMtlYriX6497fftMxelftRdIW/OJOD9b44wvpiSG+0r9YVEOP2CRd3zuexQ/QBQ
SwMEFAAAAAgAAGBkXRZUAiblAAAAnwEAADUAAABzb3VyY2UvQ0RVTWVkaWFQbGF5ZXJURVNUL3Jl
cy9kcmF3YWJsZS9jZHVfc2NyZWVuLnhtbF2QQW7DIBBF9z4Fmq5rSGJVsWWcRdSDUJjYKDYgmDQ9
fm0Lu1F36M2bz+i3l59pZN8Yk/VOwqEUwNBpb6zrJTzo9n6GS1e0aVAB2ey61ChnordGwkAUGs6T
HnBSqcy81H7iKtx5xMQzA5YfzRokIaIm5foRoSsYa7WPbr5ht6Iy9pEkVCYA46vSLwwd7c66LqEW
L+GkIl396KOEN1EfavH5N0Rn9tFRnEW1JSeK/o6797SGhrmK5euN6bx4un6ISmyLQZmlp90a8Ub5
5g2RDxJOryTafvhvfXkiP2Vxzm75WlNX/AJQSwMEFAAAAAgAAGBkXc7LqfDCAAAAQgEAADQAAABz
b3VyY2UvQ0RVTWVkaWFQbGF5ZXJURVNUL3Jlcy9kcmF3YWJsZS9jZHVfdGh1bWIueG1sZY/RbsIw
DEXf+xWR97yGVutAVVOE0D4kSkwT0cZVHAbi6+mqUpD2Zl2d42s3+9vQi1+M7CkoKPINCAyGrA+d
gks6fe5g32YNOz2imNjAtQ42krcKXEpjLSUbh4PmfMlzQ4PU41lGZLlkIJahnhcpiGiSDl2P0GZC
NOzvuCJXb5NTsLPjS3PoO5emA8u/VM6SoRimw1cmausvrOANYeq9XQFDPUUFH8ftT3koViZFOv9r
L97bn2JVfldf1Sw2cv6kzR5QSwMEFAAAAAgAAGBkXeJdhCmqAAAAJQEAAD0AAABzb3VyY2UvQ0RV
TWVkaWFQbGF5ZXJURVNUL3Jlcy9kcmF3YWJsZS9jZHVfdHJhbnNwb3J0X25leHQueG1sdc/BDoIw
DAbgO0+x9A7Tk4Zs4JuQuVXWAINsReHtNQY10Xhrvrb5W1UvQy+uGBONQcO+2IHAYEdHodUw8yU/
Ql1lqjcrxrynxOKxEFJpgosjOQ2eeSqlTNbjYFKxeWHHQZqpkxGT3AyqTAhFjIPYpHTR3My5Rw2n
Vymtm5sOVxDyd76N5kq8arAYGCO8Gzdy7B/3H9z0QY/Uev7Wf5lkm4ALP3OV/DxcZXdQSwMEFAAA
AAgAAGBkXcCkJsmvAAAALQEAAD4AAABzb3VyY2UvQ0RVTWVkaWFQbGF5ZXJURVNUL3Jlcy9kcmF3
YWJsZS9jZHVfdHJhbnNwb3J0X3BhdXNlLnhtbHXPQQ6CMBAF0D2naGYv1ZWGUPQmZGxHOhEKaQeQ
22siaqJxN3mTn59fHm9dqyaKiftgYJdvQVGwvePQGBjlsjnAscrKFheKm5aTqEcgpAKDiz07A15k
KLRO1lOHKV89t32ncbjqSEmvBlWmVMlCnVqlcBFnPLdk4PQ6tXVjfaWlRis8ESj9G2siTiyLAUtB
KML7MbMT/5ixd8MHPXHj5Vv/VbOtBxzTs7jUn+FVdgdQSwMEFAAAAAgAAGBkXYedKwWuAAAALAEA
AD0AAABzb3VyY2UvQ0RVTWVkaWFQbGF5ZXJURVNUL3Jlcy9kcmF3YWJsZS9jZHVfdHJhbnNwb3J0
X3BsYXkueG1sdY/BDoIwEETvfEWzd6ieNISif0Jqu9INUEi7gPy9xKAkGm+TN5lMXnF5dK2YMETq
vYJjdgCB3vSWfK1g5Ht6hkuZFK1eMKQtRRbrwMdcext6sgoc85BLGY3DTsds45npO6mHRgaMcmNQ
JkIUxNiJjeQ26FnfWlRwfUdp7Fg1uFTaME0IQv7O6qAn4kWBQc8Y4FPMZNmtGic77NAh1Y6/6b9r
MtWw2r5+C7l7l8kTUEsDBBQAAAAIAABgZF33MuHhrQAAACkBAABBAAAAc291cmNlL0NEVU1lZGlh
UGxheWVyVEVTVC9yZXMvZHJhd2FibGUvY2R1X3RyYW5zcG9ydF9wcmV2aW91cy54bWx1z8EOgjAM
BuA7T7H0LtOThjD0TcjcKmuEbdkKyNtrDGqi8dZ8bfO39fE29GLClCl4BbtyCwK9CZZ8p2Dky+YA
x6aoe71g2vSUWTwWfK60tymQVeCYYyVlNg4HncvVSxMGqeNVJsxyNWgKIWpiHMQqlU161uceFZxe
pTR2bK+4gJC/813SE/GiwKBnTPBuzGTZPe7f2/hBh9Q5/tZ/mWTamHCiMOZndi0/TzfFHVBLAwQU
AAAACAAAYGRdo4JRYaoAAAAlAQAAPQAAAHNvdXJjZS9DRFVNZWRpYVBsYXllclRFU1QvcmVzL2Ry
YXdhYmxlL2NkdV90cmFuc3BvcnRfc3RvcC54bWx1z8EOgjAMBuA7T7H0LtOThjD0TcjcKmuAbdmK
yttrDEqi8dZ8bfO39fE+DuKKKVPwCnblFgR6Eyz5TsHEl80Bjk1RD3rGtBkos3gu+Fxpb1Mgq8Ax
x0rKbByOOpeLlyaMUsdeJsxyMWgKIWpiHMUilU36ps8DKji9S2ns1PY4g5C/813SV+JZgUHPmODT
uJFl97x/b+OKDqlz/K3/Msm0mUN85dZyfbgpHlBLAwQUAAAACAAAYGRdZUdSGcgAAABIAQAANQAA
AHNvdXJjZS9DRFVNZWRpYVBsYXllclRFU1QvcmVzL2RyYXdhYmxlL2RlY2tfZnJhbWUueG1sTZDd
bsMgDEbv+xTIvV6ARdPaKKRa+yQIvAQ1MRHQn8cvjVgyX1n+zrEw7ek5jeyOITpPCmQlgCEZbx31
Cm7p9+MAp27XxkHPyDJLsdFkg3dWwZDS3HAezYCTjlWZV8ZPXM9XHjDyMgNWmmZZpCCgSZr6EaHb
sVxtH7R1SGkFl1TBUfxzkw7p4kcfFOyllF/ycwuR7F8kDuIsjsB42R1T8FdcyYezaci32nmzTVFr
Uf/U9aYaHyh/zsq9X3mLCr7fcoZavhzUvQBQSwMEFAAAAAgAAGBkXRibfIDIAAAASQEAADgAAABz
b3VyY2UvQ0RVTWVkaWFQbGF5ZXJURVNUL3Jlcy9kcmF3YWJsZS9kaXNwbGF5X3BhbmVsLnhtbE2Q
3W7DIAxG7/sUyL1eCN1Pqyik6rYXQeAlqImJwG33+KMRSuYry985FqY9/06juGNMPpAGVdUgkGxw
nnoNN/55OcG527VpMDOKzFJqDLkYvNMwMM+NlMkOOJlUlXllwyTNfJURkywzEKVplkUaIlo21I8I
3U7kavtonEfiFVxSDYdj/U9mE/krjCFq2NcfStWXLURya/Spjip7sixPHMMVV/LhHQ/5WDdvti3q
4fv98nraVBsi5d9Zueczb0nD21POUCuXi7o/UEsDBBQAAAAIAABgZF0TWLH8ywEAAHUEAAA6AAAA
c291cmNlL0NEVU1lZGlhUGxheWVyVEVTVC9yZXMvZHJhd2FibGUvaWNfY2R1X2xhdW5jaGVyLnht
bI2UzW6bQBSF936K0XRLzcwwwMUyjpy4VhdkwapSdsiQgGoDwtTp4/fMjHFUlSq25PuZc384d0Be
P/w+HdmlGs5N16ZcLgVnVXvoyqZ9S/mv8fUr8YfNYn2pDmM3MBS351XRlkPXlCmvx7Ff+f75UFen
4ry86stDd/KL/qc/VGf/qvEFw+d6sXpvyrHG3QSVPb+pddW81eMk/9Vwaar3vhvGH7dG/k/u+0c7
39judV+M9a3utTken7pjN6T8iyAZiN3HDFO4K8Yi5c9KeBHLiBBzKRRgohIsMyRyKr4MNQYZOgzz
yCIyNVlkOqBEzM574f5nllSso0DNW9Ke1PBkkScWiAoaQE5LNCMbM2WRSwtpCzJpy42GXjfvDk9i
K2Oxn/eEbbEnKYM8EQaICmcHkLJaIhgKEDOUA7kkA0QUZICKrIZeN+8OT4/7b7SN5z3FnorhSU4I
Atw5NrhjMIWPRP95AOTFWCKIJpDEYDJ4Yc8aTxjXmiaYLESXDfEKwU0kJpgsRJeNtBfiyGI1wWQh
muznlnfBXm+TWcsBeUECrzAFyyF5OlmGd50vJU+hnp0JexrDSNygrWcAq5gfsZMdQukWu66y9t2f
yGbxB1BLAwQUAAAACAAAYGRdcLeWc9kAAACFAQAAQQAAAHNvdXJjZS9DRFVNZWRpYVBsYXllclRF
U1QvcmVzL2RyYXdhYmxlL3BsYXlsaXN0X2N1cnJlbnRfbWV0YWwueG1sZZDdboMwDIXv+xSRdz1C
oQKGCFW3J4kSD6JCgpx02+MvoNBe4Cv/fMeyT3f9myf2g+SNswLOWQ4MrXLa2EHAI3y/N3DtT50f
5YIssta30mpyRgsYQ1hazr0acZY+S/1MuZnL5c4JPU89YClpt0UCCFWQdpgQ+hOL0Q0ktUEbtmqN
XbBRAnI4THyQFL7c5EjAW9lcisvnEVJxJ9JOVVV9rm9HCq3ekaIp87IBxtNhPpC745P8NTqM0Si9
vH5SSVoXH7eqfEmVIxudfXLriw8voFjFEer45kb/D1BLAwQUAAAACAAAYGRd30Sq0tkAAACFAQAA
QgAAAHNvdXJjZS9DRFVNZWRpYVBsYXllclRFU1QvcmVzL2RyYXdhYmxlL3BsYXlsaXN0X3NlbGVj
dGVkX21ldGFsLnhtbGWQ0W6DMAxF3/sVkfc8QoGhFRGq0S+JEg+iQoKcdNvnL6CUPuAn2zn3Kr7t
9W+e2A+SN84KOGc5MLTKaWMHAY/w/f4J1+7U+lEuyCJrfSOtJme0gDGEpeHcqxFn6bO0z5SbuVzu
nNDztAOWmmYzEkCogrTDhNCdWKx2IKkN2rBNaz0FGyUgh8OLD5LCzU2OBLwVVdGX5yOkoifSkyq/
qrLqjxRavRvlRV3cgPH0MR/I3XEnf40OYwxKL6+bVJJ+XOqy7l9S5cjGZHduPfHhBRSrOEIt39Lo
/gFQSwMEFAAAAAgAAGBkXU+/BVQSAQAAwwIAADcAAABzb3VyY2UvQ0RVTWVkaWFQbGF5ZXJURVNU
L3Jlcy9kcmF3YWJsZS9yZXRyb19idXR0b24ueG1stZLPboQgEIfv+xSGniuKrtk14sb+e42GwKyS
VTCAbR+/aFj10FPTHpn5fjDzheryNfTRBxgrtaIojRMUgeJaSNVSNLnr4wld6kNloQfutIk8rmzJ
lDBaCoo658YSY8s7GJiNQz3mesBsvGEDFocaqg9RVEkHQxQqpXXMwfvoIQv+LmcmWCjP2Y6NsIHz
iSLjR2Cq7e+U51rDhATlVnTpU3T2e+yeMe5Z99pQ9JA8JS/prglK3FukIE3mW3i93Tqjb9sYn1K4
zksS45bnIXxqTsXxbR/m2ijvdSXnSSdLEZnjAavwstqiBs9uVkn/7SHLs3NOdnv4MJhVRUJy0vxo
KU1Skha/tHR8LcifWPKl8CPrb1BLAwQUAAAACAAAYGRdGCnUyAgBAABvAgAAPAAAAHNvdXJjZS9D
RFVNZWRpYVBsYXllclRFU1QvcmVzL2RyYXdhYmxlL3JldHJvX2J1dHRvbl9nb2xkLnhtbK2SwW6D
MBBE7/kKa3suxoQIgjBRGzW/UVl4A1bARrZp+/k1iECknlr16Nk3q52Ry9NX35EPtE4ZzYFFMRDU
tZFKNxxGf33O4VTtSocd1t5YEnDtCqGlNUpyaL0fCkpd3WIvXLToUW16KoYbtejookG1I6RUHnuy
KIXzwuP7ECCHYZe3I85U4FwrBtzA6cXBhhOEbro7NXGmU3LlatMZy+GJpSyJcyB047w1t23hp5K+
DXHlAD/Mb9nlcjg8mmtjdWhoJa2QanQcksm+YCWdj5xD0inlGveXiZppO2q/ovOcwzGGx+KsPy/3
7l/2KUu3IWp5H7GMpfHxjz3kLHtNzv/QQ5CW31N9A1BLAwQUAAAACAAAYGRd9BukoAgBAABvAgAA
PQAAAHNvdXJjZS9DRFVNZWRpYVBsYXllclRFU1QvcmVzL2RyYXdhYmxlL3JldHJvX2J1dHRvbl9n
cmVlbi54bWytksFugzAQRO/5Cmt7bmyglQjCRE1SfqOy7C1YARvZpu3n1yACkXpq1aNn36x2Ri6P
X31HPtB5bQ2HZM+AoJFWadNwGMP7Yw7Hald67FAG60jEjS+EUc5qxaENYSgo9bLFXvj9ou+l7akY
rtShp4sG1Y6QUgfsyaIUPoiAb0OEPMZdwY04U5HzrRhwA6cXBxdPEKbpbtTE2U6rlZO2s47DAzsk
KTsDoRsXnL1uCz+1Cm2Mqwb4YT7ldf10uTdL60xsaCWdUHr0HNLJvmAlnY+cQ9Ip5Rr3l4maaTua
sKLznMOBwX1xLpyXe5M8S5N6G6JRtxE7JRl7/WMP2SV/eWb/0EOUlt9TfQNQSwMEFAAAAAgAAGBk
XRsrUYsYAQAA+wIAADwAAABzb3VyY2UvQ0RVTWVkaWFQbGF5ZXJURVNUL3Jlcy9kcmF3YWJsZS9y
ZXRyb19idXR0b25fc2xpbS54bWy9kt1OhDAQRu/3KUi9lm75WVZC2bBrfA3TtCM0Cy1pi/r4FlIX
ot5p5K4zp19nTqhO70MfvYKxUiuKSLxHESiuhVQtRZN7uT+iU72rLPTAnTaRx5UtmRJGS0FR59xY
Ymx5BwOzcajHXA+YjVdswOJQQ/Uu8l8lHQxRqJXWMQfPo8cs+DRnJgjcwtqOjbDC84ki4wdhqu23
5EK3hgkJyt0uLBRFSeGX2rxo3EX32lB0Ry5JmjRrE5S4tfYkIw8If3nDOqOv60hvUrjOaxPjGsJD
Qk7yx0PxLYFro7zuGz4PPVmKMp+xYSu8rBuk4dnaRuA/OspI1uTpZj1/G8xnNzmnaXr+2WDh9Sa/
MXh4Kppj9qcGfTH8yfUHUEsDBBQAAAAIAABgZF0hNhrpFgEAAPsCAABBAAAAc291cmNlL0NEVU1l
ZGlhUGxheWVyVEVTVC9yZXMvZHJhd2FibGUvcmV0cm9fYnV0dG9uX3NsaW1fZ29sZC54bWy9kl9P
hiAUh+/fT+HouhfxzzQnvrNaX6MxOCl7FRxg9fFDR+qqu1rccc7Dj8Mz6sv7OESvYKzUiiJyjlEE
imshVUfR7F5uS3RpTrWFAbjTJvK4shVTwmgpKOqdmyqMLe9hZPYc6meuR8ymKzZgcaih5hT5VUsH
YxRqlXXMwfPkMQs+zZkZAreytmcT7PCyo8j4QZjqhiO50p1hQoJy24GVoigp/KMONxr3oAdtKLpJ
s+SJJHsTlPhskYJkcYnwlzusM/q6j/Qmheu9NjHtITwklI8lSYtvCVwb5XVv+DL0bCnKfMaBrfH6
3CANL9YOAv/RUZ7ncXJocn8azGawSFNS/GywJUV8/xuDbXnXZsmfGvTF8JObD1BLAwQUAAAACAAA
YGRdJh5QYBkBAAD7AgAAQgAAAHNvdXJjZS9DRFVNZWRpYVBsYXllclRFU1QvcmVzL2RyYXdhYmxl
L3JldHJvX2J1dHRvbl9zbGltX2dyZWVuLnhtbL2S0W6DIBSG7/sUhl1PQG1rjdi0W/YaC5EzJVUw
gNsef2hoNdvuttQ7zvn4OeeL5fGz76J3MFZqxRCNCYpA1VpI1TA0urfHHB2rTWmhg9ppE3lc2YIr
YbQUDLXODQXGtm6h5zYO9bjWPebDBRuwONRQtYn8V0oHfRRqhXXcwevgMQs+zZkRAjeztuUDLPB0
Ysj4QbhqujU5043hQoJytwszxVCy90utXjTuSXfaMPRA85QkdGmCEtcWOdMtJQh/e8M6oy/LSB9S
uNZrE8MSUoeE7PmQ734m1Noor/uGT0OPlqHMZ6zYEs/rBml4srYSeEdHKd2m6Xm1nr8N5tpNSLpN
Dr8apISeaPYXg7vk9LJP/9WgL4Y/ufoCUEsDBBQAAAAIAABgZF1T9VdS0gAAAGQBAAA4AAAAc291
cmNlL0NEVU1lZGlhUGxheWVyVEVTVC9yZXMvZHJhd2FibGUvcmV0cm9fZGlzcGxheS54bWxNkNFu
wyAMRd/7Fch9XiBNpkZRSFVt2n8g8BLUBCJDu33+WIRoeUI+99iyh8vvurAHUrDeSagrAQyd9sa6
ScI9fr91cBkPQ5jVhixlXeiVM+StkTDHuPWcBz3jqkKV65X2K1fbjRMGnmvA8qffG0kg1FG5aUEY
Dyy9YSJlLLpYgjuVcDqLFzkqih9+8SThKLq6EV9PqJONVGgjruL8pOhMQbVoRQM8Tw6R/A1L8Mea
OKdLmO2ldTZP7XvXfBZTe3LpciX2v8I9SGiTmzID35cd/wBQSwMEFAAAAAgAAGBkXbB+CaHVAAAA
ZAEAADkAAABzb3VyY2UvQ0RVTWVkaWFQbGF5ZXJURVNUL3Jlcy9kcmF3YWJsZS9yZXRyb19lcV9w
YW5lbC54bWxNkN1uwyAMRu/7FMi7XsjPsnRRSLVNeRAEXoKaQGRou8cfi2harpDPd2zZ3el3mdkV
yRtnBRRZDgytctrYUcAl/Lwe4dQfOj/JFVnMWt9Kq8kZLWAKYW0592rCRfos1TPlFi7XMyf0PNWA
pU+7NRJAqIK044zQH1h83UhSG7RhD25UQNnkT3KQFL7d7EjAS1mXQ3V8QBVtpDst6uKrrB4Urb6j
/DMfigp4muwDuTPuwZvRYYqX0OtT62S+fzRvzbCbypGNl9tj/ytcvIA6ujHT8W3Z/g9QSwMEFAAA
AAgAAGBkXa0aQmLTAAAAZAEAADYAAABzb3VyY2UvQ0RVTWVkaWFQbGF5ZXJURVNUL3Jlcy9kcmF3
YWJsZS9yZXRyb19mcmFtZS54bWxNkNFugzAMRd/7FZH7PBKooAgRKq3S/iNKPIgKCXLSbZ+/DKWM
PEW+59iy+9vPMrMvpGC9k1AWAhg67Y11o4Rn/Hxr4Tac+jCpFVliXeiUM+StkTDFuHacBz3hokKR
64X2C1frgxMGnmvA8qfbGkkg1FG5cUYYTiy9fiRlLLq4g1sqobqKgxwVxbufPUk4V3V1v9T/oU42
0istL2VbHVR05hWJVryXAnieHCL5B+7gtzVxSpcw66F1NpuPa1O3u6k9uXS5Hftb4RkkNMlNTM+3
ZYdfUEsDBBQAAAAIAABgZF0USaG78AAAAMEBAAA2AAAAc291cmNlL0NEVU1lZGlhUGxheWVyVEVT
VC9yZXMvZHJhd2FibGUvcmV0cm9fdGl0bGUueG1sXZBRb4MgFIXf+yvM3fOk2Gk7IzbZlv0PBrdK
qkDgdtvPH+3UNvJEzvnOIZzm+DsO2TeGaJwVwPMtZGiV08Z2Ai50ej7Asd00sZces8TaWEurgzNa
QE/ka8ai6nGUMZ/0XLmRSX9mASObNMimS30rEhBQkbTdgNBusnSaLkht0NIC3lwBxX77ECYZ6N0N
Lgh4enktdxW/myqlMcxuURUfu+ruotWzxTkv+Ruw6eVIwZ1xAX+Mpj4tof1D9ZTcfx6qqliSygWb
lluw6xcuUUCZsjPjpb5uuTADnmjVTs6vlGC6fk19OSI3/oupvGG3Jds/UEsDBBQAAAAIAABgZF1D
lkLr1AAAAGQBAAA4AAAAc291cmNlL0NEVU1lZGlhUGxheWVyVEVTVC9yZXMvZHJhd2FibGUvd2lk
Z2V0X2J1dHRvbi54bWxNkN1ugzAMRu/7FJF3XQL0B4YI1dT1QaLEg6iQICfd9vjNUMrIVeTzHVt2
e/mdRvaN5I2zAoosB4ZWOW1sL+ARvvY1XLpd6wc5I4tZ6xtpNTmjBQwhzA3nXg04SZ+leqbcxOV8
54Sepxqw9GmWRgIIVZC2HxG6HYuv7UlqgzaswYUKKKt8IwdJ4epGRwLeTvW5PN/+oYo20ouW18Px
sKFo9QsVp+KjLICnyT6Qu+Ma/DE6DPESet60Tmb1WVfv+WoqRzZebo39rfDwAqroxkzLl2W7J1BL
AwQUAAAACAAAYGRdCbUZAtUAAABkAQAAPgAAAHNvdXJjZS9DRFVNZWRpYVBsYXllclRFU1QvcmVz
L2RyYXdhYmxlL3dpZGdldF9idXR0b25fZ3JlZW4ueG1sTZDdbsMgDEbv+xTIu25I0m5sUUil7uc9
ELgJagKRoesefyyiWbhCPt+xZbenn2lk30jBeiehKkpg6LQ31vUSbvGyf4VTt2vDoGZkKetCo5wh
b42EIca54TzoAScVilwvtJ+4mq+cMPBcA5Y/zdJIAqGOyvUjQrdj6bU9KWPRxTW4UAm1KDdyVBTf
/ehJwtPh46U6in+ok430oHV5EPWGojMPVH5Wb1UNPE8OkfwV1+DdmjikS5h50zqbz1/nsziupvbk
0uXW2N8KtyBBJDdlWr4s2/0CUEsDBBQAAAAIAABgZF2tJA4q0AAAAGQBAAA5AAAAc291cmNlL0NE
VU1lZGlhUGxheWVyVEVTVC9yZXMvZHJhd2FibGUvd2lkZ2V0X2Rpc3BsYXkueG1sTZDdbsMgDEbv
+xTIu16AptlPFFJVexIEXoKaQGTotscfixALV8jnO7bs4fqzLuwLKbrgFchGAENvgnV+UvBIn89v
cB1PQ5z1hixnfey1txScVTCntPWcRzPjqmNT6o0JK9fbnRNGXmrAyqffGykgNEn7aUEYTyy/YSJt
HfpUgztVcH4VBzlpSh9hCaTgSbzLTh6gyTZSpRcpxO2forcVSfEiWuBlckwU7liD386mOV/CbofW
xTy33aW9VdME8vlyNfa3wiMq6LKbMwPflx1/AVBLAwQUAAAACAAAYGRd6mqEqtMAAABlAQAANwAA
AHNvdXJjZS9DRFVNZWRpYVBsYXllclRFU1QvcmVzL2RyYXdhYmxlL3dpZGdldF9mcmFtZS54bWxN
kMFuwyAMhu99CuSeF6BdlSUK6aHbgyDwEtQEIkO3Pf5YRLNwQv7+z5bdXX/miX0hRRe8AlkJYOhN
sM4PCh7p8+UNrv2hi6NekOWsj632loKzCsaUlpbzaEacdaxKvTJh5nq5c8LISw1Y+bRrIwWEJmk/
TAj9geXXDaStQ5+24EoVnGqxk5OmdAtTIAXHszg3r5d/aLKN9KSylu+nHUVvn0g04iYl8DI5Jgp3
3ILfzqYxX8Iuu9bFrEXdXD420wTy+XJb7G+FR8yuyHIOdXzdtv8FUEsDBBQAAAAIAABgZF0EfhQm
EwoAAOeIAAA2AAAAc291cmNlL0NEVU1lZGlhUGxheWVyVEVTVC9yZXMvbGF5b3V0L2FjdGl2aXR5
X21haW4ueG1s7V1Jc9s2FL7nV3DU6akTa/GaTJRUtuXGE9lyLcWdnDgQCUkYcwtBKsv00GtPvbXX
Tn9Cf1J+ScFFMhcABCnLIlX6koh6oPiW772HBzzi1ZvPuiYtoI2RaXQb7b1WQ4KGYqrImHUbrjN9
ftJ48/rZqwEyILAH4IvpOhIZYuCXwFBtE6ndxtxxrJfNJlbmUAd4L7y+p5h6E1j3TRviZnit8Uwi
f+GHl5p/N/kTUp15t6EDR5nLFrCh4VDp5hDN5g6P0LQRuQYcnxXCk4MUoMVJJkC5n9mma5Dn/lG1
wScw0WBTUV354Zv4CAuogTBOVKvx+pn/XUwc/pU8fHF463g/kiKK8TUnn76a5KOWJpzZYIGcL92G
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
KINGT/qUWq1jNvPPOqXW7nZrdTi5sTofdR+mCP8YWgZ52F8MdXVTAS7Cb+3XMMB6a8y1v+g48Da+
3SE5delwUxuHm/rkcFOXDzd1pdjUyTqV+P0vUEsDBBQAAAAIAABgZF2wfU8XCwEAAEMCAAAzAAAA
c291cmNlL0NEVU1lZGlhUGxheWVyVEVTVC9yZXMvdmFsdWVzL2NkdV9jb2xvcnMueG1shdLNaoNA
EADge55iaq81rkZjpGowJj2XUOgxbNaJirobxjU0b1+1pfRQtoc5DHzzwzDx9qNr4YbU10omlrtk
FqAUqqhlmViDvtgba5suYsJeDSSwTxcA8YNtwzunDvLjm3OtVD8GQUmI8gmk0nBuB7Tn/Bk6rkWF
BWgFryyCoiYUepy2BNueuwnVjtWSd5hYohhOV6o7TncrfczDg5e5sTOLP22PQsniS0du9rLOTZoL
gVKPdBftwzAy0TPVZTXRvX/Idp6J3lRdjJCtWMQC47IDXbjAyeZuwA4m2+D99I3dnRd47D/ca1LN
xNfrcBMYz6CJi2aUq8D3PeMWvEWaj5BFYZj9yNj59Q+fUEsDBBQAAAAIAABgZF1z5so5tgAAAOsA
AABLAAAAc291cmNlL0NEVU1lZGlhUGxheWVyVEVTVC9yZXMvdmFsdWVzL2Zyb2dneV90ZXN0X21p
c3NpbmdfZHJhd2FibGVfYWxpYXMueG1sTY7BasMwEETv+Yqp7rLTWwOOXQgt9NJDk5zNWlqrIopU
1nZS/31liKF7m51h5lXN7zXgxjL4FPfqudgqcDTJ+uj2ahp7/aKaelMJD2kSw0O9Qb7qSWuc3o4n
nWKY8XXY7hDYkZnRUwgdmUuBT869MFlj/PYDhE3KH7ZI4p2PFHD+wHsSxyAZC2j9aLdCd+oCI9KV
M4Zv+yXV/gSaWVrhXtWva6g0dmqXRSdpirYqVyNjl/+4/wBQSwMEFAAAAAgAAGBkXXXecUvgAAAA
gAIAADAAAABzb3VyY2UvQ0RVTWVkaWFQbGF5ZXJURVNUL3Jlcy92YWx1ZXMvc3RyaW5ncy54bWyN
krtuwzAMRfd8BaE9Sbt1kJ2hBToFDeBmDhSZTYnoBUpO6r+PH33YaAtIkyDwXB2ClJsPa+CCHMm7
Qtyv7gSg074mdypEk96WD2JTLiRj9A1rjOUCuiNj4q4CnLJYCBXCob+J8vFpD1usScHOqBZZrsfC
v6gr1SdMhxqjZgqp+1+Uz7uXCrZNJD2LgR4MGWGWNPtPlzGrf8gGZy6v5FoYQuwgFEYV7V1ibzIy
B+mpTJXZxQjOZCpD9n+ZmBHaE4ZimgplD+kb/j2tmc+V0js4VHxs4YuBxEqfJ4py/bNNN1BLAwQU
AAAACAAAYGRdpO85ZE0BAAApCAAANgAAAHNvdXJjZS9DRFVNZWRpYVBsYXllclRFU1QvcmVzL3Zh
bHVlcy93aWRnZXRfc3R5bGVzLnhtbO2VPW/CMBRFd35FZGZKgihFVTCq+Jg6VGXoiFz7kTzVH5H9
AqG/voGC2qFI7sKE53t87ecjOZ82Ridb8AGdnbDsLmUJWOkU2mLCatr0xmzKO7mH4GovIfBO0q48
0F5DYoWBCXtDVQC9aLHXGOjV7dh36BhEAnPKCau8Q/XYBl1N6x0qKhk3gmS5roQHS3n/EI+iS8Ci
JMYHA1XFYIUXW6Q947LtAb9ur0wohY5hK6EO81iR8G3jfVzhCVpYxfgwDiFoaOa084x357PFYL6I
pVb4CYyPQ1TNxllaCoO6nUYQNvQCeNz0pLMKbAAVs4cRzTNaCIxnMXHQGqtwPCTYqIJ3IT8K7+rD
+LrpKEvTp99Y3j8ayDsROs6cqYSka1qZjW9Wnq18uFn5l5VLDc01lUzjXvvceRb5uhaP/m9xpPg3
iy9ZPLxocd7/+fa/AFBLAwQUAAAACAAAYGRdFCIIqwQBAADzAQAAOAAAAHNvdXJjZS9DRFVNZWRp
YVBsYXllclRFU1QvcmVzL3htbC9wbGF5ZXJfd2lkZ2V0X2luZm8ueG1sdVHBasMwDL33K4LvjZvR
wghNW+hlhxXGLjsGE2uJqGMbWenWfv3cNIFlYT5Z7z09PVvb/XdrkgtQQGcLkaUrkYCtnEZbF6Lj
z+Wz2O8WW+X9F+oaeOnJXVADJbHRhlxZTQ51IRpmn0sZqgZaFdIBTyvXSuXPkiDIAROLJJ6hyFu0
H6i5KcTTZqX9jHwBrBsuxHrzl2RFMdARjBkM1v/xo0c2c3+HgDcYA2SzANTzJ6chvtAR3pxlZaaa
zmvF8AaETp/QGAyFWE0laJFRmVd1dV3McTD9RT6+tPSxBJp2PKhjNK4dXe/DWyhDRQB2KtQQUfTc
7+8QmOLmRuN75ctfCpHI3Q9QSwMEFAAAAAgAAGBkXV1JMd76AAAADQIAAD4AAABzb3VyY2UvQ0RV
TWVkaWFQbGF5ZXJURVNUL3Jlcy94bWwvcGxheWVyX3dpZGdldF9taWNyb19pbmZvLnhtbH1RzWrD
MAy+9ymC742bQ2GEui30ssMKY5cdg4m1RMy2jOx0655+Jslgoet8kr8/CWl3+HS2uABHJK9EVW5E
Ab4lg75TYkhv6wdx2K92OoQPNB2kdWC6oAEustHHWnvDhEaJPqVQSxnbHpyO5YyXLTmpw7tkiHLG
xKrIb/7UDv0rmtQrsd2acMM9AnZ9+otMmvM8J7B29lf3+J+M6ib9BSJ+wX/9J8X9KXjkz2RACU8e
luwQjE7wDIxkzmgtRiU2Swl6TKjtk77SkDsc7VjIaduNw5ZpaZiYU87tiK958eSgiS0D+KXQQEYx
pPGyx5g433SR2/xSiELuvwFQSwMEFAAAAAgAAGBkXSzEqmoRAQAAJgIAAEEAAABzb3VyY2UvQ0RV
TWVkaWFQbGF5ZXJURVNUL3Jlcy94bWwvcGxheWVyX3dpZGdldF9wbGF5bGlzdF9pbmZvLnhtbHWR
QU/DMAyF7/sVVe5rxgBpqtZt0i4cmIS4cKyixrQWaRIl7mATPx7TdohSllPi9/zyyV5vPxqTHCFE
dDYXN+lCJGBLp9FWuWjpdb4S281srbx/R10BzX1wR9QQEm60MVNWB4c6FzWRz6SMZQ2NiulQT0vX
SOXfZIAoh5qYJXyGR9agfUFNdS6W9wvtJ+IDYFUTo60mKqnARHswZki4u6ZfQm4n8c8Q8QwXguV/
BL3lh2NKGTrDwWngMbiAZ2dJmU+eKmGpzNjceq0IniCg0wc0BmMuFmMLWiRU5lGdXMs/7kx3kf0C
Cs9P7qJxTy/uObpy4fTN0UARywBgx0YNXEVP3b53kQJv+m908cskErn5AlBLAwQUAAAACAAAYGRd
obDaYicAAAAlAAAAKQAAAHNvdXJjZS9DRFVNZWRpYVBsYXllclRFU1Qvc2V0dGluZ3MuZ3JhZGxl
K8rPLwkoys9KTS7Ry0vMTVWwVVB3D/AP9k1NyUwMyEmsTC1S5wIAUEsDBBQAAAAIAABgZF1pQvLr
YgcAADsaAABUAAAAc291cmNlL0NEVU1lZGlhUGxheWVyVEVTVC9zcmMvY29tL2dwb3MvbWVkaWFw
bGF5ZXIvY2R1L0VxdWFsaXplclBhbmVsQ29udHJvbGxlci5qYXZhpVjrbts2FP6fp2ANtJAWR7XT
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
An1KN02AoUYzQg86x3xprPCdBvU+uqeO+GATP/luCA4GSP0Q4UeHvBN4Svf+sPMfUEsDBBQAAAAI
AABgZF1DkjJouQMAAMkLAABJAAAAc291cmNlL0NEVU1lZGlhUGxheWVyVEVTVC9zcmMvY29tL2dw
b3MvbWVkaWFwbGF5ZXIvY2R1L0ZvbGRlclNjYW5uZXIuamF2YaVWbW/bNhD+7l/B5UMhYRqXdvvm
1kDgeIABOy0aG0VRDAFNMg5XilRJykna+r/vKFEyJaupgwpIaPF4b89zd1RB6Gey5YjqHG8LbXHO
mSCFJI/cYMrK8Wgk8kIbh4hiRguGqVaOK4enfn1w476cEUc2xHI8LY3V5kiuuMNrI472C6N3goHX
S03LHDxY78EQ6g4x/Ed2BJdOSHxhDHlcCHvwf5BNtZScOqGVHZAuNCWSg82i3EhB0a1QRCIqibXo
Hy0hgmtKlOIGfRsheAojdsTxrixJ0bf9qJbXZqwjDpY2rtcrCP3z3PF8giwoJQEvROs1QwACcoZz
WNPgyz+DFnTp0Buk+H0kniTpuNVy5jGy4Z9rZ4TaIqO1mzNQPoIVb7lbgf9GMGdJE864Y8mHP70T
khmukjb8cDYLHjIfY4bOe7oRFxiqwSXVqYRkaJOiPyaIYEVyDkWVF8TwlZ5vlTZ8CvWTbCpRGhnc
I0ocvUPJ7IHywhtFojrPYgD37S/DXWmUD6y20TAWGA2U7aD6ujmODtF3OWsFEXeHzYC4T8Sjmf2U
0sMJoRxikNJdtRNnI25RUknQBL18hb5/94rYiq8canDyBr06Pz9PQ6bjUSdAGvIZJH9TgrDKuJWB
ztpCBr4okpbeJp2IhzrRT/8CLrLMlQUH3do7dtfs4OnbxXp5dXP5drpezq5WN/PL7Lmq8+t3i4uP
N1cXy9lzdZfz5exm9fHd7FAtEWj1xEK0XqDfSimfarH2YKgP31HTejy+51bLnR8U+EvJzWPSkJE1
oGWV+fh/r3U8842HOpYBnpviEQw6zUdSKdSBeDdzxfhD8iw++mGAdd+Iv2g/Im3AQS5+1UHLbNpD
5x6A5w2SONc7mDJXQBa0z4sXcTO9Dr3U5fhQ74BxJ756N6mQ76UUKXnohtQCpD9W9JAMKQao+mk2
FfMEUi1EwMZ7zL+URNrKXDqUtH9+MvlFM/XrAfU7ejmQzh5xaXkVm7AXJRO6yj1DT3r286uEvx+O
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
Z3Bvcy9tZWRpYXBsYXllci9jZHUvTWljcm9XaWRnZXRQcm92aWRlci5qYXZhvVRRb9MwEH7vrzj1
KZWiqMDbpmmUEqZqrI3abmhCqHJjt7OW2JbjZCC0R/4C7/wJftB+CefEzdI2HQMk/OLEvvvuu+/O
p0h8S9YMYpkGayWzIGWUE5WQL0wHMc2POx2eKqkNEEG15DQgSt1xumYmGCj1ofy6IAIx9PEzTCMt
C05bbGMpDBMmGEo8F/g1Jil7wgr3z+bg/eyGaEYjzVZMMxGzbM/SEZuyVBp2xdkdmnRUvkx4DCsu
SAJxQrIMLnis5TZ3wMhM0Az2soKvHcD1elIwrfGg/HOgBUYFKS4VJYZ5LgGIq92HXTEhrXYfuDAf
PwGnWc/B29XgDQWcwDLnCfUcWu+4tltJDR4ioD8cVSAOOMhLJnVcj1MfCud63ym3zBCzoY5aapbd
7DJvkjqUA/LbvQrwcyQQH4vTQnurC2xzVn8IJNjd9q1XS9hSqqAsYgO4FhOh0kcqNb0Rzbw6XMPv
/+itNC/QZqN7M2gV8Anx91oeFJzUt3Y5J5vvnrEXlU9+R71oGr6b+eCiBheTt+Eimo6uBvOwkfPM
aC7WYDTOEpRGlQHKs3bU8/B6MZ8Ohuc+dM+iyQyi94PrcNptQC6lTBgRYAeRxXaob6rjw7AWaTQ+
82FFkoy1AJLY8II9G28wnI+uwke4g/1g27Jx5jW0jqoRW/Zqz4dpgMFkbtwEWqS2axtMiyBjZo6+
Fsju3jTAeVWaLZYEfZxs3ec6ScWEv8n81NXpCLqTKBy3aP8kli3IQpE8Qxab4pxC9+Hbj66FfPj+
cw9qIoY4/24jHJloPSoH9B69rUZtLYc1qy4cRP3uX/X7fR9EniS9P41d6fmPwV/+ZfCGlr9ngEMJ
Bwl1KFv2jbfttzvbNp6My9exiAaXs7Dk/aLJWDOTawHFZh7dd34BUEsDBBQAAAAIAABgZF3qibvO
HAcAAHAeAABOAAAAc291cmNlL0NEVU1lZGlhUGxheWVyVEVTVC9zcmMvY29tL2dwb3MvbWVkaWFw
bGF5ZXIvY2R1L1BsYXliYWNrQ29udHJvbGxlci5qYXZh1Vndb9s2EH/PX8HkoZARR/D6NMxNBtdx
N2NOHdRt9lAUASPRNheZUijJjZfmf9/xQxJFUbKbbcDmh8QS7/t+d0fSCQ7u8YqgIN74qyRO/Q0J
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
BuFnijcz6hSUZoDXWauMGU3KbyJWZtz5BEOghpkxI0mttv3I5YgeCm3Fnt8oevBYUujf8jmFkyNF
3zJY1gLDeTNNWAaNggaFjtbthzzVp4mQnsbAECrOXxr9QL+HcRwxjAZNx4Zx07oLQQ9RyrxwrL+f
Jn8DUEsBAhQDFAAAAAgAAGBkXQXr+kZSBgAAoDsAABgAAAAAAAAAAAAAAKSBAAAAAEZST0dHWV9W
MDJfTE9DQUxfUUEuanNvblBLAQIUAxQAAAAIAABgZF3jj6nb2hkAAG5ZAAAVAAAAAAAAAAAAAACk
gYgGAABGUk9HR1lfVjAyX1BBVENILmRpZmZQSwECFAMUAAAACAAAYGRdKVgeIysUAAA7NgAAHgAA
AAAAAAAAAAAApIGVIAAARlJPR0dZX1YwMl9TT1VSQ0VfUkVDRUlQVC5qc29uUEsBAhQDFAAAAAgA
AGBkXdUF/x39CgAA7RUAABQAAAAAAAAAAAAAAKSB/DQAAFJFQURNRV9GUk9HR1lfVjAyLm1kUEsB
AhQDFAAAAAgAAGBkXbFoDv4/AAAAQQAAACgAAAAAAAAAAAAAAKSBK0AAAHNvdXJjZS9DRFVNZWRp
YVBsYXllclRFU1QvLmdwb3MtYXBrLmNvbmZQSwECFAMUAAAACAAAYGRdd/AlEY8DAAB3DgAALQAA
AAAAAAAAAAAApIGwQAAAc291cmNlL0NEVU1lZGlhUGxheWVyVEVTVC9BbmRyb2lkTWFuaWZlc3Qu
eG1sUEsBAhQDFAAAAAgAAGBkXc8G2fIJAwAAYggAAEoAAAAAAAAAAAAAAKSBikQAAHNvdXJjZS9D
RFVNZWRpYVBsYXllclRFU1QvSElTVE9SSUNBTF9WMDFfQ0RVX1NLSU5fU09VUkNFX09OTFlfUkVD
RUlQVC5qc29uUEsBAhQDFAAAAAgAAGBkXdvj4AfkEAAA1CMAAEkAAAAAAAAAAAAAAKSB+0cAAHNv
dXJjZS9DRFVNZWRpYVBsYXllclRFU1QvSElTVE9SSUNBTF9WMDFfR1BPU19DRFVfVEVTVF9JTlBV
VF9SRUNFSVBULmpzb25QSwECFAMUAAAACAAAYGRd6v75O3gAAACCAAAALwAAAAAAAAAAAAAApIFG
WQAAc291cmNlL0NEVU1lZGlhUGxheWVyVEVTVC9idWlsZC1tZWRpYS1wbGF5ZXIuc2hQSwECFAMU
AAAACAAAYGRd478T5v8AAACaAQAAJgAAAAAAAAAAAAAApIELWgAAc291cmNlL0NEVU1lZGlhUGxh
eWVyVEVTVC9idWlsZC5ncmFkbGVQSwECFAMUAAAACAAAYGRd1Ec54akAAAAGAQAANgAAAAAAAAAA
AAAApIFOWwAAc291cmNlL0NEVU1lZGlhUGxheWVyVEVTVC9yZXMvZHJhd2FibGUvYWVyb19hcHBf
YmcueG1sUEsBAhQDFAAAAAgAAGBkXUDIYdvJAAAASAEAADcAAAAAAAAAAAAAAKSBS1wAAHNvdXJj
ZS9DRFVNZWRpYVBsYXllclRFU1QvcmVzL2RyYXdhYmxlL2J1dHRvbl9ncmVlbi54bWxQSwECFAMU
AAAACAAAYGRdX6IXEMcAAABIAQAAOQAAAAAAAAAAAAAApIFpXQAAc291cmNlL0NEVU1lZGlhUGxh
eWVyVEVTVC9yZXMvZHJhd2FibGUvYnV0dG9uX25ldXRyYWwueG1sUEsBAhQDFAAAAAgAAGBkXaWA
aw3KAAAASAEAADgAAAAAAAAAAAAAAKSBh14AAHNvdXJjZS9DRFVNZWRpYVBsYXllclRFU1QvcmVz
L2RyYXdhYmxlL2J1dHRvbl95ZWxsb3cueG1sUEsBAhQDFAAAAAgAAGBkXb+OT0qHAAAAuQAAADkA
AAAAAAAAAAAAAKSBp18AAHNvdXJjZS9DRFVNZWRpYVBsYXllclRFU1QvcmVzL2RyYXdhYmxlL2Nk
dV9iYWNrZ3JvdW5kLnhtbFBLAQIUAxQAAAAIAABgZF1WKJZj8QAAAL0BAAA0AAAAAAAAAAAAAACk
gYVgAABzb3VyY2UvQ0RVTWVkaWFQbGF5ZXJURVNUL3Jlcy9kcmF3YWJsZS9jZHVfZnJhbWUueG1s
UEsBAhQDFAAAAAgAAGBkXcWHbSDyAAAAvAEAADYAAAAAAAAAAAAAAKSByGEAAHNvdXJjZS9DRFVN
ZWRpYVBsYXllclRFU1QvcmVzL2RyYXdhYmxlL2NkdV9pY19uZXh0LnhtbFBLAQIUAxQAAAAIAABg
ZF2GF4tN0gAAAFIBAAA3AAAAAAAAAAAAAACkgQ5jAABzb3VyY2UvQ0RVTWVkaWFQbGF5ZXJURVNU
L3Jlcy9kcmF3YWJsZS9jZHVfaWNfcGF1c2UueG1sUEsBAhQDFAAAAAgAAGBkXRavBTTHAAAAMAEA
ADYAAAAAAAAAAAAAAKSBNWQAAHNvdXJjZS9DRFVNZWRpYVBsYXllclRFU1QvcmVzL2RyYXdhYmxl
L2NkdV9pY19wbGF5LnhtbFBLAQIUAxQAAAAIAABgZF3KefSd8QAAALsBAAA6AAAAAAAAAAAAAACk
gVBlAABzb3VyY2UvQ0RVTWVkaWFQbGF5ZXJURVNUL3Jlcy9kcmF3YWJsZS9jZHVfaWNfcHJldmlv
dXMueG1sUEsBAhQDFAAAAAgAAGBkXVk/TjjGAAAANgEAADYAAAAAAAAAAAAAAKSBmWYAAHNvdXJj
ZS9DRFVNZWRpYVBsYXllclRFU1QvcmVzL2RyYXdhYmxlL2NkdV9pY19zdG9wLnhtbFBLAQIUAxQA
AAAIAABgZF0ddadUKQEAAGYDAAAyAAAAAAAAAAAAAACkgbNnAABzb3VyY2UvQ0RVTWVkaWFQbGF5
ZXJURVNUL3Jlcy9kcmF3YWJsZS9jZHVfa2V5LnhtbFBLAQIUAxQAAAAIAABgZF2y/OG9CQEAAHAC
AAA5AAAAAAAAAAAAAACkgSxpAABzb3VyY2UvQ0RVTWVkaWFQbGF5ZXJURVNUL3Jlcy9kcmF3YWJs
ZS9jZHVfa2V5X2FjdGl2ZS54bWxQSwECFAMUAAAACAAAYGRdWFVp8s0AAABlAQAAPwAAAAAAAAAA
AAAApIGMagAAc291cmNlL0NEVU1lZGlhUGxheWVyVEVTVC9yZXMvZHJhd2FibGUvY2R1X3BsYXls
aXN0X2N1cnJlbnQueG1sUEsBAhQDFAAAAAgAAGBkXaS5jwPMAAAAZQEAAEAAAAAAAAAAAAAAAKSB
tmsAAHNvdXJjZS9DRFVNZWRpYVBsYXllclRFU1QvcmVzL2RyYXdhYmxlL2NkdV9wbGF5bGlzdF9z
ZWxlY3RlZC54bWxQSwECFAMUAAAACAAAYGRdFlQCJuUAAACfAQAANQAAAAAAAAAAAAAApIHgbAAA
c291cmNlL0NEVU1lZGlhUGxheWVyVEVTVC9yZXMvZHJhd2FibGUvY2R1X3NjcmVlbi54bWxQSwEC
FAMUAAAACAAAYGRdzsup8MIAAABCAQAANAAAAAAAAAAAAAAApIEYbgAAc291cmNlL0NEVU1lZGlh
UGxheWVyVEVTVC9yZXMvZHJhd2FibGUvY2R1X3RodW1iLnhtbFBLAQIUAxQAAAAIAABgZF3iXYQp
qgAAACUBAAA9AAAAAAAAAAAAAACkgSxvAABzb3VyY2UvQ0RVTWVkaWFQbGF5ZXJURVNUL3Jlcy9k
cmF3YWJsZS9jZHVfdHJhbnNwb3J0X25leHQueG1sUEsBAhQDFAAAAAgAAGBkXcCkJsmvAAAALQEA
AD4AAAAAAAAAAAAAAKSBMXAAAHNvdXJjZS9DRFVNZWRpYVBsYXllclRFU1QvcmVzL2RyYXdhYmxl
L2NkdV90cmFuc3BvcnRfcGF1c2UueG1sUEsBAhQDFAAAAAgAAGBkXYedKwWuAAAALAEAAD0AAAAA
AAAAAAAAAKSBPHEAAHNvdXJjZS9DRFVNZWRpYVBsYXllclRFU1QvcmVzL2RyYXdhYmxlL2NkdV90
cmFuc3BvcnRfcGxheS54bWxQSwECFAMUAAAACAAAYGRd9zLh4a0AAAApAQAAQQAAAAAAAAAAAAAA
pIFFcgAAc291cmNlL0NEVU1lZGlhUGxheWVyVEVTVC9yZXMvZHJhd2FibGUvY2R1X3RyYW5zcG9y
dF9wcmV2aW91cy54bWxQSwECFAMUAAAACAAAYGRdo4JRYaoAAAAlAQAAPQAAAAAAAAAAAAAApIFR
cwAAc291cmNlL0NEVU1lZGlhUGxheWVyVEVTVC9yZXMvZHJhd2FibGUvY2R1X3RyYW5zcG9ydF9z
dG9wLnhtbFBLAQIUAxQAAAAIAABgZF1lR1IZyAAAAEgBAAA1AAAAAAAAAAAAAACkgVZ0AABzb3Vy
Y2UvQ0RVTWVkaWFQbGF5ZXJURVNUL3Jlcy9kcmF3YWJsZS9kZWNrX2ZyYW1lLnhtbFBLAQIUAxQA
AAAIAABgZF0Ym3yAyAAAAEkBAAA4AAAAAAAAAAAAAACkgXF1AABzb3VyY2UvQ0RVTWVkaWFQbGF5
ZXJURVNUL3Jlcy9kcmF3YWJsZS9kaXNwbGF5X3BhbmVsLnhtbFBLAQIUAxQAAAAIAABgZF0TWLH8
ywEAAHUEAAA6AAAAAAAAAAAAAACkgY92AABzb3VyY2UvQ0RVTWVkaWFQbGF5ZXJURVNUL3Jlcy9k
cmF3YWJsZS9pY19jZHVfbGF1bmNoZXIueG1sUEsBAhQDFAAAAAgAAGBkXXC3lnPZAAAAhQEAAEEA
AAAAAAAAAAAAAKSBsngAAHNvdXJjZS9DRFVNZWRpYVBsYXllclRFU1QvcmVzL2RyYXdhYmxlL3Bs
YXlsaXN0X2N1cnJlbnRfbWV0YWwueG1sUEsBAhQDFAAAAAgAAGBkXd9EqtLZAAAAhQEAAEIAAAAA
AAAAAAAAAKSB6nkAAHNvdXJjZS9DRFVNZWRpYVBsYXllclRFU1QvcmVzL2RyYXdhYmxlL3BsYXls
aXN0X3NlbGVjdGVkX21ldGFsLnhtbFBLAQIUAxQAAAAIAABgZF1PvwVUEgEAAMMCAAA3AAAAAAAA
AAAAAACkgSN7AABzb3VyY2UvQ0RVTWVkaWFQbGF5ZXJURVNUL3Jlcy9kcmF3YWJsZS9yZXRyb19i
dXR0b24ueG1sUEsBAhQDFAAAAAgAAGBkXRgp1MgIAQAAbwIAADwAAAAAAAAAAAAAAKSBinwAAHNv
dXJjZS9DRFVNZWRpYVBsYXllclRFU1QvcmVzL2RyYXdhYmxlL3JldHJvX2J1dHRvbl9nb2xkLnht
bFBLAQIUAxQAAAAIAABgZF30G6SgCAEAAG8CAAA9AAAAAAAAAAAAAACkgex9AABzb3VyY2UvQ0RV
TWVkaWFQbGF5ZXJURVNUL3Jlcy9kcmF3YWJsZS9yZXRyb19idXR0b25fZ3JlZW4ueG1sUEsBAhQD
FAAAAAgAAGBkXRsrUYsYAQAA+wIAADwAAAAAAAAAAAAAAKSBT38AAHNvdXJjZS9DRFVNZWRpYVBs
YXllclRFU1QvcmVzL2RyYXdhYmxlL3JldHJvX2J1dHRvbl9zbGltLnhtbFBLAQIUAxQAAAAIAABg
ZF0hNhrpFgEAAPsCAABBAAAAAAAAAAAAAACkgcGAAABzb3VyY2UvQ0RVTWVkaWFQbGF5ZXJURVNU
L3Jlcy9kcmF3YWJsZS9yZXRyb19idXR0b25fc2xpbV9nb2xkLnhtbFBLAQIUAxQAAAAIAABgZF0m
HlBgGQEAAPsCAABCAAAAAAAAAAAAAACkgTaCAABzb3VyY2UvQ0RVTWVkaWFQbGF5ZXJURVNUL3Jl
cy9kcmF3YWJsZS9yZXRyb19idXR0b25fc2xpbV9ncmVlbi54bWxQSwECFAMUAAAACAAAYGRdU/VX
UtIAAABkAQAAOAAAAAAAAAAAAAAApIGvgwAAc291cmNlL0NEVU1lZGlhUGxheWVyVEVTVC9yZXMv
ZHJhd2FibGUvcmV0cm9fZGlzcGxheS54bWxQSwECFAMUAAAACAAAYGRdsH4JodUAAABkAQAAOQAA
AAAAAAAAAAAApIHXhAAAc291cmNlL0NEVU1lZGlhUGxheWVyVEVTVC9yZXMvZHJhd2FibGUvcmV0
cm9fZXFfcGFuZWwueG1sUEsBAhQDFAAAAAgAAGBkXa0aQmLTAAAAZAEAADYAAAAAAAAAAAAAAKSB
A4YAAHNvdXJjZS9DRFVNZWRpYVBsYXllclRFU1QvcmVzL2RyYXdhYmxlL3JldHJvX2ZyYW1lLnht
bFBLAQIUAxQAAAAIAABgZF0USaG78AAAAMEBAAA2AAAAAAAAAAAAAACkgSqHAABzb3VyY2UvQ0RV
TWVkaWFQbGF5ZXJURVNUL3Jlcy9kcmF3YWJsZS9yZXRyb190aXRsZS54bWxQSwECFAMUAAAACAAA
YGRdQ5ZC69QAAABkAQAAOAAAAAAAAAAAAAAApIFuiAAAc291cmNlL0NEVU1lZGlhUGxheWVyVEVT
VC9yZXMvZHJhd2FibGUvd2lkZ2V0X2J1dHRvbi54bWxQSwECFAMUAAAACAAAYGRdCbUZAtUAAABk
AQAAPgAAAAAAAAAAAAAApIGYiQAAc291cmNlL0NEVU1lZGlhUGxheWVyVEVTVC9yZXMvZHJhd2Fi
bGUvd2lkZ2V0X2J1dHRvbl9ncmVlbi54bWxQSwECFAMUAAAACAAAYGRdrSQOKtAAAABkAQAAOQAA
AAAAAAAAAAAApIHJigAAc291cmNlL0NEVU1lZGlhUGxheWVyVEVTVC9yZXMvZHJhd2FibGUvd2lk
Z2V0X2Rpc3BsYXkueG1sUEsBAhQDFAAAAAgAAGBkXepqhKrTAAAAZQEAADcAAAAAAAAAAAAAAKSB
8IsAAHNvdXJjZS9DRFVNZWRpYVBsYXllclRFU1QvcmVzL2RyYXdhYmxlL3dpZGdldF9mcmFtZS54
bWxQSwECFAMUAAAACAAAYGRdBH4UJhMKAADniAAANgAAAAAAAAAAAAAApIEYjQAAc291cmNlL0NE
VU1lZGlhUGxheWVyVEVTVC9yZXMvbGF5b3V0L2FjdGl2aXR5X21haW4ueG1sUEsBAhQDFAAAAAgA
AGBkXcmrELxNAgAACQkAADUAAAAAAAAAAAAAAKSBf5cAAHNvdXJjZS9DRFVNZWRpYVBsYXllclRF
U1QvcmVzL2xheW91dC93aWRnZXRfbWljcm8ueG1sUEsBAhQDFAAAAAgAAGBkXdAG3YuaAwAAtRQA
ADYAAAAAAAAAAAAAAKSBH5oAAHNvdXJjZS9DRFVNZWRpYVBsYXllclRFU1QvcmVzL2xheW91dC93
aWRnZXRfcGxheWVyLnhtbFBLAQIUAxQAAAAIAABgZF13A6HE0QUAANksAAA4AAAAAAAAAAAAAACk
gQ2eAABzb3VyY2UvQ0RVTWVkaWFQbGF5ZXJURVNUL3Jlcy9sYXlvdXQvd2lkZ2V0X3BsYXlsaXN0
LnhtbFBLAQIUAxQAAAAIAABgZF2wfU8XCwEAAEMCAAAzAAAAAAAAAAAAAACkgTSkAABzb3VyY2Uv
Q0RVTWVkaWFQbGF5ZXJURVNUL3Jlcy92YWx1ZXMvY2R1X2NvbG9ycy54bWxQSwECFAMUAAAACAAA
YGRdc+bKObYAAADrAAAASwAAAAAAAAAAAAAApIGQpQAAc291cmNlL0NEVU1lZGlhUGxheWVyVEVT
VC9yZXMvdmFsdWVzL2Zyb2dneV90ZXN0X21pc3NpbmdfZHJhd2FibGVfYWxpYXMueG1sUEsBAhQD
FAAAAAgAAGBkXXXecUvgAAAAgAIAADAAAAAAAAAAAAAAAKSBr6YAAHNvdXJjZS9DRFVNZWRpYVBs
YXllclRFU1QvcmVzL3ZhbHVlcy9zdHJpbmdzLnhtbFBLAQIUAxQAAAAIAABgZF2k7zlkTQEAACkI
AAA2AAAAAAAAAAAAAACkgd2nAABzb3VyY2UvQ0RVTWVkaWFQbGF5ZXJURVNUL3Jlcy92YWx1ZXMv
d2lkZ2V0X3N0eWxlcy54bWxQSwECFAMUAAAACAAAYGRdFCIIqwQBAADzAQAAOAAAAAAAAAAAAAAA
pIF+qQAAc291cmNlL0NEVU1lZGlhUGxheWVyVEVTVC9yZXMveG1sL3BsYXllcl93aWRnZXRfaW5m
by54bWxQSwECFAMUAAAACAAAYGRdXUkx3voAAAANAgAAPgAAAAAAAAAAAAAApIHYqgAAc291cmNl
L0NEVU1lZGlhUGxheWVyVEVTVC9yZXMveG1sL3BsYXllcl93aWRnZXRfbWljcm9faW5mby54bWxQ
SwECFAMUAAAACAAAYGRdLMSqahEBAAAmAgAAQQAAAAAAAAAAAAAApIEurAAAc291cmNlL0NEVU1l
ZGlhUGxheWVyVEVTVC9yZXMveG1sL3BsYXllcl93aWRnZXRfcGxheWxpc3RfaW5mby54bWxQSwEC
FAMUAAAACAAAYGRdobDaYicAAAAlAAAAKQAAAAAAAAAAAAAApIGerQAAc291cmNlL0NEVU1lZGlh
UGxheWVyVEVTVC9zZXR0aW5ncy5ncmFkbGVQSwECFAMUAAAACAAAYGRdaULy62IHAAA7GgAAVAAA
AAAAAAAAAAAApIEMrgAAc291cmNlL0NEVU1lZGlhUGxheWVyVEVTVC9zcmMvY29tL2dwb3MvbWVk
aWFwbGF5ZXIvY2R1L0VxdWFsaXplclBhbmVsQ29udHJvbGxlci5qYXZhUEsBAhQDFAAAAAgAAGBk
XUOSMmi5AwAAyQsAAEkAAAAAAAAAAAAAAKSB4LUAAHNvdXJjZS9DRFVNZWRpYVBsYXllclRFU1Qv
c3JjL2NvbS9ncG9zL21lZGlhcGxheWVyL2NkdS9Gb2xkZXJTY2FubmVyLmphdmFQSwECFAMUAAAA
CAAAYGRdzfGlk38CAABbBgAAUQAAAAAAAAAAAAAApIEAugAAc291cmNlL0NEVU1lZGlhUGxheWVy
VEVTVC9zcmMvY29tL2dwb3MvbWVkaWFwbGF5ZXIvY2R1L0Zyb2dneUluc3RhbGxSZWNlaXZlci5q
YXZhUEsBAhQDFAAAAAgAAGBkXbnD3beaDQAAtSwAAFAAAAAAAAAAAAAAAKSB7rwAAHNvdXJjZS9D
RFVNZWRpYVBsYXllclRFU1Qvc3JjL2NvbS9ncG9zL21lZGlhcGxheWVyL2NkdS9Gcm9nZ3lPZmZs
aW5lVXBkYXRlci5qYXZhUEsBAhQDFAAAAAgAAGBkXezDxiLqAQAAwQQAAE4AAAAAAAAAAAAAAKSB
9soAAHNvdXJjZS9DRFVNZWRpYVBsYXllclRFU1Qvc3JjL2NvbS9ncG9zL21lZGlhcGxheWVyL2Nk
dS9Gcm9nZ3lVcGRhdGVQb2xpY3kuamF2YVBLAQIUAxQAAAAIAABgZF2BowEzygEAAPUEAABUAAAA
AAAAAAAAAACkgUzNAABzb3VyY2UvQ0RVTWVkaWFQbGF5ZXJURVNUL3NyYy9jb20vZ3Bvcy9tZWRp
YXBsYXllci9jZHUvR3Bvc01lZGlhU2Vzc2lvbkNhbGxiYWNrLmphdmFQSwECFAMUAAAACAAAYGRd
Lf5/aC4kAADgrQAASAAAAAAAAAAAAAAApIGIzwAAc291cmNlL0NEVU1lZGlhUGxheWVyVEVTVC9z
cmMvY29tL2dwb3MvbWVkaWFwbGF5ZXIvY2R1L01haW5BY3Rpdml0eS5qYXZhUEsBAhQDFAAAAAgA
AGBkXXsRpbLXEgAAXlQAAE8AAAAAAAAAAAAAAKSBHPQAAHNvdXJjZS9DRFVNZWRpYVBsYXllclRF
U1Qvc3JjL2NvbS9ncG9zL21lZGlhcGxheWVyL2NkdS9NZWRpYUNvbnRyb2xTZXJ2aWNlLmphdmFQ
SwECFAMUAAAACAAAYGRdPYnwLKYCAAAbCAAATwAAAAAAAAAAAAAApIFgBwEAc291cmNlL0NEVU1l
ZGlhUGxheWVyVEVTVC9zcmMvY29tL2dwb3MvbWVkaWFwbGF5ZXIvY2R1L01pY3JvV2lkZ2V0UHJv
dmlkZXIuamF2YVBLAQIUAxQAAAAIAABgZF3qibvOHAcAAHAeAABOAAAAAAAAAAAAAACkgXMKAQBz
b3VyY2UvQ0RVTWVkaWFQbGF5ZXJURVNUL3NyYy9jb20vZ3Bvcy9tZWRpYXBsYXllci9jZHUvUGxh
eWJhY2tDb250cm9sbGVyLmphdmFQSwECFAMUAAAACAAAYGRdI1FFoj8IAAAMIwAAUAAAAAAAAAAA
AAAApIH7EQEAc291cmNlL0NEVU1lZGlhUGxheWVyVEVTVC9zcmMvY29tL2dwb3MvbWVkaWFwbGF5
ZXIvY2R1L1BsYXllcldpZGdldFByb3ZpZGVyLmphdmFQSwECFAMUAAAACAAAYGRdXFOjYtwHAADu
IAAAUgAAAAAAAAAAAAAApIGoGgEAc291cmNlL0NEVU1lZGlhUGxheWVyVEVTVC9zcmMvY29tL2dw
b3MvbWVkaWFwbGF5ZXIvY2R1L1BsYXlsaXN0V2lkZ2V0UHJvdmlkZXIuamF2YVBLAQIUAxQAAAAI
AABgZF2ILXiVjAMAADYLAABIAAAAAAAAAAAAAACkgfQiAQBzb3VyY2UvQ0RVTWVkaWFQbGF5ZXJU
RVNUL3NyYy9jb20vZ3Bvcy9tZWRpYXBsYXllci9jZHUvUXVldWVBZGFwdGVyLmphdmFQSwECFAMU
AAAACAAAYGRdqRu2c5QEAAA+DwAATQAAAAAAAAAAAAAApIHmJgEAc291cmNlL0NEVU1lZGlhUGxh
eWVyVEVTVC9zcmMvY29tL2dwb3MvbWVkaWFwbGF5ZXIvY2R1L1JldHJvQWN0aXZpdHlWaWV3Lmph
dmFQSwECFAMUAAAACAAAYGRdstUrZfgJAACIJAAASgAAAAAAAAAAAAAApIHlKwEAc291cmNlL0NE
VU1lZGlhUGxheWVyVEVTVC9zcmMvY29tL2dwb3MvbWVkaWFwbGF5ZXIvY2R1L1NwZWN0cnVtRW5n
aW5lLmphdmFQSwECFAMUAAAACAAAYGRd1Jmhx1ECAABrBwAARQAAAAAAAAAAAAAApIFFNgEAc291
cmNlL0NEVU1lZGlhUGxheWVyVEVTVC9zcmMvY29tL2dwb3MvbWVkaWFwbGF5ZXIvY2R1L1Rlc3RB
dWRpby5qYXZhUEsBAhQDFAAAAAgAAGBkXWlTFui3AAAANQEAAEUAAAAAAAAAAAAAAKSB+TgBAHNv
dXJjZS9DRFVNZWRpYVBsYXllclRFU1Qvc3JjL2NvbS9ncG9zL21lZGlhcGxheWVyL2NkdS9UcmFj
a0l0ZW0uamF2YVBLAQIUAxQAAAAIAABgZF1LEX1CmQ4AAAQ4AABLAAAAAAAAAAAAAACkgRM6AQBz
b3VyY2UvQ0RVTWVkaWFQbGF5ZXJURVNUL3NyYy9jb20vZ3Bvcy9tZWRpYXBsYXllci9jZHUvVWlG
b3JnZUFjdGl2aXR5LmphdmFQSwECFAMUAAAACAAAYGRdGLyI3UQCAAACBgAASwAAAAAAAAAAAAAA
pIEVSQEAc291cmNlL0NEVU1lZGlhUGxheWVyVEVTVC9zcmMvY29tL2dwb3MvbWVkaWFwbGF5ZXIv
Y2R1L1ZlcnRpY2FsU2Vla0Jhci5qYXZhUEsBAhQDFAAAAAgAjhJlXX7g1gxRAwAAbQUAACQAAAAA
AAAAAAAAAIABwksBAEZST0dHWV9WMDJfUExBWUxJU1RfQ0xFQU5VUF9ERUxUQS5tZFBLBQYAAAAA
UwBTAD8iAABVTwEAAAA=
__GPOS_FROGGY_ZIP_END__
