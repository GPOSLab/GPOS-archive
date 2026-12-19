#!/data/data/com.termux/files/usr/bin/bash
# ONE Key Generator v2.3 test bake from existing GPOS Lil Baker.
# Reads existing Owner-local APK signer, never creates a new signing identity.
# Never installs, launches, overwrites v1, or touches encrypted key backups.
(
set -euo pipefail
umask 077
fail() { echo "GPOS_V2_HOLD: $*" >&2; exit 69; }
ROOT="$HOME/GPOS/LilBaker_KeyGen"
PATH="$ROOT/bin:$PATH"; export PATH
OUT_ROOT="$HOME/storage/shared/GPOS/APKs/TEST"
DEST="$OUT_ROOT/KeyGen"
V1="$ROOT/runs/PERMANENT_gyk9wfnp/native-out/GPOS_KeyGen_PERMANENT_v1_SIGNED.apk"
SIGNER="$HOME/GPOS/KeyGen_Signer_Custody/GPOSKEY1_RELEASE_v1.p12"
PASSWORD="$HOME/GPOS/KeyGen_Signer_Custody/GPOSKEY1_PASSWORD_LOCAL_KEEP_PRIVATE"
Z="$ROOT/bin/zipalign"
KFILE="$HOME/GPOS/Hands/s8.key"
API='https://jovkiokgorpwfblcmyce.supabase.co/functions/v1/gpos-keygen-v2-source-shelf/v2-source'
SOURCE_SHA='9099c1b740f7eeb4360c4e46927db82735d991b7b8bb81d00f6793d831bb1dd3'
for prog in curl python3 sha256sum aapt2 apksigner keytool cmp mktemp sed; do
  command -v "$prog" >/dev/null || fail "Missing existing bakery tool: $prog"
done
for f in "$V1" "$SIGNER" "$PASSWORD" "$Z" "$KFILE"; do
  [ -f "$f" ] && [ ! -L "$f" ] || fail "Missing or unsafe existing GPOS file: $(basename "$f")"
done
[ -x "$Z" ] || fail 'Existing Lil Baker aligner unavailable'
[ -d "$OUT_ROOT" ] && [ ! -L "$OUT_ROOT" ] || fail 'Existing canonical TEST directory unavailable'
[ ! -L "$DEST" ] || fail 'Unsafe TEST/KeyGen destination'
AUTH="$(cat "$KFILE")"
[[ "$AUTH" =~ ^[A-Za-z0-9+/]{43}=$ ]] || fail 'Existing bakery authentication invalid'
TMP="$(mktemp -d "$ROOT/runs/.v2-bake-XXXXXXXX")"
trap 'unset AUTH GPOS_PASS; rm -rf -- "$TMP"' EXIT
curl -fsS --max-time 90 \
 -H 'x-gpos-hands-device: gpos-s8-pocketworkshop-20261023' \
 -H "x-gpos-hands-key: $AUTH" "$API" -o "$TMP/recipe.py" || fail 'Authenticated Lil Baker v2 delivery failed'
unset AUTH
printf '%s  %s\n' "$SOURCE_SHA" "$TMP/recipe.py" | sha256sum -c --status || fail 'Source pin mismatch: not baking'
echo 'GPOS_V2=SOURCE_PIN_VERIFIED; BAKING_ON_GRANDMA'
python3 "$TMP/recipe.py" --bake-once > "$TMP/build.log" 2>&1 || { tail -n 18 "$TMP/build.log"; fail 'Native APK bake failed'; }
unsigned="$(sed -n 's/^GPOS_KEYGEN_V2_UNSIGNED=//p' "$TMP/build.log")"
case "$unsigned" in "$ROOT"/runs/PERMANENT_*/native-out/GPOS_KeyGen_PERMANENT_v2_UNSIGNED.apk) ;; *) fail 'Unexpected unsigned artifact path';; esac
[ -f "$unsigned" ] && [ ! -L "$unsigned" ] || fail 'Unsigned v2 APK missing'
[ "$(grep -c '^GPOS_KEYGEN_V2_UNSIGNED=' "$TMP/build.log")" -eq 1 ] || fail 'Multiple or missing build artifacts'
aapt2 dump badging "$V1" > "$TMP/v1.badging" || fail 'Cannot inspect installed-lineage APK'
aapt2 dump badging "$unsigned" > "$TMP/v2.badging" || fail 'Cannot inspect new APK manifest'
grep -q "^package: name='com.gpos.keymakerlab.permanent' versionCode='1'" "$TMP/v1.badging" || fail 'Original package identity/version mismatch'
grep -q "^package: name='com.gpos.keymakerlab.permanent' versionCode='2'" "$TMP/v2.badging" || fail 'New package identity/version mismatch'
GPOS_PASS="$(cat "$PASSWORD")"; export GPOS_PASS
keytool -list -storetype PKCS12 -keystore "$SIGNER" -alias GPOSKEY1 -storepass:env GPOS_PASS >/dev/null || fail 'Existing GPOSKEY1 cannot be opened'
"$Z" -f -p 4 "$unsigned" "$TMP/aligned.apk" || fail 'Alignment failed'
apksigner sign --ks "$SIGNER" --ks-type PKCS12 --ks-key-alias GPOSKEY1 \
  --ks-pass env:GPOS_PASS --key-pass env:GPOS_PASS \
  --v1-signing-enabled true --v2-signing-enabled true \
  --out "$TMP/v2.signed.apk" "$TMP/aligned.apk" || fail 'v2 APK signing failed'
unset GPOS_PASS
apksigner verify --min-sdk-version 28 --print-certs "$V1" > "$TMP/v1.certs" || fail 'v1 certificate verification failed'
apksigner verify --min-sdk-version 28 --print-certs "$TMP/v2.signed.apk" > "$TMP/v2.certs" || fail 'v2 certificate verification failed'
C1="$(sed -n 's/^Signer #1 certificate SHA-256 digest: //p' "$TMP/v1.certs")"
C2="$(sed -n 's/^Signer #1 certificate SHA-256 digest: //p' "$TMP/v2.certs")"
[ -n "$C1" ] && [ "$C1" = "$C2" ] || fail 'STOP: v2 APK signer differs from v1'
mkdir -p "$DEST" || fail 'Cannot access canonical KeyGen TEST directory'
[ ! -L "$DEST" ] || fail 'TEST/KeyGen is unsafe'
APK="$DEST/GPOS_Key_Generator_v2.3_TEST_SIGNED.apk"
if [ -e "$APK" ] || [ -L "$APK" ]; then
  [ ! -L "$APK" ] && cmp -s "$TMP/v2.signed.apk" "$APK" || fail 'Existing test APK differs; no overwrite'
else
  cp -n "$TMP/v2.signed.apk" "$APK" || fail 'Cannot stage v2 test APK'
  cmp -s "$TMP/v2.signed.apk" "$APK" || fail 'Staged APK differs'
fi
printf 'GPOS_V2_TEST_BUN=SIGNED_AND_STAGED\nLOCATION=Internal storage/GPOS/APKs/TEST/KeyGen/\nAPK=%s\nSHA256=' "$(basename "$APK")"
sha256sum "$APK" | cut -d' ' -f1
printf 'V1_APK_CERT_SHA256=%s\nV2_APK_CERT_SHA256=%s\nRELEASED=UNTOUCHED\nINSTALL=NOT_STARTED\n' "$C1" "$C2"
)
