(
  set -euo pipefail
  umask 077
  keyfile="$HOME/GPOS/Hands/s8.key"
  base='https://jovkiokgorpwfblcmyce.supabase.co/functions/v1/gpos-s8-keygen-lilbaker-v1'
  expected='de43e219f9d57cced62f76177035fc218aee57ca324392f367365499ef5f4f76'
  device='gpos-s8-pocketworkshop-20261023'
  if [ ! -r "$keyfile" ]; then echo 'GPOS_CARD=HOLD_NO_HANDS_KEY'; exit 41; fi
  for tool in curl sha256sum python3; do
    command -v "$tool" >/dev/null || { echo "GPOS_CARD=HOLD_MISSING_$tool"; exit 41; }
  done
  key="$(cat "$keyfile")"
  if [ "${#key}" -ne 44 ]; then echo 'GPOS_CARD=HOLD_INVALID_HANDS_KEY'; exit 41; fi
  tmpbase="${TMPDIR:-$PREFIX/tmp}"
  if [ ! -d "$tmpbase" ] || [ ! -w "$tmpbase" ]; then echo 'GPOS_CARD=HOLD_PRIVATE_TEMP'; exit 41; fi
  work="$(mktemp -d "$tmpbase/gpos-keygen-v11-XXXXXXXX")" || { echo 'GPOS_CARD=HOLD_MKTEMP'; exit 41; }
  trap 'rm -rf -- "$work"' EXIT
  if ! curl -fsS --max-time 40 \
      -H "x-gpos-hands-device: $device" \
      -H "x-gpos-hands-key: $key" \
      "$base/gposkey1-synthetic-source" -o "$work/fixture"; then
    key=''; echo 'GPOS_CARD=HOLD_DELIVERY'; exit 41
  fi
  key=''
  actual="$(sha256sum "$work/fixture" | cut -d ' ' -f1)"
  if [ "$actual" != "$expected" ]; then echo 'GPOS_CARD=HOLD_SOURCE_SHA256'; exit 41; fi
  echo 'GPOS_CARD=V11_AUTHENTICATED_SOURCE_VERIFIED'
  if python3 "$work/fixture"; then rc=0; else rc=$?; fi
  echo "GPOS_CARD_NATIVE_EXIT=$rc"
  exit "$rc"
)
