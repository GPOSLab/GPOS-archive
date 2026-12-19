(
set -euo pipefail
umask 077
A="$HOME/GPOS/Hands/Auto"
B="$HOME/.termux/boot"
HOOK="$B/99-gpos-hands-job003"
WORKER="$A/s9_job003_ppf_auto_worker_v01.sh"
ENABLE="$A/OWNER_BOOT_ENABLE"
STOP="$A/STOP"
LOCK="$A/LOCK"
LOG="$A/worker.log"
GATE_PIN='a3dc233387d2d77b0e00baf4097490c5a6152786c307d46b44bbb27630ec1375'
WORKER_PIN='c668659f09c358413233ddea6bbb32b8ae71df3016768e2f890ceab2100e4448'
fail(){ printf 'S9_TRIAL_HOLD=%s\n' "$1" >&2; exit 45; }
for dir in "$HOME/GPOS" "$HOME/GPOS/Hands" "$A" "$HOME/.termux" "$B"; do
  [ -d "$dir" ] && [ ! -L "$dir" ] || fail UNSAFE_DIRECTORY
done
[ "$(stat -c '%u:%a' "$A")" = "$(id -u):700" ] || fail AUTO_DIR_MODE
[ "$(stat -c '%u:%a' "$B")" = "$(id -u):700" ] || fail BOOT_DIR_MODE
for spec in "$HOOK|$GATE_PIN|700" "$WORKER|$WORKER_PIN|600"; do
  IFS='|' read -r f pin mode <<< "$spec"
  [ -f "$f" ] && [ ! -L "$f" ] && [ "$(stat -c '%u:%a' "$f")" = "$(id -u):$mode" ] || fail SOURCE_PATH_OR_MODE
  [ "$(sha256sum "$f" | cut -d' ' -f1)" = "$pin" ] || fail SOURCE_PIN
done
sh -n "$HOOK" || fail GATE_SYNTAX
for path in "$ENABLE" "$STOP" "$LOCK" "$LOG"; do
  [ ! -e "$path" ] && [ ! -L "$path" ] || fail PREEXISTING_CONTROL_OR_LOG
done
[ ! -e "$A/boot-events.log" ] && [ ! -L "$A/boot-events.log" ] || fail PREEXISTING_BOOT_LOG
ARMED=0
stop_safely(){
  if [ "$ARMED" = 1 ]; then
    if [ -f "$ENABLE" ] && [ ! -L "$ENABLE" ] && [ "$(cat "$ENABLE")" = 'OWNER_APPROVED_S9_STAGE11B_BOOT_V1' ]; then
      rm -f -- "$ENABLE"
    elif [ -e "$ENABLE" ] || [ -L "$ENABLE" ]; then
      printf 'S9_TRIAL_HOLD=ENABLE_UNSAFE_REMOVE_MANUALLY\n' >&2
    fi
    if [ ! -e "$STOP" ] && [ ! -L "$STOP" ]; then
      (set -C; : > "$STOP") || printf 'S9_TRIAL_HOLD=STOP_CREATE\n' >&2
    fi
  fi
}
trap stop_safely EXIT
trap 'exit 130' INT
trap 'exit 143' TERM
# Independent bounded STOP watchdog is armed before activation, so an interrupted
# foreground controller does not solely determine whether STOP is requested.
# Android may still kill all Termux processes; this is best-effort, not hard real-time.
nohup sh -c '
  sleep 120
  en="$1/OWNER_BOOT_ENABLE"; stop="$1/STOP"
  if [ -f "$en" ] && [ ! -L "$en" ] && [ "$(cat "$en")" = "OWNER_APPROVED_S9_STAGE11B_BOOT_V1" ]; then
    rm -f -- "$en"
  fi
  if [ ! -e "$stop" ] && [ ! -L "$stop" ]; then
    (umask 077; set -C; : > "$stop")
  fi
' _ "$A" </dev/null >/dev/null 2>&1 &
WATCHDOG_PID=$!
[ "$WATCHDOG_PID" -gt 0 ] && kill -0 "$WATCHDOG_PID" 2>/dev/null || fail WATCHDOG_NOT_ARMED
ARMED=1
(set -C; printf 'OWNER_APPROVED_S9_STAGE11B_BOOT_V1\n' > "$ENABLE") || fail ENABLE_CREATE
[ "$(stat -c '%u:%a' "$ENABLE")" = "$(id -u):600" ] || fail ENABLE_MODE
result="$(sh "$HOOK")" || fail BOOT_GATE_FAILED
[ "$result" = 'S9_BOOT_START_REQUESTED_NOT_RUNNING_PROOF' ] || fail BOOT_GATE_RESPONSE
rm -f -- "$ENABLE" || fail ENABLE_REMOVE
[ ! -e "$ENABLE" ] && [ ! -L "$ENABLE" ] || fail ENABLE_REMAINS
printf 'S9_TRIAL_ENABLE_REMOVED_START_REQUESTED\n'
# First establish actual worker startup locally; not merely boot-gate output.
ready=0
for ((n=0;n<20;n++)); do
  if [ -f "$LOG" ] && [ ! -L "$LOG" ] && grep -Fq ' SHIFT_STARTED' "$LOG" && [ -f "$LOCK/pid" ] && [ ! -L "$LOCK/pid" ]; then
    pid="$(cat "$LOCK/pid")"
    case "$pid" in ''|*[!0-9]*) fail BAD_WORKER_PID ;; esac
    if kill -0 "$pid" 2>/dev/null; then ready=1; break; fi
  fi
  sleep 2
done
[ "$ready" = 1 ] || fail NO_WORKER_START_PROOF
printf 'S9_TRIAL_WORKER_START_OBSERVED\n'
# Let the existing signed /poll receiver run briefly; do NOT enqueue a job.
sleep 75
[ ! -e "$STOP" ] && [ ! -L "$STOP" ] || fail UNEXPECTED_STOP
(set -C; : > "$STOP") || fail STOP_CREATE
[ "$(stat -c '%u:%a' "$STOP")" = "$(id -u):600" ] || fail STOP_MODE
printf 'S9_TRIAL_STOP_REQUESTED\n'
# STOP is cooperative: existing 600-second session must return first.
closed=0
for ((n=0;n<340;n++)); do
  if [ ! -e "$LOCK" ] && [ -f "$LOG" ] && [ ! -L "$LOG" ] && grep -Fq ' SHIFT_STOPPED' "$LOG"; then
    closed=1; break
  fi
  sleep 2
done
[ "$closed" = 1 ] || fail SHUTDOWN_UNVERIFIED
[ ! -e "$ENABLE" ] && [ ! -L "$ENABLE" ] || fail ENABLE_REAPPEARED
printf 'S9_TRIAL_STOP_VERIFIED_ENABLE_ABSENT\n'
)
