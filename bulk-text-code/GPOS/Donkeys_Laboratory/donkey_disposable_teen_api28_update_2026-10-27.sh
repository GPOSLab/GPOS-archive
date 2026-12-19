#!/usr/bin/env bash
# GPOS K08 Disposable Teen - API28 PackageManager real emulator evidence. Never phone or production.
set -euo pipefail
umask 077
[[ "${RUNNER_TEMP:-}" == /home/runner/* ]] || { echo 'HOLD_WRONG_HOST'; exit 42; }
STORE="$RUNNER_TEMP/gpos-teen-api28-update"
[[ -d "$STORE" && "$(stat -c '%a' "$STORE")" == 700 ]] || { echo 'HOLD_TEST_STAGE_MISSING'; exit 42; }
for f in v1.apk v2.apk wrong-v2.apk; do [[ -s "$STORE/$f" && "$(stat -c '%a' "$STORE/$f")" == 600 ]] || exit 42; done
SDK="$(adb shell getprop ro.build.version.sdk | tr -d '\r')"
[[ "$SDK" == 28 ]] || { echo "HOLD_EXPECTED_API28_GOT_$SDK"; exit 42; }
PKG='com.gpos.disposableteen.installqa'
RECEIVER="$PKG/com.gpos.keymakerlab.LabUpdateStateProbeReceiver"
ACTION='com.gpos.keymakerlab.DONKEY_K08_DATA_CANARY'
# An unmodified GPOS K08 receiver, but the package name is a NEW distinct test-only app.
# Do not disturb existing packages, even on the disposable emulator.
if adb shell pm list packages | tr -d '\r' | grep -Fx "package:$PKG" >/dev/null; then
  echo 'HOLD_TEST_PACKAGE_ALREADY_INSTALLED'; exit 42
fi
version_is() { adb shell dumpsys package "$PKG" | tr -d '\r' | grep -Eq "versionCode=$1([^0-9]|$)"; }
canary_check() {
  local want="$1" log
  adb logcat -c
  adb shell am broadcast -n "$RECEIVER" -a "$ACTION" --es operation READ >/dev/null
  log="$(adb logcat -d -s GPOS_K08_DATA:I '*:S' 2>/dev/null || true)"
  grep -Fq "DONKEY_K08_DATA_READ_SHA256=$want" <<<"$log" && ! grep -Fq 'DONKEY_K08_DATA_FAIL' <<<"$log"
}
# v1: v2-only signature from original KeyCreator; v2: v3-only from SAME identity.
adb install "$STORE/v1.apk" >"$STORE/install-v1.log" 2>&1
cat "$STORE/install-v1.log"
grep -Fq 'Success' "$STORE/install-v1.log" && version_is 1 || { echo 'FAIL_API28_FIRST_INSTALL'; exit 42; }
echo 'PASS_ANDROID9_EMULATOR_FIRST_INSTALL'
MARKER="$(openssl rand -hex 24)"
[[ "$MARKER" =~ ^[a-f0-9]{48}$ ]]
EXPECTED_SHA="$(printf '%s' "$MARKER" | sha256sum | cut -d' ' -f1)"
adb logcat -c
adb shell am broadcast -n "$RECEIVER" -a "$ACTION" --es operation WRITE --es canary "$MARKER" >/dev/null
unset MARKER
WRITTEN="$(adb logcat -d -s GPOS_K08_DATA:I '*:S' 2>/dev/null || true)"
grep -Fq "DONKEY_K08_DATA_WRITE_SHA256=$EXPECTED_SHA" <<<"$WRITTEN" || { echo 'FAIL_V1_PRIVATE_CANARY_WRITE'; exit 42; }
echo 'PASS_ANDROID9_APP_PRIVATE_DATA_WRITE'
adb install -r "$STORE/v2.apk" >"$STORE/install-v2.log" 2>&1
cat "$STORE/install-v2.log"
grep -Fq 'Success' "$STORE/install-v2.log" && version_is 2 || { echo 'FAIL_SAME_SIGNER_UPDATE'; exit 42; }
canary_check "$EXPECTED_SHA" || { echo 'FAIL_PRIVATE_DATA_LOST_AFTER_UPDATE'; exit 42; }
echo 'PASS_ANDROID9_SAME_SIGNER_V2_TO_V3_SCHEME_UPDATE'
echo 'PASS_ANDROID9_PRIVATE_DATA_RETAINED_AFTER_UPDATE'
if adb install -r "$STORE/wrong-v2.apk" >"$STORE/install-wrong.log" 2>&1; then
  echo 'FAIL_WRONG_SIGNER_APK_ACCEPTED'; exit 42
fi
if ! grep -Eq 'INSTALL_FAILED_UPDATE_INCOMPATIBLE|INSTALL_FAILED_SHARED_USER_INCOMPATIBLE' "$STORE/install-wrong.log"; then
  echo 'HOLD_WRONG_SIGNER_FAILED_FOR_UNEXPECTED_REASON'; cat "$STORE/install-wrong.log"; exit 42
fi
version_is 2 && canary_check "$EXPECTED_SHA" || { echo 'FAIL_WRONG_SIGNER_MODIFIED_APP_OR_DATA'; exit 42; }
echo 'PASS_ANDROID9_WRONG_SIGNER_UPDATE_REJECTED'
echo 'PASS_ANDROID9_WRONG_SIGNER_PRESERVED_APP_DATA'
# Optional established K08 downgrade check. May have different result on a test-only hasCode app.
if adb install -r "$STORE/v1.apk" >"$STORE/install-downgrade.log" 2>&1; then
  echo 'FAIL_DOWNGRADE_APK_ACCEPTED'; exit 42
fi
if ! grep -Fq 'INSTALL_FAILED_VERSION_DOWNGRADE' "$STORE/install-downgrade.log"; then
  echo 'HOLD_DOWNGRADE_FAILED_OTHER_REASON'; cat "$STORE/install-downgrade.log"; exit 42
fi
version_is 2 && canary_check "$EXPECTED_SHA" || { echo 'FAIL_DOWNGRADE_MODIFIED_APP_OR_DATA'; exit 42; }
echo 'PASS_ANDROID9_DOWNGRADE_REJECTED_DATA_RETAINED'
echo 'PASS_DISPOSABLE_TEEN_ANDROID9_EMULATOR_UPDATE_FULL_CYCLE'
echo 'HOLD_PHYSICAL_GRANDMA_AND_RELEASE_NOT_TESTED'
