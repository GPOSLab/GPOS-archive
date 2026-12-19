(
set -euo pipefail
umask 077
A="$HOME/GPOS/Hands/Auto"; B="$HOME/.termux/boot"
HOOK="$B/99-gpos-hands-job003"; WORKER="$A/s9_job003_ppf_auto_worker_v01.sh"
STOP="$A/STOP"; ENABLE="$A/OWNER_BOOT_ENABLE"; LOCK="$A/LOCK"
LOG="$A/worker.log"; BOOTLOG="$A/boot-events.log"
GATE_PIN='a3dc233387d2d77b0e00baf4097490c5a6152786c307d46b44bbb27630ec1375'
WORKER_PIN='c668659f09c358413233ddea6bbb32b8ae71df3016768e2f890ceab2100e4448'
hold(){ printf 'S9_SCREENOFF_HOLD=%s\n' "$1" >&2; exit 45; }
for d in "$HOME/GPOS" "$HOME/GPOS/Hands" "$A" "$HOME/.termux" "$B"; do
  [ -d "$d" ] && [ ! -L "$d" ] || hold UNSAFE_DIR
done
[ "$(stat -c '%u:%a' "$A")" = "$(id -u):700" ] || hold AUTO_MODE
[ "$(stat -c '%u:%a' "$B")" = "$(id -u):700" ] || hold BOOT_MODE
[ "$(find "$B" -mindepth 1 -maxdepth 1 -print | wc -l | tr -d ' ')" = 1 ] || hold OTHER_BOOT_HOOKS
for spec in "$HOOK|$GATE_PIN|1942|700" "$WORKER|$WORKER_PIN|3873|600"; do
  IFS='|' read -r f pin bytes mode <<< "$spec"
  [ -f "$f" ] && [ ! -L "$f" ] && [ "$(stat -c '%u:%a:%h' "$f")" = "$(id -u):$mode:1" ] || hold SOURCE_TYPE_MODE
  [ "$(wc -c < "$f" | tr -d ' ')" = "$bytes" ] && [ "$(sha256sum "$f" | cut -d ' ' -f1)" = "$pin" ] || hold SOURCE_PIN
done
sh -n "$HOOK" || hold HOOK_SYNTAX
[ ! -e "$ENABLE" ] && [ ! -L "$ENABLE" ] && [ ! -e "$LOCK" ] && [ ! -L "$LOCK" ] || hold ACTIVE_OR_UNSAFE_CONTROL
[ -f "$STOP" ] && [ ! -L "$STOP" ] && [ "$(stat -c '%u:%a:%h' "$STOP")" = "$(id -u):600:1" ] && [ ! -s "$STOP" ] || hold STOP_NOT_SAFE
[ -f "$LOG" ] && [ ! -L "$LOG" ] && [ "$(stat -c '%u:%a:%h' "$LOG")" = "$(id -u):600:1" ] && [ -s "$LOG" ] || hold OLD_LOG_UNSAFE
[ -f "$BOOTLOG" ] && [ ! -L "$BOOTLOG" ] && [ "$(stat -c '%u:%a:%h' "$BOOTLOG")" = "$(id -u):600:1" ] && [ "$(wc -c < "$BOOTLOG")" -le 32768 ] || hold OLD_BOOTLOG_UNSAFE
before_start="$(grep -c ' SHIFT_STARTED$' "$LOG" || true)"
before_stop="$(grep -c ' SHIFT_STOPPED$' "$LOG" || true)"
[ "$before_start" -eq "$before_stop" ] && [ "$before_start" -ge 1 ] || hold PREVIOUS_SHIFT_UNBALANCED
tail -n 1 "$LOG" | grep -Eq ' SHIFT_STOPPED$' || hold PREVIOUS_SHIFT_NOT_STOPPED
ARMED=0; DONE=0; WATCHDOG_PID=''
restore_stop(){
  if [ "$ARMED" = 1 ]; then
    if [ -f "$ENABLE" ] && [ ! -L "$ENABLE" ] && [ "$(cat "$ENABLE")" = 'OWNER_APPROVED_S9_STAGE11B_BOOT_V1' ]; then
      rm -f -- "$ENABLE" || printf 'S9_SCREENOFF_HOLD=ENABLE_CLEANUP\n' >&2
    elif [ -e "$ENABLE" ] || [ -L "$ENABLE" ]; then
      printf 'S9_SCREENOFF_HOLD=UNSAFE_ENABLE_PRESENT\n' >&2
    fi
    if [ ! -e "$STOP" ] && [ ! -L "$STOP" ]; then
      (set -C; : > "$STOP") || printf 'S9_SCREENOFF_HOLD=STOP_RESTORE\n' >&2
    fi
  fi
  if [ "$DONE" = 1 ] && [ -n "$WATCHDOG_PID" ]; then
    kill "$WATCHDOG_PID" 2>/dev/null || true
  fi
}
trap restore_stop EXIT
trap 'exit 130' INT
trap 'exit 143' TERM
# One-shot 210-second backup STOP, armed BEFORE removing the existing STOP.
# It is best effort if Android suspends or kills all Termux processes.
nohup sh -c '
  sleep 210
  a="$1"; en="$a/OWNER_BOOT_ENABLE"; stop="$a/STOP"
  if [ -f "$en" ] && [ ! -L "$en" ] && [ "$(cat "$en")" = "OWNER_APPROVED_S9_STAGE11B_BOOT_V1" ]; then rm -f -- "$en"; fi
  if [ ! -e "$stop" ] && [ ! -L "$stop" ]; then (umask 077; set -C; : > "$stop"); fi
' _ "$A" </dev/null >/dev/null 2>&1 &
WATCHDOG_PID=$!
[ "$WATCHDOG_PID" -gt 0 ] && kill -0 "$WATCHDOG_PID" 2>/dev/null || hold WATCHDOG_NOT_ARMED
ARMED=1
rm -f -- "$STOP" || hold STOP_RELEASE
[ ! -e "$STOP" ] && [ ! -L "$STOP" ] || hold STOP_RELEASE_INCOMPLETE
(set -C; printf 'OWNER_APPROVED_S9_STAGE11B_BOOT_V1\n' > "$ENABLE") || hold ENABLE_CREATE
[ "$(stat -c '%u:%a:%h' "$ENABLE")" = "$(id -u):600:1" ] || hold ENABLE_MODE
result="$(sh "$HOOK")" || hold HOOK_FAILED
[ "$result" = 'S9_BOOT_START_REQUESTED_NOT_RUNNING_PROOF' ] || hold HOOK_RESPONSE
rm -f -- "$ENABLE" || hold ENABLE_REMOVE
[ ! -e "$ENABLE" ] && [ ! -L "$ENABLE" ] || hold ENABLE_REMAINS
ready=0; worker_pid=''
for ((i=0;i<20;i++)); do
  count="$(grep -c ' SHIFT_STARTED$' "$LOG" || true)"
  if [ "$count" -eq $((before_start+1)) ] && [ -f "$LOCK/pid" ] && [ ! -L "$LOCK/pid" ]; then
    worker_pid="$(cat "$LOCK/pid")"
    case "$worker_pid" in ''|*[!0-9]*) hold BAD_PID ;; esac
    if kill -0 "$worker_pid" 2>/dev/null; then ready=1; break; fi
  fi
  sleep 2
done
[ "$ready" = 1 ] || hold WORKER_NOT_OBSERVED
printf 'S9_SCREENOFF_WORKER_RUNNING_ENABLE_REMOVED\n'
start_window="$(date -u +'%Y-%m-%dT%H:%M:%SZ')"
printf 'S9_SCREENOFF_WINDOW_START_UTC=%s\n' "$start_window"
printf 'S9_SCREENOFF_LOCK_SCREEN_NOW\n'
# Owner should turn screen off immediately; no wake lock or new cloud job.
sleep 145
end_window="$(date -u +'%Y-%m-%dT%H:%M:%SZ')"
printf 'S9_SCREENOFF_WINDOW_END_UTC=%s\n' "$end_window"
[ -f "$LOCK/pid" ] && [ ! -L "$LOCK/pid" ] && [ "$(cat "$LOCK/pid")" = "$worker_pid" ] && kill -0 "$worker_pid" 2>/dev/null || hold WORKER_NOT_ALIVE_AFTER_WINDOW
printf 'S9_SCREENOFF_WORKER_ALIVE_AFTER_WINDOW\n'
if [ ! -e "$STOP" ] && [ ! -L "$STOP" ]; then (set -C; : > "$STOP") || hold STOP_REQUEST; fi
[ -f "$STOP" ] && [ ! -L "$STOP" ] && [ "$(stat -c '%u:%a:%h' "$STOP")" = "$(id -u):600:1" ] || hold STOP_UNSAFE_AFTER_REQUEST
printf 'S9_SCREENOFF_STOP_RESTORED\n'
closed=0
for ((i=0;i<350;i++)); do
  nstart="$(grep -c ' SHIFT_STARTED$' "$LOG" || true)"
  nstop="$(grep -c ' SHIFT_STOPPED$' "$LOG" || true)"
  if [ "$nstart" -eq $((before_start+1)) ] && [ "$nstop" -eq $((before_stop+1)) ] && [ ! -e "$LOCK" ] && [ ! -L "$LOCK" ]; then
    closed=1; break
  fi
  sleep 2
done
[ "$closed" = 1 ] || hold SHUTDOWN_UNVERIFIED
[ ! -e "$ENABLE" ] && [ ! -L "$ENABLE" ] && [ -f "$STOP" ] && [ ! -L "$STOP" ] || hold FINAL_CONTROLS
DONE=1
printf 'S9_SCREENOFF_NEW_SHIFT_STOP_VERIFIED_STOP_PRESENT\n'
)
