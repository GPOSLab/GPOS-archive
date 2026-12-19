#!/data/data/com.termux/files/usr/bin/bash
# Stage13D one-time native boot-invocation probe. NO receiver start or STOP removal.
set -euo pipefail
umask 077
export PATH="/data/data/com.termux/files/usr/bin:/system/bin:/system/xbin:$PATH"
A="$HOME/GPOS/Hands/Auto"
B="$HOME/.termux/boot"
ARM="$A/OWNER_STAGE13D_PROBE_ONCE"
STOP="$A/STOP"
RECEIPT="$A/stage13d-safe-boot-probe-v01.receipt"
OLD="$B/99-gpos-hands-job003"
DORMANT="$B/98-gpos-hands-job003-stage13d-v02"
hold(){ printf 'S9_STAGE13D_PROBE_HOLD=%s\n' "$1" >&2; exit 43; }
pinned(){
  [ -f "$1" ] && [ ! -L "$1" ] &&
  [ "$(stat -c '%u:%a' "$1")" = "$(id -u):$3" ] &&
  [ "$(sha256sum "$1" | cut -d ' ' -f1)" = "$2" ]
}
boot_stamp(){
  local v="" b=""
  if [ -r /proc/sys/kernel/random/boot_id ]; then
    v="$(cat /proc/sys/kernel/random/boot_id 2>/dev/null || true)"
    if [[ "$v" =~ ^[0-9a-fA-F-]{36}$ ]]; then printf 'uuid:%s' "$v"; return 0; fi
  fi
  b="$(awk '$1=="btime" {print $2;exit}' /proc/stat 2>/dev/null || true)"
  if [[ "$b" =~ ^[0-9]{9,}$ ]]; then printf 'btime:%s' "$b"; return 0; fi
  return 1
}
# Disarmed hooks are inert. This file cannot arm itself.
[ ! -L "$ARM" ] || hold ARM_LINK
[ -e "$ARM" ] || exit 0
for d in "$HOME/GPOS" "$HOME/GPOS/Hands" "$A" "$HOME/.termux" "$B"; do
  [ -d "$d" ] && [ ! -L "$d" ] || hold DIRECTORY
 done
[ "$(stat -c '%u:%a' "$A")" = "$(id -u):700" ] || hold AUTO_MODE
[ "$(stat -c '%u:%a' "$B")" = "$(id -u):700" ] || hold BOOT_MODE
pinned "$STOP" 'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855' 600 || hold STOP_NOT_SAFE
[ ! -e "$A/LOCK" ] && [ ! -L "$A/LOCK" ] || hold WORKER_LOCK
[ ! -e "$A/OWNER_BOOT_ENABLE" ] && [ ! -L "$A/OWNER_BOOT_ENABLE" ] || hold OLD_ENABLE
[ ! -e "$A/OWNER_BOOT_V02_ONE_SHOT" ] && [ ! -L "$A/OWNER_BOOT_V02_ONE_SHOT" ] || hold V02_ARM
pinned "$OLD" 'a3dc233387d2d77b0e00baf4097490c5a6152786c307d46b44bbb27630ec1375' 700 || hold OLD_HOOK_PIN
pinned "$DORMANT" '45bf85e06f9c8aa5433b141812562e3f2b8c91eceba2ea96a810064a0bbec369' 700 || hold DORMANT_PIN
[ ! -e "$RECEIPT" ] && [ ! -L "$RECEIPT" ] || hold RECEIPT_COLLISION
[ -f "$ARM" ] && [ ! -L "$ARM" ] && [ "$(stat -c '%u:%a' "$ARM")" = "$(id -u):600" ] || hold ARM_MODE
read -r label before nonce < "$ARM" || hold ARM_FORMAT
[ "$label" = 'OWNER_APPROVED_S9_SAFE_BOOT_PROBE_V01' ] || hold ARM_CONTENT
[[ "$before" =~ ^(uuid:[0-9a-fA-F-]{36}|btime:[0-9]{9,})$ ]] || hold ARM_STAMP
[[ "$nonce" =~ ^[0-9a-f]{32}$ ]] || hold ARM_NONCE
now="$(boot_stamp)" || hold BOOT_STAMP_UNAVAILABLE
[ "$now" != "$before" ] || hold NO_REBOOT_DETECTED
# One shot: consume before writing proof; never remove STOP or start a worker.
rm -- "$ARM" || hold ARM_CONSUME
( set -C; printf 'S9_STAGE13D_SAFE_BOOT_PROBE=EXECUTED_STOP_PRESERVED\nPREBOOT=%s\nPOSTBOOT=%s\nNONCE=%s\nUTC=%s\n' "$before" "$now" "$nonce" "$(date -u '+%Y-%m-%dT%H:%M:%SZ')" > "$RECEIPT" ) || hold RECEIPT_CREATE
pinned "$STOP" 'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855' 600 || hold STOP_CHANGED
[ "$(stat -c '%u:%a' "$RECEIPT")" = "$(id -u):600" ] || hold RECEIPT_MODE
printf 'S9_STAGE13D_SAFE_BOOT_PROBE=EXECUTED_STOP_PRESERVED\n'
