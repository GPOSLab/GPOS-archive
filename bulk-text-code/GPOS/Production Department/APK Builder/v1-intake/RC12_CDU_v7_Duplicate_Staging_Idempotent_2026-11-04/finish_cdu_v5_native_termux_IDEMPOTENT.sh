#!/data/data/com.termux/files/usr/bin/bash
# GPOS CDU v5 — native ZIP alignment, PRIVATE TEST signing, verified TEST staging.
# Continue exactly one precompiled v5 scratch APK. No compile, installation or original-player writes.
(
set -Eeuo pipefail
umask 077
hold(){ printf 'CDU_FINISH_HOLD=%s\n' "$*" >&2; exit 69; }
trap 'printf "CDU_FINISH_HOLD=UNEXPECTED_FAILURE_AT_LINE_%s\n" "$LINENO" >&2' ERR
root="$HOME/GPOS/LilBaker"
[ -d "$root" ] && [ ! -L "$root" ] || hold 'LilBaker root unavailable or symlink'
for x in "$PREFIX/bin/zipalign" aapt2 apksigner keytool unzip sha256sum python3; do
  if [ "$x" = "$PREFIX/bin/zipalign" ]; then [ -x "$x" ] || hold 'native zipalign not installed';
  else command -v "$x" >/dev/null || hold "missing existing tool $x"; fi
done
shopt -s nullglob
sources=()
for f in "$root"/CDU_TEST_ONE_BUN_*/apk/with-dex.apk; do
  w="${f%/apk/with-dex.apk}"
  [ -f "$f" ] && [ ! -L "$f" ] && [ ! -L "$w" ] && [ -f "$w/project/res/values/cdu_test_forge_reference_alias.xml" ] && sources+=("$f")
done
printf 'CDU_V5_CANDIDATES=%s\n' "${#sources[@]}"
[ "${#sources[@]}" -eq 1 ] || hold 'expected exactly one admitted v5 artifact'
source="${sources[0]}"
[ "$(stat -c %s "$source")" = 24480767 ] || hold 'v5 unsigned file size mismatch'
expected='2998876745c4fbd9a839d99d5fbd1e559e46fb5d1d5b947ab2f83ccee912debd'
printf '%s  %s\n' "$expected" "$source" | sha256sum -c --status || hold 'v5 unsigned SHA-256 mismatch'
printf 'CDU_V5_UNSIGNED_SHA256_PIN=PASS\n'
work="$(mktemp -d "$root/.cdu-finish-XXXXXXXX")" || hold 'temporary workspace unavailable'
[ -d "$work" ] && [ ! -L "$work" ] || hold 'temporary workspace unsafe'
trap 'rm -rf -- "$work"' EXIT
"$PREFIX/bin/zipalign" -f -p 4 "$source" "$work/aligned.apk" || hold 'native alignment failed'
"$PREFIX/bin/zipalign" -c -p 4 "$work/aligned.apk" || hold 'native alignment verify failed'
pre="$(aapt2 dump badging "$work/aligned.apk")" || hold 'pre-sign manifest unreadable'
printf '%s\n' "$pre" | grep -Fq "package: name='com.gpos.mediaplayer.cdu' versionCode='1'" || hold 'wrong test package/version'
printf '%s\n' "$pre" | grep -Fq "launchable-activity: name='com.gpos.mediaplayer.cdu.MainActivity'" || hold 'wrong launcher'
keydir="$root/CDU_Test_Signer"
[ ! -L "$keydir" ] || hold 'test signer folder is symlink'
mkdir -p "$keydir"
key="$keydir/cdu-test-only.jks"
[ ! -L "$key" ] || hold 'test key is symlink'
if [ -e "$key" ]; then
  [ -f "$key" ] || hold 'test key is not regular file'
else
  keytool -genkeypair -noprompt -keystore "$key" -storepass android -keypass android -alias cdutest -dname 'CN=GPOS CDU TEST ONLY,O=GPOS,C=CA' -keyalg RSA -keysize 2048 -validity 3650 >/dev/null 2>&1 || hold 'test-only key creation failed'
fi
keytool -list -keystore "$key" -storepass android -alias cdutest >/dev/null 2>&1 || hold 'test-only signer unreadable'
final="$work/CDU-Media-Player-v0.1-TEST.apk"
apksigner sign --ks "$key" --ks-pass pass:android --key-pass pass:android --ks-key-alias cdutest --out "$final" "$work/aligned.apk" || hold 'TEST signing failed'
apksigner verify --min-sdk-version 28 --verbose "$final" || hold 'Android9 signature verification failed'
badge="$(aapt2 dump badging "$final")" || hold 'signed APK badging failed'
printf '%s\n' "$badge" | grep -Fq "package: name='com.gpos.mediaplayer.cdu' versionCode='1'" || hold 'signed package/version wrong'
printf '%s\n' "$badge" | grep -Fq "launchable-activity: name='com.gpos.mediaplayer.cdu.MainActivity'" || hold 'signed launcher wrong'
unzip -Z1 "$final" > "$work/entries" || hold 'signed APK ZIP inventory invalid'
for member in classes.dex lib/arm64-v8a/libvlc.so lib/arm64-v8a/libvlcjni.so lib/arm64-v8a/libc++_shared.so; do
  grep -Fxq "$member" "$work/entries" || hold "required payload missing: $member"
done
hash="$(sha256sum "$final" | cut -d' ' -f1)"
# Termux's conventional ~/storage/shared is an EXPECTED symlink into Android shared storage.
# Resolve and validate that exact alias to the trusted primary shared-storage root;
# reject arbitrary symlink targets, absent permissions, and all symlinked GPOS descendants.
[ -d "$HOME/storage" ] && [ ! -L "$HOME/storage" ] || hold 'Termux storage parent missing or unsafe'
shared_root="$(python3 - "$HOME/storage/shared" <<'GPOS_TERMUX_SHARED_ROOT'
import pathlib,sys
alias=pathlib.Path(sys.argv[1]); primary=pathlib.Path('/storage/emulated/0')
try:
 if not alias.is_symlink() or not alias.is_dir() or not primary.is_dir() or not alias.samefile(primary):
  raise ValueError('Termux shared-storage alias is not the canonical Android primary storage')
 print(primary.resolve(strict=True))
except (ValueError,OSError):
 sys.exit(69)
GPOS_TERMUX_SHARED_ROOT
)" || hold 'Termux shared-storage link not verified (no files changed)'
[ -n "$shared_root" ] || hold 'canonical shared root missing'
visible="$shared_root/GPOS"
for parent in "$visible" "$visible/APKs" "$visible/APKs/TEST" "$visible/Downloads"; do
  [ -d "$parent" ] && [ ! -L "$parent" ] || hold "missing or unsafe GPOS shared folder: $parent"
done
printf 'CDU_TERMUX_SHARED_ALIAS=VERIFIED_PRIMARY_STORAGE\n'
dest="$visible/APKs/TEST/CDUMediaPlayer"
[ ! -L "$dest" ] || hold 'TEST shelf is symlink'
mkdir -p "$dest"
filename="CDU-Media-Player-v0.1-TEST-${hash:0:12}.apk"
python3 - "$final" "$dest/$filename" "$visible/Downloads/$filename" "$hash" <<'PY' || hold 'verified TEST shelf copies failed'
import hashlib,os,pathlib,shutil,stat,sys
src=pathlib.Path(sys.argv[1]);outputs=[pathlib.Path(x) for x in sys.argv[2:4]];pin=sys.argv[4]
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1024*1024),b''):h.update(b)
 return h.hexdigest()
if sha(src)!=pin:raise ValueError('SOURCE_HASH_CHANGED')
# Reuse ONLY exact existing verified bytes. A name collision is not authorization
# to overwrite, rename, delete, follow a symlink, or claim a staged APK PASS.
existing=[]
for p in outputs:
 try: mode=p.lstat().st_mode
 except FileNotFoundError: existing.append(False);continue
 if not stat.S_ISREG(mode):raise ValueError('UNSAFE_EXISTING_TEST_OUTPUT:'+str(p))
 if p.stat().st_size!=src.stat().st_size or sha(p)!=pin:
  raise ValueError('EXISTING_TEST_OUTPUT_HASH_MISMATCH:'+str(p))
 existing.append(True)
created=[]
try:
 for p,reuse in zip(outputs,existing):
  if reuse:continue
  flags=os.O_CREAT|os.O_EXCL|os.O_WRONLY|getattr(os,'O_NOFOLLOW',0)
  fd=os.open(str(p),flags,0o600);created.append(p)
  with os.fdopen(fd,'wb') as out,src.open('rb') as f:
   shutil.copyfileobj(f,out,1024*1024);out.flush();os.fsync(out.fileno())
  if sha(p)!=pin:raise ValueError('TEST_COPY_HASH_MISMATCH:'+str(p))
except Exception:
 for p in created:
  try:p.unlink()
  except OSError:pass
 raise
# Final readback, including reused outputs.
if not all(p.is_file() and not p.is_symlink() and sha(p)==pin for p in outputs):
 raise ValueError('FINAL_TEST_COPY_HASH_MISMATCH')
print('CDU_TEST_SHELVES_SHA256_MATCH=2',flush=True)
print('CDU_TEST_SHELVES_REUSED='+str(sum(existing)),flush=True)
PY
printf 'CDU_TEST_NATIVE_APK=PASS\nPACKAGE=com.gpos.mediaplayer.cdu\nVERSION_CODE=1\nAPK_SHA256=%s\nSHELF=%s\nINSTALL=NOT_RUN\nPLAYBACK=NOT_TESTED\n' "$hash" "$dest/$filename"
)
