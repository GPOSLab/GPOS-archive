#!/usr/bin/env bash
# GPOS Android Build Station — read-only tool inventory.
# No installs, downloads, network requests, keys, deletions, or workspace modifications.
set -u
printf '\n=== GPOS ANDROID BUILD STATION / READ-ONLY PREFLIGHT ===\n'
printf 'Date (device): '; date '+%Y-%m-%d %H:%M %Z' 2>/dev/null || echo unavailable
if command -v getprop >/dev/null 2>&1; then
  model=$(getprop ro.product.model 2>/dev/null)
  ver=$(getprop ro.build.version.release 2>/dev/null)
  api=$(getprop ro.build.version.sdk 2>/dev/null)
  printf 'Device: %s | Android: %s | API: %s\n' "${model:-unknown}" "${ver:-unknown}" "${api:-unknown}"
else
  printf 'Device: NOT DETECTED AS ANDROID — run inside Termux on the target phone\n'
fi
printf 'CPU architecture: '; uname -m 2>/dev/null || true
printf 'Termux prefix: %s\n' "${PREFIX:-not set}"
printf 'ANDROID_HOME: %s\n' "${ANDROID_HOME:-not set}"
printf 'ANDROID_JAR: %s\n' "${ANDROID_JAR:-not set}"
printf '\n--- Local tools (path means FOUND, not proven usable) ---\n'
missing=0
for tool in sh bash java javac aapt aapt2 d8 zip zipalign apksigner keytool gradle; do
  if command -v "$tool" >/dev/null 2>&1; then
    printf 'FOUND   %-12s %s\n' "$tool" "$(command -v "$tool")"
  else
    printf 'MISSING %-12s\n' "$tool"
    case "$tool" in javac|aapt2|d8|zip|zipalign|apksigner) missing=$((missing+1));; esac
  fi
done
printf '\n--- Android SDK platform jars (direct known locations only) ---\n'
foundjar=0
for base in "${ANDROID_HOME:-/nonexistent}" "${ANDROID_SDK_ROOT:-/nonexistent}" "$HOME/android-sdk" "$HOME/Android/Sdk" "${PREFIX:-/nonexistent}/opt/android-sdk"; do
  [ -d "$base/platforms" ] || continue
  for jar in "$base"/platforms/android-*/android.jar; do
    if [ -f "$jar" ]; then
      printf 'FOUND   %s\n' "$jar"
      foundjar=1
    fi
  done
done
if [ -n "${ANDROID_JAR:-}" ] && [ -f "$ANDROID_JAR" ]; then
  printf 'FOUND   ANDROID_JAR=%s\n' "$ANDROID_JAR"
  foundjar=1
fi
if [ "$foundjar" -eq 0 ]; then
  printf 'NOT VERIFIED: android.jar (needed for Android API compilation)\n'
fi
printf '\n--- Space (current home filesystem) ---\n'
df -h "$HOME" 2>/dev/null | tail -n 1 || echo 'Space reading unavailable'
printf '\n--- Summary ---\n'
if [ "$missing" -gt 0 ] || [ "$foundjar" -eq 0 ]; then
  echo 'ORANGE / BUILD TOOLS INCOMPLETE OR NOT LOCATED.'
else
  echo 'YELLOW / TOOLS LOCATED. Still NOT proven until a real APK compiles, is inspected, debug-signed, installed, and launched.'
fi
printf 'No APK was built; no signing keys were created; no changes were made.\n'
printf '=== END READ-ONLY PREFLIGHT ===\n'
