#!/data/data/com.termux/files/usr/bin/bash
# GPOS / Job003: S9 bounded PPF shift supervisor, adapted from the existing S8 worker.
# SOURCE CANDIDATE ONLY — not installed, enabled or launched by GPOS.
# Existing pinned S9 handler handles Core-signed polling/receipts and fixed PPF inspect.
set -euo pipefail
umask 077
G="$HOME/GPOS"; H="$G/Hands"; P="$H/PPF_v0_1"; A="$H/Auto"
HANDLER="$P/gpos_s9_ppf_selfinspect_v02.py"
ORIGINAL="$H/s9_job003_core_client_v01.py"
PPF="$P/ppf.py"
KEY="$H/s9-core.key"
STOP="$A/STOP"; LOCK="$A/LOCK"; LOG="$A/worker.log"
HANDLER_SHA='200cd3515576380bc65dc0ffa88e61302e5acf95b275d2ebe3a3b926ea3bd10d'
ORIGINAL_SHA='003195755ab7d08296d54364d52a9dc5649c4f99fcc922377b740f3901034799'
PPF_SHA='e9a97912598cd8727cc0f9e6153856f4c564502aebdef04d0b5fb0dff333791b'
hold() { printf 'S9_AUTO_HOLD=%s\n' "$1" >&2; exit 43; }
for dir in "$G" "$H" "$P"; do [ -d "$dir" ] && [ ! -L "$dir" ] || hold UNSAFE_PARENT; done
for spec in "$HANDLER|$HANDLER_SHA" "$ORIGINAL|$ORIGINAL_SHA" "$PPF|$PPF_SHA"; do
  f="${spec%%|*}"; pin="${spec##*|}"
  [ -f "$f" ] && [ ! -L "$f" ] && [ "$(sha256sum "$f" | cut -d' ' -f1)" = "$pin" ] || hold SOURCE_PIN
 done
[ -f "$KEY" ] && [ ! -L "$KEY" ] && [ -r "$KEY" ] || hold KEY_NOT_LOCAL
if [ -e "$A" ] || [ -L "$A" ]; then
  [ -d "$A" ] && [ ! -L "$A" ] || hold UNSAFE_AUTO_DIR
else
  mkdir -m 700 "$A" || hold AUTO_DIR_CREATE
fi
[ ! -L "$STOP" ] && [ ! -L "$LOCK" ] && [ ! -L "$LOG" ] || hold UNSAFE_CONTROL_PATH
[ ! -e "$STOP" ] || { printf 'S9_AUTO_STOPPED\n'; exit 0; }
[ ! -e "$LOG" ] || [ -f "$LOG" ] || hold LOG_NOT_FILE
if ! mkdir "$LOCK" 2>/dev/null; then
  # Recover ONLY the S8-style exact one-PID stale lock. Never kill a live process.
  [ -d "$LOCK" ] && [ ! -L "$LOCK" ] && [ -f "$LOCK/pid" ] && [ ! -L "$LOCK/pid" ] || hold LOCK_UNKNOWN
  pid="$(cat "$LOCK/pid")"
  case "$pid" in ''|*[!0-9]*) hold LOCK_BAD_PID ;; esac
  if kill -0 "$pid" 2>/dev/null; then printf 'S9_AUTO_ALREADY_RUNNING\n'; exit 0; fi
  rm -f "$LOCK/pid" || hold LOCK_STALE_REMOVE
  rmdir "$LOCK" || hold LOCK_EXTRA_FILES
  mkdir "$LOCK" || hold LOCK_RACE
fi
printf '%s\n' "$$" > "$LOCK/pid"
cleanup() { rm -f -- "$LOCK/pid"; rmdir "$LOCK" 2>/dev/null || true; }
trap cleanup EXIT
trap 'exit 0' INT TERM
report() {
  printf '%s %s\n' "$(date -u +'%Y-%m-%dT%H:%M:%SZ')" "$1" >> "$LOG"
  if [ "$(wc -c < "$LOG")" -gt 65536 ]; then
    tail -c 32768 "$LOG" > "$A/.worker-log.tmp" && mv -f "$A/.worker-log.tmp" "$LOG"
  fi
}
report 'SHIFT_STARTED'
printf 'S9_AUTO_SHIFT_STARTED\n'
while [ ! -e "$STOP" ]; do
  for spec in "$HANDLER|$HANDLER_SHA" "$ORIGINAL|$ORIGINAL_SHA" "$PPF|$PPF_SHA"; do
    f="${spec%%|*}"; pin="${spec##*|}"
    [ -f "$f" ] && [ ! -L "$f" ] && [ "$(sha256sum "$f" | cut -d' ' -f1)" = "$pin" ] || { report 'HOLD_SOURCE_DRIFT'; hold SOURCE_DRIFT; }
  done
  if [ -e "$P/receipts" ]; then
    [ -d "$P/receipts" ] && [ ! -L "$P/receipts" ] || { report 'HOLD_RECEIPTS_PATH'; hold RECEIPTS_PATH; }
    n="$(find "$P/receipts" -mindepth 1 -maxdepth 1 -type f | wc -l | tr -d ' ')"
    [ "$n" -le 500 ] || { report 'HOLD_RECEIPT_LIMIT'; hold RECEIPT_LIMIT; }
  fi
  if output="$(python "$HANDLER" --session 2>&1)"; then
    printf '%s\n' "$output" | grep -Fqx 'S9_PPF_LOCAL_INSPECT_OK' || { report 'HOLD_MISSING_PREFLIGHT'; hold MISSING_PREFLIGHT; }
    printf '%s\n' "$output" | grep -Fqx 'S9_PPF_SESSION_STARTED' || { report 'HOLD_MISSING_SESSION'; hold MISSING_SESSION; }
    if printf '%s\n' "$output" | grep -Fqx 'S9_PPF_SESSION_FINISHED_NO_JOB'; then report 'SESSION_IDLE_COMPLETE'
    elif printf '%s\n' "$output" | grep -Fqx 'S9_PPF_SESSION_SUCCESS'; then report 'SESSION_JOB_RECEIPTED'
    else report 'HOLD_UNKNOWN_SUCCESS'; hold UNKNOWN_SUCCESS; fi
  else
    report 'HOLD_SESSION_FAILURE'; hold SESSION_FAILURE
  fi
  [ ! -e "$STOP" ] || break
  sleep 5
 done
report 'SHIFT_STOPPED'
printf 'S9_AUTO_SHIFT_STOPPED\n'
