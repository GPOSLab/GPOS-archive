#!/data/data/com.termux/files/usr/bin/bash
# GPOS permanent KeyGen -- ONE zero-argument Android9 UNSIGNED native build.
# Does NOT generate keys, sign a production APK, install or replace an app.
set -euo pipefail
umask 077
if [ "$#" -ne 0 ]; then echo 'GPOS_KEYGEN=HOLD_ARGS_FORBIDDEN'; exit 64; fi
for tool in curl python3 sha256sum mktemp; do
  command -v "$tool" >/dev/null || { echo "GPOS_KEYGEN=HOLD_MISSING_TOOL:$tool"; exit 41; }
done
keyfile="$HOME/GPOS/Hands/s8.key"
[ -r "$keyfile" ] && [ -f "$keyfile" ] && [ ! -L "$keyfile" ] || { echo 'GPOS_KEYGEN=HOLD_NO_EXISTING_HANDS_KEY'; exit 41; }
key="$(cat "$keyfile")"
[[ "$key" =~ ^[A-Za-z0-9+/]{43}=$ ]] || { echo 'GPOS_KEYGEN=HOLD_HANDS_KEY_FORMAT'; exit 41; }
sourcefile="$(mktemp "${TMPDIR:-$PREFIX/tmp}/gpos-permanent-XXXXXXXX")"
trap 'rm -f -- "$sourcefile"' EXIT
curl -fsS --max-time 50 \
  -H 'x-gpos-hands-device: gpos-s8-pocketworkshop-20261023' \
  -H "x-gpos-hands-key: $key" \
  'https://jovkiokgorpwfblcmyce.supabase.co/functions/v1/gpos-s8-keygen-lilbaker-v1/permanent-source' \
  -o "$sourcefile" || { echo 'GPOS_KEYGEN=HOLD_AUTHENTICATED_BAKERY_DELIVERY'; exit 41; }
key=''
printf '5229e2b13e4cd9192b61a7d31d7ac96a55ceb4dd8f08a29df6b26ac8ac26c2c2  %s\n' "$sourcefile" | sha256sum -c --status || { echo 'GPOS_KEYGEN=HOLD_TRUSTED_SOURCE_HASH'; exit 41; }
echo 'GPOS_KEYGEN=BUILD_PERMANENT_APP_UNSIGNED_SOURCE_PIN_VERIFIED'
python3 "$sourcefile" --bake-once
