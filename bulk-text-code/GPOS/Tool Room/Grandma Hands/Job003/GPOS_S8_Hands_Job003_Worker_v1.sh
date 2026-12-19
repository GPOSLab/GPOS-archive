#!/data/data/com.termux/files/usr/bin/bash
# GPOS S8 Hands Job003: existing authenticated PING/TOOLS client only.
# Best-effort polling; no arbitrary commands, no wake-lock, no app install.
set -u
umask 077
base="$HOME/GPOS/Hands/Auto"
client="$base/client_v1.sh"
pin='30193d979fb5de5ca3e337bbb1f2fc0f5a61a16a55a56979c6d4566143d26bc7'
stop="$base/STOP"
lock="$base/LOCK"
log="$base/worker.log"
if [ ! -d "$base" ] || [ -L "$base" ] || [ ! -f "$client" ] || [ -L "$client" ]; then
  printf 'AUTO_HOLD=BAD_HOME_OR_CLIENT\n' >&2; exit 30
fi
if [ -e "$stop" ]; then printf 'AUTO_STOPPED\n'; exit 0; fi
if [ -L "$lock" ]; then printf 'AUTO_HOLD=LOCK_SYMLINK\n' >&2; exit 31; fi
if ! mkdir "$lock" 2>/dev/null; then
  # A killed Termux session can leave this private lock behind. Recover only
  # the exact one-file stale lock; never touch an unrelated directory.
  [ -d "$lock" ] && [ ! -L "$lock" ] && [ -f "$lock/pid" ] && [ ! -L "$lock/pid" ] || { echo 'AUTO_HOLD=LOCKED_OR_UNKNOWN'; exit 31; }
  oldpid="$(cat "$lock/pid")"
  case "$oldpid" in ''|*[!0-9]*) echo 'AUTO_HOLD=LOCK_PID_INVALID'; exit 31 ;; esac
  if kill -0 "$oldpid" 2>/dev/null; then echo 'AUTO_ALREADY_RUNNING'; exit 0; fi
  rm -f "$lock/pid" || { echo 'AUTO_HOLD=STALE_LOCK_PID'; exit 31; }
  rmdir "$lock" || { echo 'AUTO_HOLD=STALE_LOCK_EXTRA_CONTENT'; exit 31; }
  mkdir "$lock" || { echo 'AUTO_HOLD=LOCK_RACE'; exit 31; }
fi
printf '%s\n' "$$" > "$lock/pid"
cleanup() { rm -f "$lock/pid"; rmdir "$lock" 2>/dev/null || true; }
trap cleanup EXIT
trap 'exit 0' INT TERM
report() {
  printf '%s %s\n' "$(date -u +'%Y-%m-%dT%H:%M:%SZ')" "$1" >> "$log"
  # Bound disk use. No credentials or full server payloads are logged.
  if [ "$(wc -c < "$log")" -gt 65536 ]; then
    tail -c 32768 "$log" > "$base/worker.log.tmp" && mv -f "$base/worker.log.tmp" "$log"
  fi
}
report 'STARTED'
failures=0
while [ ! -e "$stop" ]; do
  got="$(sha256sum "$client" 2>/dev/null)" || { report 'HOLD_CANNOT_HASH'; exit 32; }
  got="${got%% *}"
  if [ "$got" != "$pin" ]; then report 'HOLD_CLIENT_PIN'; exit 33; fi
  output="$(bash "$client" 2>&1)"; status=$?
  if [ "$status" -eq 0 ]; then
    failures=0
    case "$output" in
      *S8_HANDS_RECEIPT_SENT*) report 'JOB_RECEIPT_SENT' ;;
      *S8_HANDS_CONNECTED:\ NO_JOB*) : ;;
      *) report 'HOLD_UNRECOGNIZED_SUCCESS'; exit 34 ;;
    esac
  else
    failures=$((failures+1))
    report "CLIENT_FAILURE_$failures"
    if [ "$failures" -ge 3 ]; then report 'HOLD_THREE_FAILURES'; exit 35; fi
  fi
  [ -e "$stop" ] && break
  sleep 300
 done
report 'STOPPED'
