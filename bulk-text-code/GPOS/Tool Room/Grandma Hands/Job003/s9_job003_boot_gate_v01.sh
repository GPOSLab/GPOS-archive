#!/data/data/com.termux/files/usr/bin/sh
# GPOS Grandma Hands / Job003: dormant S9 Termux:Boot entrypoint CANDIDATE ONLY.
# This file is NOT installed on S9. Owner approval + genuine phone acceptance are required.
set -eu
umask 077
PFX='/data/data/com.termux/files/usr/bin'
H="$HOME/GPOS/Hands"
A="$H/Auto"
WORKER="$A/s9_job003_ppf_auto_worker_v01.sh"
STOP="$A/STOP"
ENABLE="$A/OWNER_BOOT_ENABLE"
LOG="$A/boot-events.log"
PIN='c668659f09c358413233ddea6bbb32b8ae71df3016768e2f890ceab2100e4448'
fail() { printf 'S9_BOOT_HOLD=%s\n' "$1" >&2; exit 43; }
for d in "$HOME/GPOS" "$H" "$A"; do
  [ -d "$d" ] && [ ! -L "$d" ] || fail UNSAFE_PARENT
 done
# STOP always has priority, even if an enabled worker and boot hook exist.
[ ! -e "$STOP" ] && [ ! -L "$STOP" ] || { printf 'S9_BOOT_SKIP=OWNER_STOP\n'; exit 0; }
# Missing approval deliberately means NO background start.
[ -e "$ENABLE" ] || { printf 'S9_BOOT_SKIP=NOT_ENABLED\n'; exit 0; }
[ -f "$ENABLE" ] && [ ! -L "$ENABLE" ] || fail ENABLE_PATH
[ "$(cat "$ENABLE")" = 'OWNER_APPROVED_S9_STAGE11B_BOOT_V1' ] || fail ENABLE_CONTENT
[ "$(stat -c '%u:%a' "$ENABLE")" = "$(id -u):600" ] || fail ENABLE_PERMISSIONS
[ -f "$WORKER" ] && [ ! -L "$WORKER" ] || fail WORKER_PATH
[ "$(sha256sum "$WORKER" | cut -d ' ' -f1)" = "$PIN" ] || fail WORKER_PIN
# Log is observational; a startup request is NOT a verified running worker.
[ ! -L "$LOG" ] || fail LOG_PATH
if [ -e "$LOG" ]; then
  [ -f "$LOG" ] && [ "$(stat -c '%u:%a' "$LOG")" = "$(id -u):600" ] || fail LOG_PATH
  [ "$(wc -c < "$LOG")" -le 32768 ] || fail LOG_LIMIT
fi
printf '%s START_REQUESTED_NOT_RUNNING_PROOF\n' "$(date -u +'%Y-%m-%dT%H:%M:%SZ')" >> "$LOG"
# Original S9 worker owns the atomic PID lock, hash checks, STOP, sessions and receipts.
# No new remote actions, wake lock, installer, system permissions or general shell.
nohup "$PFX/bash" "$WORKER" </dev/null >/dev/null 2>&1 &
printf 'S9_BOOT_START_REQUESTED_NOT_RUNNING_PROOF\n'
