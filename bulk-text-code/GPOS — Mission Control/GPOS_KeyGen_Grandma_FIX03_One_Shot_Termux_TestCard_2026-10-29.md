# GPOS KeyGen — Grandma manual Termux test card (LIVE Bakery v10)

**Date:** 2026-10-29 (Toronto). **Owner stage:** manually paste one command in existing Galaxy S8 Termux. **GPOS stage:** inspect screenshot, record evidence, and investigate *only* any proven failure.

## Beer English

The corrected FIX03 synthetic signing recipe is now offered through our **existing** authenticated Lil Baker. No extra `.py` in Downloads. This one-time card fetches a private, temporary, extensionless source into Termux, SHA-256 checks the exact expected bytes, then runs a synthetic-only Android 9 APK signing test. The source is not a production key or a phone app.

**Before starting:** Use existing Termux with its established GPOS Hands key and existing Lil Baker Android tools. No packages to install. No real passwords. No phone app installation or removal.

## Paste the complete command in Termux — once only

```sh
#!/data/data/com.termux/files/usr/bin/bash
# GPOS KeyGen old Grandma route: AUTHENTICATED, SHA256-gated, synthetic one-shot.
# LIVE v10 source readback VERIFIED. Execute once manually on Grandma; stop at HOLD.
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
```

**If the card prints `HOLD`, `KEYGEN_CARD=HOLD_*`, `GPOS_ANDROID9_NATIVE_TRIAL_EXIT` nonzero, or curl error: STOP.** Send a screenshot showing the final public lines. Do not rerun, download Python files, install tools, or attempt a permanent key. If the output says PASS, screenshot the public verdict and test exit; we will check certificate and tamper evidence before claiming acceptance. Never share `$HOME/GPOS/Hands/s8.key`, key envelopes, `.p12` files, private keys, passphrases or raw key materials.

**Proof level:** Supabase **ACTIVE v10 and exact server source readback** are verified. **Real HTTP authenticated delivery and native Android APK signing are not yet verified**; your single card checks these. No GitHub/RDC/Grandpa. LAB06 original installation remains untouched.
