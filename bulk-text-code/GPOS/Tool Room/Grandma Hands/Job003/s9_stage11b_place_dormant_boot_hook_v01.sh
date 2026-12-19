(
set -euo pipefail
umask 077
A="$HOME/GPOS/Hands/Auto"; D="$HOME/.termux/boot"
SRC="$A/s9_job003_boot_gate_v01.sh"
WORKER="$A/s9_job003_ppf_auto_worker_v01.sh"
HOOK="$D/99-gpos-hands-job003"
GATE_PIN='a3dc233387d2d77b0e00baf4097490c5a6152786c307d46b44bbb27630ec1375'
WORKER_PIN='c668659f09c358413233ddea6bbb32b8ae71df3016768e2f890ceab2100e4448'
hold(){ printf 'S9_STAGE11B_HOOK_HOLD=%s\n' "$1" >&2; exit 45; }
for d in "$HOME/GPOS" "$HOME/GPOS/Hands" "$A"; do
  [ -d "$d" ] && [ ! -L "$d" ] || hold UNSAFE_HANDS_DIR
done
[ "$(stat -c '%u:%a' "$A")" = "$(id -u):700" ] || hold HANDS_PERMISSIONS
[ -d "$HOME/.termux" ] && [ ! -L "$HOME/.termux" ] || hold TERMUX_DIR
[ -d "$D" ] && [ ! -L "$D" ] && [ "$(stat -c '%u:%a' "$D")" = "$(id -u):700" ] || hold BOOT_DIR
[ -z "$(find "$D" -mindepth 1 -maxdepth 1 -print -quit)" ] || hold BOOT_NOT_EMPTY
[ ! -e "$A/OWNER_BOOT_ENABLE" ] && [ ! -L "$A/OWNER_BOOT_ENABLE" ] || hold BOOT_ENABLE_PRESENT
for spec in "$SRC|$GATE_PIN|1942" "$WORKER|$WORKER_PIN|3873"; do
  IFS='|' read -r f pin bytes <<< "$spec"
  [ -f "$f" ] && [ ! -L "$f" ] && [ "$(stat -c '%u:%a' "$f")" = "$(id -u):600" ] || hold SOURCE_PATH_OR_MODE
  [ "$(wc -c < "$f" | tr -d ' ')" = "$bytes" ] && [ "$(sha256sum "$f" | cut -d ' ' -f1)" = "$pin" ] || hold SOURCE_PIN
done
sh -n "$SRC" || hold BOOT_SOURCE_SYNTAX
[ ! -e "$HOOK" ] && [ ! -L "$HOOK" ] || hold HOOK_ALREADY_PRESENT
( set -C; cat "$SRC" > "$HOOK" ) || hold NO_CLOBBER
[ "$(sha256sum "$HOOK" | cut -d ' ' -f1)" = "$GATE_PIN" ] || hold COPY_PIN
chmod 700 "$HOOK" || hold HOOK_MODE
[ -f "$HOOK" ] && [ ! -L "$HOOK" ] && [ "$(stat -c '%u:%a' "$HOOK")" = "$(id -u):700" ] || hold POSTMODE
[ ! -e "$A/OWNER_BOOT_ENABLE" ] && [ ! -L "$A/OWNER_BOOT_ENABLE" ] || hold ENABLE_CHANGED
printf 'S9_STAGE11B_DORMANT_HOOK_STAGED_NO_EXECUTION\n'
)
