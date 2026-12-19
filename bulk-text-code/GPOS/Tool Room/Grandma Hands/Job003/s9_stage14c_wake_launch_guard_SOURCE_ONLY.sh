#!/data/data/com.termux/files/usr/bin/bash
# GPOS Job003 Stage14C: fixed external-app launch gate, SOURCE ONLY / NOT INSTALLED.
# Does not accept command strings, ticket content, paths or args from a push.
set -euo pipefail
umask 077
PFX='/data/data/com.termux/files/usr/bin'
A="$HOME/GPOS/Hands/Auto"
STOP="$A/STOP"; LOCK="$A/LOCK"
STARTER="$A/s9_stage13c_supervised_start_v01.sh"
PIN='9921d659e87d4b869e87e3a04560c0e0cd940a2f72880cf4789c28e3a1a91d51'
fail(){ printf 'S9_STAGE14C_LAUNCH_HOLD=%s\n' "$1" >&2; exit 45; }
[ "$#" = 0 ] || fail NO_ARGUMENTS_ALLOWED
for dir in "$HOME/GPOS" "$HOME/GPOS/Hands" "$A"; do
  [ -d "$dir" ] && [ ! -L "$dir" ] || fail UNSAFE_DIRECTORY
 done
[ "$(stat -c '%u:%a' "$A")" = "$(id -u):700" ] || fail AUTO_MODE
[ -f "$STOP" ] && [ ! -L "$STOP" ] && [ ! -s "$STOP" ] &&
[ "$(stat -c '%u:%a' "$STOP")" = "$(id -u):600" ] || fail STOP_REQUIRED
for name in LOCK OWNER_BOOT_ENABLE OWNER_BOOT_V02_ONE_SHOT OWNER_STAGE13E_ONE_BOOT; do
  [ ! -e "$A/$name" ] && [ ! -L "$A/$name" ] || fail ACTIVE_OR_ARMED
 done
[ -f "$STARTER" ] && [ ! -L "$STARTER" ] &&
[ "$(stat -c '%u:%a' "$STARTER")" = "$(id -u):600" ] &&
[ "$(wc -c < "$STARTER")" = 4942 ] &&
[ "$(sha256sum "$STARTER" | cut -d' ' -f1)" = "$PIN" ] || fail STARTER_PIN
# The existing Stage13C supervisor exclusively manages temporary STOP release,
# watchdog and signed READY/STOP cloud receipts. No persistent wake enable.
exec "$PFX/bash" "$STARTER"
