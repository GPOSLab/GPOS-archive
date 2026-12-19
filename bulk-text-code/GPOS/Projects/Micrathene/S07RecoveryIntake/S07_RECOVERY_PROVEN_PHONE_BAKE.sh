#!/data/data/com.termux/files/usr/bin/bash
# GPOS/POCKET BAKERY — MICRATHENE LOCAL ANDROID OVEN, R01.
# Existing phone tools only. No downloads, GitHub, Gradle, Windows, or installs.
# Debug key is unique to Micrathene and NEVER a KeyGen production signer.
set -Eeuo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT="$ROOT/Micrathene_S07_RECOVERY"
SRC="$PROJECT/app/src/main"
APPID='com.gpos.micrathene.s07test'
PHASE='admission'
fail(){ echo "HOLD / $PHASE: $*" >&2; exit 20; }
trap 'rc=$?; echo "HOLD / phase=$PHASE / exit=$rc / no install performed" >&2' ERR
[[ -f "$PROJECT/SHA256SUMS.txt" ]] || fail 'S07R source manifest absent'
(
 cd "$PROJECT"
 sha256sum -c SHA256SUMS.txt >/dev/null
) || fail 'S07R source differs from previously verified package; original protected'
echo 'LINE P: S07 RECOVERY 20/20 source manifest accepted'
PHASE='tool admission'
for tool in javac aapt2 d8 zipalign apksigner zip keytool sha256sum; do
 command -v "$tool" >/dev/null 2>&1 || fail "existing local $tool executable not found; no installs attempted"
done
locate_android_jar(){
 if [[ -n "${ANDROID_JAR:-}" && -f "$ANDROID_JAR" ]]; then printf '%s\n' "$ANDROID_JAR"; return 0; fi
 local root candidate
 for root in "${ANDROID_HOME:-}" "${ANDROID_SDK_ROOT:-}" "$HOME/GPOS" "$HOME/android-sdk" "$HOME/.android" "${PREFIX:-}/share" "${PREFIX:-}/opt"; do
  [[ -n "$root" && -d "$root" ]] || continue
  candidate="$(find "$root" -maxdepth 8 -type f -name android.jar -print -quit 2>/dev/null || true)"
  if [[ -n "$candidate" ]]; then printf '%s\n' "$candidate"; return 0; fi
 done
 return 1
}
SDK="$(locate_android_jar)" || fail 'existing android.jar not located in known local GPOS/SDK paths; no download attempted'
echo "LINE P: using existing android.jar: $SDK"
PHASE='workspace'
BASE="$HOME/GPOS/Micrathene/LocalBuilds"
mkdir -p "$BASE"
WORK="$(mktemp -d "$BASE/S07R-R01.XXXXXXXX")" || fail 'unable to reserve new clean work folder'
mkdir -p "$WORK/classes" "$WORK/dex"
echo "LOCAL BUILD FOLDER: $WORK"
PHASE='resource packaging'
aapt2 compile --dir "$SRC/res" -o "$WORK/res.zip"
aapt2 link -o "$WORK/res-base.apk" -I "$SDK" \
 --manifest "$SRC/AndroidManifest.xml" -R "$WORK/res.zip" \
 --min-sdk-version 28 --target-sdk-version 28
PHASE='Java compiler'
mapfile -d '' SOURCES < <(find "$SRC/java" -type f -name '*.java' -print0)
[[ ${#SOURCES[@]} -gt 0 ]] || fail 'no Java source found'
javac -encoding UTF-8 -source 8 -target 8 -cp "$SDK" -d "$WORK/classes" "${SOURCES[@]}"
PHASE='D8 dex compiler'
mapfile -d '' CLASSES < <(find "$WORK/classes" -type f -name '*.class' -print0)
[[ ${#CLASSES[@]} -gt 0 ]] || fail 'javac produced no class files'
d8 --min-api 28 --lib "$SDK" --output "$WORK/dex" "${CLASSES[@]}"
[[ -s "$WORK/dex/classes.dex" ]] || fail 'no classes.dex produced'
PHASE='APK assembly'
cp "$WORK/res-base.apk" "$WORK/unsigned.apk"
(cd "$WORK/dex" && zip -q -j "$WORK/unsigned.apk" classes.dex)
PHASE='APK alignment'
zipalign -f -p 4 "$WORK/unsigned.apk" "$WORK/aligned.apk"
zipalign -c -v 4 "$WORK/aligned.apk" >/dev/null
PHASE='disposable Micrathene-only debug signer'
SIGNERDIR="$HOME/GPOS/Micrathene/S07RecoveryTest/DebugSigner"
mkdir -p "$SIGNERDIR"
chmod 700 "$SIGNERDIR"
KEY="$SIGNERDIR/micrathene-s07r-only-debug.jks"
if [[ ! -f "$KEY" ]]; then
 echo 'Creating Micrathene-only LAB debug signer; not a permanent product/KeyGen key.'
 keytool -genkeypair -noprompt -keystore "$KEY" -storepass android \
  -keypass android -alias micrathene_s07r_lab -keyalg RSA -keysize 2048 \
  -validity 3650 -dname 'CN=Micrathene S07 Recovery Test Debug,OU=GPOS LAB,O=GPOS,C=CA' >/dev/null
 chmod 600 "$KEY"
fi
keytool -list -keystore "$KEY" -storepass android -alias micrathene_s07r_lab >/dev/null || fail 'existing lab signer could not be verified; not overwritten'
PHASE='debug APK signing'
APK="$WORK/Micrathene-Local-S07R-R01-DEBUG.apk"
apksigner sign --ks "$KEY" --ks-key-alias micrathene_s07r_lab \
 --ks-pass pass:android --key-pass pass:android --out "$APK" "$WORK/aligned.apk"
apksigner verify --verbose --print-certs "$APK" > "$WORK/SIGNATURE_VERIFY.txt"
[[ -s "$APK" ]] || fail 'debug APK missing'
PHASE='line A local artifact witness'
sha256sum "$APK" > "$WORK/APK_SHA256.txt"
if command -v aapt >/dev/null 2>&1; then
 aapt dump badging "$APK" > "$WORK/PACKAGE_INFO.txt" || fail 'aapt badging unavailable'
else
 aapt2 dump badging "$APK" > "$WORK/PACKAGE_INFO.txt" || fail 'aapt2 badging unavailable'
fi
grep -F "package: name='$APPID'" "$WORK/PACKAGE_INFO.txt" >/dev/null || fail 'binary APK package identity mismatches; DO NOT INSTALL'
echo '------------------------------------'
echo 'S07R RECOVERY TEST APK BUILT AND DEBUG-SIGNED; NOT INSTALLED'
echo "APK: $APK"
cat "$WORK/APK_SHA256.txt"
echo 'LINE A: APK signature verified; Android 9 device interaction remains OWNER HOLD'
echo 'Neither Media Player nor KeyGen was accessed or modified.'
