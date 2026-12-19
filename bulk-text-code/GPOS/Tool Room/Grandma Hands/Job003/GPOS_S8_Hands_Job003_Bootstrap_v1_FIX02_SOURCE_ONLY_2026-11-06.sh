#!/data/data/com.termux/files/usr/bin/bash
# GPOS Hands Job003 installer: no apps, no keys sent, no replacing other boot entries.
set -euo pipefail
umask 077
base="$HOME/GPOS/Hands/Auto"
api='https://jovkiokgorpwfblcmyce.supabase.co/functions/v1/gpos-s8-hands-v1'
client_pin='30193d979fb5de5ca3e337bbb1f2fc0f5a61a16a55a56979c6d4566143d26bc7'
worker_pin='f35404e43af282f4a0b3fb932d35a4819ea74e4c645e56332fa776fa65b3cb08'
fail() { printf 'JOB003_HOLD=%s\n' "$1"; exit 40; }
for t in curl sha256sum bash mktemp wc nohup; do command -v "$t" >/dev/null || fail "MISSING_TOOL_$t"; done
[ -d "$HOME/GPOS/Hands" ] && [ ! -L "$HOME/GPOS/Hands" ] || fail 'EXISTING_HANDS_MISSING'
[ -f "$HOME/GPOS/Hands/s8.key" ] && [ ! -L "$HOME/GPOS/Hands/s8.key" ] || fail 'S8_KEY_MISSING'
if [ -e "$base" ] || [ -L "$base" ]; then
  [ -d "$base" ] && [ ! -L "$base" ] || fail 'BAD_AUTO_FOLDER'
else mkdir -m 700 "$base" || fail 'AUTO_CREATE'; fi
chmod 700 "$base"
[ ! -e "$base/STOP" ] || fail 'OWNER_STOP_FILE_PRESENT'
for spec in 'client_v1.sh' 'worker_v1.sh'; do
  case "$spec" in
    client_v1.sh) pin="$client_pin"; url="$api/client" ;;
    worker_v1.sh) pin="$worker_pin"; url="$api/auto-v1/worker" ;;
  esac
  path="$base/$spec"
  [ ! -L "$path" ] || fail "SYMLINK_$spec"
  if [ -e "$path" ]; then
    [ -f "$path" ] || fail "NOT_FILE_$spec"
    got="$(sha256sum "$path")"; got="${got%% *}"
    [ "$got" = "$pin" ] || fail "EXISTING_COLLISION_$spec"
  else
    tmp="$(mktemp "$base/.new.XXXXXXXX")" || fail 'TEMP'
    if ! curl -fsS --max-time 30 "$url" -o "$tmp"; then rm -f "$tmp"; fail "DOWNLOAD_$spec"; fi
    got="$(sha256sum "$tmp")"; got="${got%% *}"
    [ "$got" = "$pin" ] || { rm -f "$tmp"; fail "BAD_SHA_$spec"; }
    bash -n "$tmp" || { rm -f "$tmp"; fail "BAD_SYNTAX_$spec"; }
    chmod 600 "$tmp"
    # No-overwrite. Fail rather than replace anything existing.
    if ! (set -C; cat "$tmp" > "$path"); then rm -f "$tmp"; fail "CREATE_ONLY_FAILED_$spec"; fi
    got="$(sha256sum "$path")"; got="${got%% *}"
    [ "$got" = "$pin" ] || fail "WRITE_HASH_MISMATCH_$spec"
    rm -f "$tmp"
  fi
  printf 'JOB003_PIN_OK=%s\n' "$spec"
done
# Only add a distinct boot hook if the pre-existing Termux:Boot add-on is already installed.
# Merely creating it is not evidence that the add-on was launched/qualified on this S8.
boot='UNAVAILABLE'
if command -v pm >/dev/null 2>&1 && pm list packages com.termux.boot 2>/dev/null | grep -qx 'package:com.termux.boot'; then
  boot_dir="$HOME/.termux/boot"
  if [ -L "$HOME/.termux" ] || [ -L "$boot_dir" ]; then fail 'UNSAFE_BOOT_DIR'; fi
  if [ -d "$HOME/.termux" ]; then
    if [ -e "$boot_dir" ]; then [ -d "$boot_dir" ] || fail 'BOOT_DIR_COLLISION'; else mkdir "$boot_dir" || fail 'BOOT_DIR_CREATE'; fi
    hook="$boot_dir/99-gpos-hands-job003"
    expected="#!/data/data/com.termux/files/usr/bin/sh
[ -e \"\$HOME/GPOS/Hands/Auto/STOP\" ] && exit 0
nohup /data/data/com.termux/files/usr/bin/bash \"\$HOME/GPOS/Hands/Auto/worker_v1.sh\" </dev/null >/dev/null 2>&1 &
exit 0
"
    if [ -e "$hook" ] || [ -L "$hook" ]; then
      [ -f "$hook" ] && [ ! -L "$hook" ] && [ "$(cat "$hook")" = "${expected%$'\n'}" ] || fail 'EXISTING_BOOT_HOOK_COLLISION'
    else
      (umask 077; printf '%s' "$expected" > "$hook") || fail 'BOOT_HOOK_CREATE'
      chmod 700 "$hook"
    fi
    boot='STAGED_NOT_PROVEN'
  else boot='TERMUX_CONFIG_UNAVAILABLE'; fi
fi
# Start existing restricted worker in background, no wake-lock and no new permissions.
# Check for preexisting lock; no stop/kill of other processes.
if [ -d "$base/LOCK" ]; then
  bootstate='ALREADY_RUNNING_OR_STALE_LOCK'
else
  nohup bash "$base/worker_v1.sh" </dev/null >/dev/null 2>&1 &
  bootstate='START_REQUESTED'
fi
printf 'JOB003_LOCAL_SETUP=PASS\nJOB003_BOOT_HOOK=%s\nJOB003_WORKER=%s\n' "$boot" "$bootstate"
