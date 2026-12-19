#!/data/data/com.termux/files/usr/bin/bash
# GPOS / Grandma Hands / Job003 Stage13D: dormant one-boot gate for the pinned
# Stage13C supervised signed lifecycle launcher. Not an on-demand wake channel.
# Never creates an ARM marker or removes STOP without a separate one-shot token.
set -euo pipefail
umask 077
PFX='/data/data/com.termux/files/usr/bin'
export PATH="$PFX:/system/bin:/system/xbin"
G="$HOME/GPOS"; H="$G/Hands"; A="$H/Auto"; B="$HOME/.termux/boot"
STOP="$A/STOP"; ARM="$A/OWNER_BOOT_V02_ONE_SHOT"
OLDENABLE="$A/OWNER_BOOT_ENABLE"; OLDHOOK="$B/99-gpos-hands-job003"
STARTER="$A/s9_stage13c_supervised_start_v01.sh"
REPORTER="$A/gpos_s9_stage13_lifecycle_reporter_v01.py"
LOG="$A/stage13d-boot-events.log"
OLDHOOK_PIN='a3dc233387d2d77b0e00baf4097490c5a6152786c307d46b44bbb27630ec1375'
STARTER_PIN='9921d659e87d4b869e87e3a04560c0e0cd940a2f72880cf4789c28e3a1a91d51'
REPORTER_PIN='9f2c610871f79935c9988bb34af148d5c883a679795371b3ec1dff5cb09c3a17'
fail(){ printf 'S9_STAGE13D_BOOT_HOLD=%s\n' "$1" >&2; exit 43; }
pinned(){
  [ -f "$1" ] && [ ! -L "$1" ] &&
  [ "$(stat -c '%u:%a' "$1")" = "$(id -u):$3" ] &&
  [ "$(sha256sum "$1" | cut -d ' ' -f1)" = "$2" ]
}
for d in "$G" "$H" "$A" "$HOME/.termux" "$B"; do
  [ -d "$d" ] && [ ! -L "$d" ] || fail UNSAFE_DIRECTORY
 done
[ "$(stat -c '%u:%a' "$A")" = "$(id -u):700" ] || fail AUTO_MODE
[ "$(stat -c '%u:%a' "$B")" = "$(id -u):700" ] || fail BOOT_MODE
# STOP is an unconditional veto, including when a one-shot marker exists.
[ ! -L "$STOP" ] || fail STOP_SYMLINK
if [ -e "$STOP" ]; then
  pinned "$STOP" 'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855' 600 || fail STOP_UNSAFE
  printf 'S9_STAGE13D_BOOT_SKIP=OWNER_STOP\n'; exit 0
fi
# No one-shot arm means absolutely no boot-time attempt.
[ ! -L "$ARM" ] || fail ARM_SYMLINK
[ -e "$ARM" ] || { printf 'S9_STAGE13D_BOOT_SKIP=NOT_ARMED\n'; exit 0; }
[ ! -e "$OLDENABLE" ] && [ ! -L "$OLDENABLE" ] || fail ORIGINAL_ENABLE_PRESENT
[ ! -e "$A/LOCK" ] && [ ! -L "$A/LOCK" ] || fail WORKER_ALREADY_ACTIVE
pinned "$OLDHOOK" "$OLDHOOK_PIN" 700 || fail OLD_BOOT_HOOK_PIN
pinned "$STARTER" "$STARTER_PIN" 600 || fail STARTER_PIN
pinned "$REPORTER" "$REPORTER_PIN" 600 || fail REPORTER_PIN
[ -f "$ARM" ] && [ ! -L "$ARM" ] &&
[ "$(stat -c '%u:%a' "$ARM")" = "$(id -u):600" ] || fail ARM_MODE
[ "$(cat "$ARM")" = 'OWNER_AUTHORIZED_S9_STAGE13D_ONE_BOOT_V02' ] || fail ARM_CONTENT
if [ -e "$LOG" ] || [ -L "$LOG" ]; then
  [ -f "$LOG" ] && [ ! -L "$LOG" ] &&
  [ "$(stat -c '%u:%a' "$LOG")" = "$(id -u):600" ] &&
  [ "$(wc -c < "$LOG")" -le 16384 ] || fail LOG_UNSAFE
else
  (set -C; : > "$LOG") || fail LOG_CREATE
  [ "$(stat -c '%u:%a' "$LOG")" = "$(id -u):600" ] || fail LOG_MODE
fi
# Consume one-shot authorization BEFORE attempting anything. No persistence.
rm -- "$ARM" || fail ARM_CONSUME
# Reinstall STOP exclusively before passing control to the proven supervisor.
# It alone temporarily removes/restores STOP and emits signed READY/STOP receipts.
( set -C; : > "$STOP" ) || fail STOP_RESTORE
pinned "$STOP" 'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855' 600 || fail STOP_POST
printf '%s ONE_SHOT_REQUESTED_NOT_RUNNING_PROOF\n' "$(date -u '+%Y-%m-%dT%H:%M:%SZ')" >> "$LOG"
nohup "$PFX/bash" "$STARTER" </dev/null >> "$LOG" 2>&1 &
printf 'S9_STAGE13D_BOOT_START_REQUESTED_NOT_RUNNING_PROOF\n'
