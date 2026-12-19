(
  set -u
  export LC_ALL=C
  echo 'GPOS_AUSWEISE=READ_ONLY_PUBLIC_IDENTITY'
  for tool in pm aapt apksigner; do
    command -v "$tool" >/dev/null 2>&1 || { echo "HOLD_MISSING_TOOL=$tool"; exit 41; }
  done
  listed="$(pm list packages 2>&1)"; code=$?
  if [ "$code" -ne 0 ]; then echo 'HOLD_PACKAGE_LIST_INACCESSIBLE'; exit 41; fi
  matches="$(printf '%s\n' "$listed" | grep -E '^package:com\.gpos\.keymakerlab(\.(permtrial|trial|uxtrial|compacttrial|sharedtrial))?$' || true)"
  if [ -z "$matches" ]; then echo 'HOLD_NO_KEYGEN_PACKAGES_VISIBLE'; exit 41; fi
  while IFS= read -r line; do
    pkg="${line#package:}"
    echo "PACKAGE=$pkg"
    located="$(pm path "$pkg" 2>/dev/null)"; code=$?
    apk="$(printf '%s\n' "$located" | sed -n 's#^package:\(.*/base\.apk\)$#\1#p' | head -n 1)"
    if [ "$code" -ne 0 ] || [ -z "$apk" ] || [ ! -r "$apk" ]; then
      echo 'STATUS=HOLD_APK_PATH_NOT_READABLE'; continue
    fi
    badging="$(aapt dump badging "$apk" 2>/dev/null)"; code=$?
    row="$(printf '%s\n' "$badging" | grep '^package: ' | head -n 1)"
    name="$(printf '%s\n' "$row" | sed -n "s/^package: name='\([^']*\)'.*/\1/p")"
    ver="$(printf '%s\n' "$row" | sed -n "s/.*versionCode='\([0-9][0-9]*\)'.*/\1/p")"
    if [ "$code" -ne 0 ] || [ "$name" != "$pkg" ] || [ -z "$ver" ]; then
      echo 'STATUS=HOLD_PACKAGE_VERSION_NOT_VERIFIED'; continue
    fi
    echo "VERSION_CODE=$ver"
    report="$(apksigner verify --min-sdk-version 28 --max-sdk-version 28 --verbose --print-certs "$apk" 2>/dev/null)"; code=$?
    if [ "$code" -ne 0 ]; then echo 'STATUS=HOLD_APKSIGNER_VERIFY'; continue; fi
    lines="$(printf '%s\n' "$report" | grep -Ei '(^Number of signers:|certificate SHA-256 digest:|^Verified using v[23])' | head -n 12 || true)"
    if ! printf '%s\n' "$lines" | grep -Eiq 'certificate SHA-256 digest:'; then
      echo 'STATUS=HOLD_PUBLIC_CERTIFICATE_REPORT_UNREADABLE'; continue
    fi
    printf '%s\n' "$lines"
    echo 'STATUS=PUBLIC_REPORT_FOR_GPOS_REVIEW'
  done <<EOF
$matches
EOF
  echo 'AUSWEISE_DONE=NO_SIGNER_OR_INSTALL_ACTION'
)
