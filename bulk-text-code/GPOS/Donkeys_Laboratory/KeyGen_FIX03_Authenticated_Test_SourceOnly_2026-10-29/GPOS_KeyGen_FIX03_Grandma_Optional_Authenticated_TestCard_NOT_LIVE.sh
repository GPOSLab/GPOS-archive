#!/data/data/com.termux/files/usr/bin/bash
# GPOS KeyGen old Grandma route: AUTHENTICATED, SHA256-gated, synthetic one-shot.
# STAGED ONLY. DO NOT RUN until existing v9 Bakery additive route is approved AND live-verified.
# This card does not install an APK, touch LAB06, create a permanent key, or upload secrets.
(
  set -euo pipefail
  umask 077
  keyfile="$HOME/GPOS/Hands/s8.key"
  device='gpos-s8-pocketworkshop-20261023'
  base='https://jovkiokgorpwfblcmyce.supabase.co/functions/v1/gpos-s8-keygen-lilbaker-v1'
  expected='e0396b6dbd632d1913a022c73b81b1c2cb5d43e1ff32fea3835c049127d01499'
  if [ ! -r "$keyfile" ]; then echo 'KEYGEN_CARD=HOLD_NO_EXISTING_HANDS_KEY'; exit 41; fi
  command -v curl >/dev/null && command -v sha256sum >/dev/null && command -v python3 >/dev/null || { echo 'KEYGEN_CARD=HOLD_MISSING_LOCAL_TOOL'; exit 41; }
  key="$(cat "$keyfile")"
  if [ "${#key}" -ne 44 ]; then echo 'KEYGEN_CARD=HOLD_INVALID_EXISTING_HANDS_KEY'; exit 41; fi
  tempbase="${TMPDIR:-$HOME/.tmp}"
  [ -d "$tempbase" ] && [ -w "$tempbase" ] || { echo 'KEYGEN_CARD=HOLD_PRIVATE_TEMP_DIRECTORY_MISSING'; exit 41; }
  work="$(mktemp -d "$tempbase/gpos-keygen-synthetic-XXXXXXXX")"
  trap 'rm -rf -- "$work"' EXIT
  # The private file is ephemeral and extensionless. This is NOT a manual .py download.
  if ! curl --fail --silent --show-error --max-time 40 \
       -H "x-gpos-hands-device: $device" -H "x-gpos-hands-key: $key" \
       "$base/gposkey1-synthetic-source" -o "$work/verified-source"; then
    echo 'KEYGEN_CARD=HOLD_BAKERY_SOURCE_NOT_DELIVERED'; exit 41
  fi
  key=''
  actual="$(sha256sum "$work/verified-source" | cut -d ' ' -f 1)"
  if [ "$actual" != "$expected" ]; then echo 'KEYGEN_CARD=HOLD_SOURCE_SHA256_MISMATCH'; exit 41; fi
  echo 'KEYGEN_CARD=FIX03_AUTHENTICATED_SOURCE_VERIFIED'
  if python3 "$work/verified-source"; then result=0; else result=$?; fi
  echo "KEYGEN_CARD_NATIVE_EXIT=$result"
  exit "$result"
)
