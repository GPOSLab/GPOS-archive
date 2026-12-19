#!/data/data/com.termux/files/usr/bin/bash
# GPOS Job003 Stage13E candidate: one reboot, one guarded v02 receiver shift.
# This boot hook is INERT without a separate owner-approved, exact one-shot ARM.
# IMPORTANT: STOP remains in place before/during reboot. Only the existing
# Stage13C supervised starter may temporarily remove and restore STOP.
# Source candidate: NOT installed, not armed, not run on Samsung S9.
set -euo pipefail
umask 077
PFX='/data/data/com.termux/files/usr/bin'
export PATH="$PFX:/system/bin:/system/xbin"
G="$HOME/GPOS"; H="$G/Hands"; A="$H/Auto"; B="$HOME/.termux/boot"
ARM="$A/OWNER_STAGE13E_ONE_BOOT"; STOP="$A/STOP"; LOCK="$A/LOCK"
STARTER="$A/s9_stage13c_supervised_start_v01.sh"
REPORTER="$A/gpos_s9_stage13_lifecycle_reporter_v01.py"
LAST_SAFE="$A/stage13d-safe-boot-probe-v01.receipt"
LOG="$A/stage13e-one-boot-events.log"
fail(){ printf 'S9_STAGE13E_BOOT_HOLD=%s\n' "$1" >&2; exit 43; }
pinned(){
  [ -f "$1" ] && [ ! -L "$1" ] &&
  [ "$(stat -c '%u:%a' "$1")" = "$(id -u):$3" ] &&
  [ "$(sha256sum "$1" | cut -d' ' -f1)" = "$2" ]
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
# No ARM = no side effects, no worker, no boot enable, no STOP manipulation.
[ ! -L "$ARM" ] || fail ARM_SYMLINK
[ -e "$ARM" ] || exit 0
for d in "$G" "$H" "$A" "$HOME/.termux" "$B"; do
  [ -d "$d" ] && [ ! -L "$d" ] || fail UNSAFE_DIRECTORY
  [ "$(stat -c '%u' "$d")" = "$(id -u)" ] || fail DIRECTORY_OWNER
 done
[ "$(stat -c '%a' "$A")" = 700 ] || fail AUTO_DIRECTORY_MODE
[ "$(stat -c '%a' "$B")" = 700 ] || fail BOOT_DIRECTORY_MODE
pinned "$STOP" 'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855' 600 || fail STOP_NOT_SAFE
[ ! -e "$LOCK" ] && [ ! -L "$LOCK" ] || fail WORKER_ALREADY_ACTIVE
for name in OWNER_BOOT_ENABLE OWNER_BOOT_V02_ONE_SHOT OWNER_STAGE13D_PROBE_ONCE; do
  [ ! -e "$A/$name" ] && [ ! -L "$A/$name" ] || fail OTHER_ACTIVATION
 done
pinned "$B/97-gpos-stage13d-safe-probe-v01" '1baffd15e251b6768ae930daf93f176fdfc361d8019179c1f1dcf53181a9fd03' 700 || fail PROBE_PIN
pinned "$B/98-gpos-hands-job003-stage13d-v02" '45bf85e06f9c8aa5433b141812562e3f2b8c91eceba2ea96a810064a0bbec369' 700 || fail V02_HOOK_PIN
pinned "$B/99-gpos-hands-job003" 'a3dc233387d2d77b0e00baf4097490c5a6152786c307d46b44bbb27630ec1375' 700 || fail ORIGINAL_HOOK_PIN
pinned "$STARTER" '9921d659e87d4b869e87e3a04560c0e0cd940a2f72880cf4789c28e3a1a91d51' 600 || fail STARTER_PIN
pinned "$REPORTER" '9f2c610871f79935c9988bb34af148d5c883a679795371b3ec1dff5cb09c3a17' 600 || fail REPORTER_PIN
[ -f "$LAST_SAFE" ] && [ ! -L "$LAST_SAFE" ] && [ "$(stat -c '%u:%a' "$LAST_SAFE")" = "$(id -u):600" ] || fail SAFE_BOOT_RECEIPT
[ "$(head -n 1 "$LAST_SAFE")" = 'S9_STAGE13D_SAFE_BOOT_PROBE=EXECUTED_STOP_PRESERVED' ] || fail SAFE_BOOT_STATUS
[ -f "$ARM" ] && [ ! -L "$ARM" ] && [ "$(stat -c '%u:%a' "$ARM")" = "$(id -u):600" ] || fail ARM_PATH
read -r label before nonce expires extra < "$ARM" || fail ARM_FORMAT
[ "$label" = OWNER_APPROVED_S9_STAGE13E_ONE_BOOT_V01 ] || fail ARM_CONTENT
[ -z "${extra:-}" ] || fail ARM_EXTRA
[[ "$before" =~ ^(uuid:[0-9a-fA-F-]{36}|btime:[0-9]{9,})$ ]] || fail ARM_BOOT_ID
[[ "$nonce" =~ ^[0-9a-f]{32}$ ]] || fail ARM_NONCE
[[ "$expires" =~ ^[0-9]{10}$ ]] || fail ARM_DEADLINE
now_s="$(date -u '+%s')" || fail CLOCK_UNAVAILABLE
# The one-shot approval expires. Never wake the device days later by accident.
[ "$now_s" -le "$expires" ] && [ "$((expires-now_s))" -le 1800 ] || fail ARM_EXPIRED_OR_FUTURE
# The starting identity is the one proven by the prior STOP-only field receipt.
last_post="$(sed -n 's/^POSTBOOT=//p' "$LAST_SAFE")"
[ "$before" = "$last_post" ] || fail PRIOR_BOOT_MISMATCH
now="$(boot_stamp)" || fail NEW_BOOT_ID_UNAVAILABLE
[ "$now" != "$before" ] || fail REBOOT_NOT_OBSERVED
if [ -e "$LOG" ] || [ -L "$LOG" ]; then
  [ -f "$LOG" ] && [ ! -L "$LOG" ] &&
  [ "$(stat -c '%u:%a' "$LOG")" = "$(id -u):600" ] &&
  [ "$(wc -c < "$LOG")" -le 16384 ] || fail LOG_UNSAFE
else
  (set -C; : > "$LOG") || fail LOG_CREATE
  [ "$(stat -c '%u:%a' "$LOG")" = "$(id -u):600" ] || fail LOG_MODE
fi
# Consumption first: if launch fails, no automatic retry, STOP stays in place.
rm -- "$ARM" || fail ARM_CONSUME
pinned "$STOP" 'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855' 600 || fail STOP_CHANGED
printf '%s ONE_BOOT_START_REQUESTED_NOT_RUNNING_PROOF %s\n' "$(date -u '+%Y-%m-%dT%H:%M:%SZ')" "$nonce" >> "$LOG"
# The tested Stage13C supervisor owns bounded STOP release, watchdog and
# authenticated READY/STOP receipts; a requested process is NOT a FIELD PASS.
nohup "$PFX/bash" "$STARTER" </dev/null >> "$LOG" 2>&1 &
printf 'S9_STAGE13E_ONE_BOOT_START_REQUESTED_NOT_RUNNING_PROOF\n'
