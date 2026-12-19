#!/data/data/com.termux/files/usr/bin/bash
# GPOS existing Production Factory / AUSWEISE — KeyGen signer inventory
# READ ONLY. Does not build/install/delete anything, read/export keys or passwords,
# save output, upload anything, or change phone settings. Android 9 / Termux.
# Purpose: observe installed PACKAGE + VERSION + PUBLIC signing CERTIFICATE only.
set -u
export LC_ALL=C
printf 'GPOS_KEYGEN_AUSWEISE_READ_ONLY_V1\n'
printf 'PHONE_ACTIONS=NONE; NO_KEY_OR_PASSWORD_ACCESS; NO_FILES_WRITTEN\n'

if ! command -v pm >/dev/null 2>&1; then
  printf 'OVERALL=HOLD_PM_COMMAND_MISSING\n'
  exit 20
fi
for tool in aapt apksigner; do
  if ! command -v "$tool" >/dev/null 2>&1; then
    printf 'OVERALL=HOLD_MISSING_%s\n' "$tool"
    exit 21
  fi
done

found=0
held=0
for pkg in \
  com.gpos.keymakerlab \
  com.gpos.keymakerlab.permtrial \
  com.gpos.keymakerlab.trial \
  com.gpos.keymakerlab.uxtrial \
  com.gpos.keymakerlab.compacttrial \
  com.gpos.keymakerlab.sharedtrial; do
  printf '\nPACKAGE=%s\n' "$pkg"
  raw="$(pm path "$pkg" 2>&1)"
  code=$?
  if [ "$code" -ne 0 ] || printf '%s\n' "$raw" | grep -Eiq 'permission denied|securityexception|exception|error:'; then
    printf 'STATUS=HOLD_PM_PATH_INACCESSIBLE\n'
    held=$((held+1))
    continue
  fi
  apk="$(printf '%s\n' "$raw" | sed -n 's/^package:\(.*\/base\.apk\)$/\1/p' | head -n 1)"
  if [ -z "$apk" ]; then
    if printf '%s\n' "$raw" | grep -q '^package:'; then
      printf 'STATUS=HOLD_BASE_APK_PATH_UNRESOLVED\n'
      held=$((held+1))
    else
      printf 'STATUS=NOT_INSTALLED_OR_NOT_VISIBLE\n'
    fi
    continue
  fi
  if [ ! -r "$apk" ]; then
    printf 'STATUS=HOLD_INSTALLED_APK_NOT_READABLE\n'
    held=$((held+1))
    continue
  fi
  badging="$(aapt dump badging "$apk" 2>/dev/null)"
  badge_status=$?
  if [ "$badge_status" -ne 0 ]; then
    printf 'STATUS=HOLD_BADGING_UNAVAILABLE\n'
    held=$((held+1))
    continue
  fi
  version="$(printf '%s\n' "$badging" | sed -n "s/^package: name='[^']*' versionCode='\([0-9][0-9]*\)'.*/\1/p" | head -n 1)"
  badged_pkg="$(printf '%s\n' "$badging" | sed -n "s/^package: name='\([^']*\)'.*/\1/p" | head -n 1)"
  if [ -z "$version" ] || [ "$badged_pkg" != "$pkg" ]; then
    printf 'STATUS=HOLD_BADGING_PACKAGE_OR_VERSION_MISMATCH\n'
    held=$((held+1))
    continue
  fi
  verified="$(apksigner verify --min-sdk-version 28 --max-sdk-version 28 --verbose --print-certs "$apk" 2>&1)"
  verify_status=$?
  if [ "$verify_status" -ne 0 ]; then
    printf 'STATUS=HOLD_SIGNATURE_VERIFICATION_FAILED\n'
    held=$((held+1))
    continue
  fi
  pin="$(printf '%s\n' "$verified" | sed -n 's/^Signer #1 certificate SHA-256 digest: \([0-9a-fA-F]*\).*/\1/p' | head -n 1 | tr 'A-F' 'a-f')"
  count="$(printf '%s\n' "$verified" | sed -n 's/^Number of signers: \([0-9][0-9]*\).*/\1/p' | head -n 1)"
  if [ "${#pin}" -ne 64 ] || [ "$count" != '1' ] || ! printf '%s' "$pin" | grep -Eq '^[0-9a-f]{64}$'; then
    printf 'STATUS=HOLD_SIGNER_PIN_OR_COUNT_UNVERIFIED\n'
    held=$((held+1))
    continue
  fi
  printf 'STATUS=PUBLIC_SIGNER_VERIFIED\nVERSION_CODE=%s\nCERT_SHA256=%s\n' "$version" "$pin"
  found=$((found+1))
done
printf '\nPUBLIC_IDENTITIES_VERIFIED=%s\nHELD_ENTRIES=%s\n' "$found" "$held"
if [ "$held" -gt 0 ]; then
  printf 'OVERALL=PARTIAL_READ_ONLY_HOLD\n'
  exit 22
fi
if [ "$found" -eq 0 ]; then
  printf 'OVERALL=HOLD_NO_KEYGEN_PACKAGES_VISIBLE\n'
  exit 23
fi
printf 'OVERALL=READ_ONLY_INVENTORY_COMPLETE\n'
printf 'NEXT=GPOS_COMPARES_LINEAGE; NO_SIGNER_CREATION_OR_INSTALL_AUTHORIZED\n'
