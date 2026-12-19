bash <<'CALC'
set -euo pipefail
ROOT="$HOME/storage/shared/GPOS/APKs"
BAKER="$HOME/GPOS/LilBaker"
SHARED="$ROOT/GPOS_Calculator_v1_3_UNSIGNED.apk"
ORIGINAL="$BAKER/Calculator_v1_3_TEST_v6FYM7Xj/GPOS_Calculator_v1_3_UNSIGNED.apk"
OUT="$ROOT/GPOS_Calculator_v1_3_TEST_SIGNED.apk"
SHA="918a2a87659d46148f5a93a71c240223b8eb698b0373528bb363670db7d46fb6"
hold() { printf 'GPOS_CALC_HOLD=%s\n' "$1"; exit 1; }
[ -d "$ROOT" ] && [ ! -L "$ROOT" ] || hold APK_FOLDER_UNAVAILABLE
[ -d "$BAKER" ] && [ ! -L "$BAKER" ] || hold BAKER_UNAVAILABLE
if [ -e "$SHARED" ] || [ -L "$SHARED" ]; then
  SRC="$SHARED"
else
  SRC="$ORIGINAL"
  echo 'USING_EXISTING_LILBAKER_ORIGINAL'
fi
[ -f "$SRC" ] && [ ! -L "$SRC" ] || hold ORIGINAL_APK_NOT_FOUND
printf '%s  %s\n' "$SHA" "$SRC" | sha256sum -c - >/dev/null || hold ORIGINAL_HASH_MISMATCH
[ ! -e "$OUT" ] && [ ! -L "$OUT" ] || hold SIGNED_APK_ALREADY_EXISTS
KEY="$BAKER/.calc_once_$$.p12"
TEMP="$BAKER/.calc_once_$$.apk"
[ ! -e "$KEY" ] && [ ! -L "$KEY" ] && [ ! -e "$TEMP" ] && [ ! -L "$TEMP" ] || hold TEMP_NAME_CONFLICT
trap 'rm -f -- "$KEY" "$TEMP"' EXIT
keytool -genkeypair -noprompt -keystore "$KEY" -storetype PKCS12 \
  -storepass android -keypass android -alias calc_once \
  -keyalg RSA -keysize 2048 -validity 365 \
  -dname 'CN=GPOS Calculator One-Time Test,O=GPOS,C=CA' \
  >/dev/null 2>&1 || hold TEMP_SIGNER_FAILED
apksigner sign --min-sdk-version 29 --ks "$KEY" --ks-type PKCS12 \
  --ks-key-alias calc_once --ks-pass pass:android \
  --key-pass pass:android --out "$TEMP" "$SRC" || hold APK_SIGN_FAILED
apksigner verify --min-sdk-version 29 --max-sdk-version 29 "$TEMP" \
  >/dev/null || hold SIGNATURE_VERIFY_FAILED
BADGING="$(aapt2 dump badging "$TEMP")" || hold BADGING_FAILED
case "$BADGING" in
  *"package: name='com.gpos.calculator' versionCode='4'"*) ;;
  *) hold WRONG_PACKAGE ;;
esac
cp -n -- "$TEMP" "$OUT" || hold COPY_FAILED
cmp -s -- "$TEMP" "$OUT" || hold COPY_MISMATCH
apksigner verify --min-sdk-version 29 --max-sdk-version 29 "$OUT" \
  >/dev/null || hold FINAL_VERIFY_FAILED
rm -f -- "$KEY" "$TEMP" || hold CLEANUP_FAILED
[ ! -e "$KEY" ] && [ ! -e "$TEMP" ] || hold CLEANUP_FAILED
trap - EXIT
printf 'GPOS_CALCULATOR_SIGNED_APK_PASS\n'
printf 'LOCATION=Internal storage/GPOS/APKs/GPOS_Calculator_v1_3_TEST_SIGNED.apk\n'
sha256sum "$OUT"
printf 'TEMP_KEY_REMOVED=YES\n'
printf 'INSTALL=MANUAL_TEST_NEXT\n'
CALC
