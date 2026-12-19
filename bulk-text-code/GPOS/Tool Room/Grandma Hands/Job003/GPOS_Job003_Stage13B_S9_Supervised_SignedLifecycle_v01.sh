(
set -euo pipefail
umask 077
A="$HOME/GPOS/Hands/Auto"
P="$HOME/GPOS/Hands/PPF_v0_1"
H="$HOME/GPOS/Hands"
W="$A/s9_job003_ppf_auto_worker_v02.sh"
V="$P/gpos_s9_ppf_selfinspect_v02.py"
F="$P/ppf.py"
C="$H/s9_job003_core_client_v01.py"
K="$H/s9-core.key"
STOP="$A/STOP"
LOCK="$A/LOCK"
ENABLE="$A/OWNER_BOOT_ENABLE"
LOG="$A/worker.log"
REPORTER="$A/gpos_s9_stage13_lifecycle_reporter_v01.py"
REPORTER_PIN='9f2c610871f79935c9988bb34af148d5c883a679795371b3ec1dff5cb09c3a17'
[ -f "$REPORTER" ] && [ ! -L "$REPORTER" ] && [ "$(stat -c '%u:%a' "$REPORTER")" = "$(id -u):600" ] && [ "$(sha256sum "$REPORTER" | cut -d' ' -f1)" = "$REPORTER_PIN" ] || { echo S9_STAGE13_HOLD=REPORTER_PIN; exit 45; }
armed=0
halt() { echo "S9_STAGE12D_HOLD=$1" >&2; exit 45; }
stop_request() {
  if [ "$armed" = 1 ]; then
    if [ ! -e "$STOP" ] && [ ! -L "$STOP" ]; then
      (umask 077; set -C; : > "$STOP") || echo 'S9_STAGE12D_HOLD=STOP_CREATE' >&2
    fi
  fi
}
trap stop_request EXIT
trap 'exit 130' INT
trap 'exit 143' TERM
for d in "$HOME/GPOS" "$H" "$P" "$A"; do
  [ -d "$d" ] && [ ! -L "$d" ] || halt BAD_WORKSHOP_DIRECTORY
done
[ "$(stat -c '%u:%a' "$A")" = "$(id -u):700" ] || halt AUTO_DIRECTORY_MODE
[ -f "$STOP" ] && [ ! -L "$STOP" ] && [ ! -s "$STOP" ] && [ "$(stat -c '%u:%a' "$STOP")" = "$(id -u):600" ] || halt STOP_REQUIRED
[ ! -e "$LOCK" ] && [ ! -L "$LOCK" ] && [ ! -e "$ENABLE" ] && [ ! -L "$ENABLE" ] || halt RECEIVER_ACTIVE_OR_BOOT_ENABLED
for spec in \
  "$W|074c642aff518884af452c1cbe89a7428c94a721eae881f0dfb785e133e49e49|600" \
  "$V|200cd3515576380bc65dc0ffa88e61302e5acf95b275d2ebe3a3b926ea3bd10d|600" \
  "$F|e9a97912598cd8727cc0f9e6153856f4c564502aebdef04d0b5fb0dff333791b|600" \
  "$C|003195755ab7d08296d54364d52a9dc5649c4f99fcc922377b740f3901034799|600"; do
  IFS='|' read -r file sha mode <<< "$spec"
  [ -f "$file" ] && [ ! -L "$file" ] && [ "$(stat -c '%u:%a' "$file")" = "$(id -u):$mode" ] || halt SOURCE_PATH_OR_MODE
  [ "$(sha256sum "$file" | cut -d' ' -f1)" = "$sha" ] || halt SOURCE_HASH
 done
[ -f "$K" ] && [ ! -L "$K" ] && [ "$(stat -c '%u:%a' "$K")" = "$(id -u):600" ] || halt CORE_KEY_PATH_OR_MODE
if [ -e "$LOG" ] || [ -L "$LOG" ]; then
  [ -f "$LOG" ] && [ ! -L "$LOG" ] && [ "$(stat -c '%u:%a' "$LOG")" = "$(id -u):600" ] || halt OLD_LOG_PATH
  offset="$(wc -c < "$LOG")"
else
  offset=0
fi
out="$(mktemp "$A/.stage12d-v02-output.XXXXXXXX")" || halt TRIAL_OUTPUT
[ -f "$out" ] && [ "$(stat -c '%u:%a' "$out")" = "$(id -u):600" ] || halt TRIAL_OUTPUT_MODE
# Best-effort independent timer: if foreground controller is interrupted,
# request STOP after a bounded window. Android can still suspend both processes.
nohup sh -c '
  sleep 420
  d="$1"
  if [ ! -e "$d/STOP" ] && [ ! -L "$d/STOP" ]; then
    (umask 077; set -C; : > "$d/STOP")
  fi
' _ "$A" </dev/null >/dev/null 2>&1 &
watchdog_pid=$!
[ "$watchdog_pid" -gt 0 ] && kill -0 "$watchdog_pid" 2>/dev/null || halt WATCHDOG_NOT_ARMED
armed=1
rm -- "$STOP" || halt STOP_REMOVE
[ ! -e "$STOP" ] && [ ! -L "$STOP" ] || halt STOP_REMAINS
nohup bash "$W" > "$out" 2>&1 </dev/null &
worker_pid=$!
ready=0
for ((i=0;i<30;i++)); do
  if [ -f "$LOCK/pid" ] && [ ! -L "$LOCK/pid" ] && [ "$(cat "$LOCK/pid")" = "$worker_pid" ] && kill -0 "$worker_pid" 2>/dev/null && grep -Fqx 'S9_AUTO_SHIFT_STARTED' "$out"; then
    ready=1
    break
  fi
  sleep 1
done
[ "$ready" = 1 ] || halt WORKER_NOT_READY
SESSION_ID="$(python -c 'import uuid; print(uuid.uuid4())')" || halt SESSION_ID
python "$REPORTER" --phase READY --session "$SESSION_ID" --worker-pid "$worker_pid" --log-offset "$offset" || halt SIGNED_READY_RECEIPT
printf 'S9_STAGE13_SESSION_ID=%s\n' "$SESSION_ID"
printf 'S9_STAGE12D_V02_WORKER_READY_FOR_ONE_JOB\n'
printf 'S9_STAGE12D_NO_BOOT_ENABLE_NO_PERSISTENCE\n'
# Leave this Termux session running and return to ChatGPT with the marker.
# If an approved job is receipt-logged, request STOP promptly.
received=0
for ((i=0;i<360;i++)); do
  if [ -e "$STOP" ] || [ -L "$STOP" ]; then break; fi
  if [ -f "$LOG" ] && [ ! -L "$LOG" ] && tail -c +"$((offset+1))" "$LOG" | grep -Fq ' SESSION_JOB_RECEIPTED'; then
    received=1
    break
  fi
  sleep 1
done
stop_request
[ -f "$STOP" ] && [ ! -L "$STOP" ] && [ "$(stat -c '%u:%a' "$STOP")" = "$(id -u):600" ] || halt STOP_NOT_RESTORED
if [ "$received" = 1 ]; then
  printf 'S9_STAGE12D_REMOTE_JOB_LOGGED_STOP_REQUESTED\n'
else
  printf 'S9_STAGE12D_NO_JOB_OBSERVED_STOP_REQUESTED\n'
fi
closed=0
for ((i=0;i<670;i++)); do
  if [ ! -e "$LOCK" ] && [ ! -L "$LOCK" ] && [ -f "$LOG" ] && [ ! -L "$LOG" ] && tail -c +"$((offset+1))" "$LOG" | grep -Fq ' SHIFT_STOPPED'; then
    closed=1
    break
  fi
  sleep 1
done
[ "$closed" = 1 ] || halt WORKER_STOP_UNVERIFIED
[ ! -e "$ENABLE" ] && [ ! -L "$ENABLE" ] || halt BOOT_ENABLE_APPEARED
python "$REPORTER" --phase STOP_VERIFIED --session "$SESSION_ID" --worker-pid "$worker_pid" --log-offset "$offset" || halt SIGNED_STOP_RECEIPT
printf 'S9_STAGE12D_STOP_VERIFIED_ENABLE_ABSENT\n'
)
