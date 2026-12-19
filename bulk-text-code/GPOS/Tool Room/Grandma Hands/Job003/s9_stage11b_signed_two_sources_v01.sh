(
set -euo pipefail
umask 077
H="$HOME/GPOS/Hands"; A="$H/Auto"; K="$H/s9-core.key"; BOOT="$HOME/.termux/boot"
BASE='https://jovkiokgorpwfblcmyce.supabase.co/functions/v1/gpos-core'
DEVICE='core-d881358430718cbea4afcb19'
PUBPIN='d881358430718cbea4afcb19d4c182854f5062d96d07677a85116999df01aa8e'
EMPTY='e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855'
PINS='s9_job003_ppf_auto_worker_v01.sh|c668659f09c358413233ddea6bbb32b8ae71df3016768e2f890ceab2100e4448|3873
s9_job003_boot_gate_v01.sh|a3dc233387d2d77b0e00baf4097490c5a6152786c307d46b44bbb27630ec1375|1942'
hold(){ printf 'S9_STAGE11B_HOLD=%s\n' "$1" >&2; exit 45; }
[ -d "$HOME/GPOS" ] && [ ! -L "$HOME/GPOS" ] && [ -d "$H" ] && [ ! -L "$H" ] || hold HOME
[ -f "$K" ] && [ ! -L "$K" ] && [ "$(stat -c '%u:%a' "$K")" = "$(id -u):600" ] || hold KEY
[ -f "$H/s9-core.pub.der" ] && [ ! -L "$H/s9-core.pub.der" ] && [ "$(sha256sum "$H/s9-core.pub.der" | cut -d' ' -f1)" = "$PUBPIN" ] || hold IDENTITY
if [ -e "$BOOT" ] || [ -L "$BOOT" ]; then
  [ -d "$BOOT" ] && [ ! -L "$BOOT" ] || hold BOOT_DIR
  [ -z "$(find "$BOOT" -mindepth 1 -maxdepth 1 -print -quit)" ] || hold BOOT_NOT_EMPTY
fi
if [ -e "$A" ] || [ -L "$A" ]; then
  [ -d "$A" ] && [ ! -L "$A" ] && [ "$(stat -c '%u:%a' "$A")" = "$(id -u):700" ] || hold AUTO_DIR
fi
[ ! -e "$A/OWNER_BOOT_ENABLE" ] && [ ! -L "$A/OWNER_BOOT_ENABLE" ] || hold ENABLE_ALREADY_PRESENT
while IFS='|' read -r name pin bytes; do
  f="$A/$name"
  if [ -e "$f" ] || [ -L "$f" ]; then
    [ -f "$f" ] && [ ! -L "$f" ] && [ "$(stat -c '%u:%a' "$f")" = "$(id -u):600" ] && [ "$(wc -c < "$f" | tr -d ' ')" = "$bytes" ] && [ "$(sha256sum "$f" | cut -d' ' -f1)" = "$pin" ] || hold EXISTING_COLLISION
  fi
done <<< "$PINS"
TMP="$(mktemp -d "$H/.s9stage11b.XXXXXXXX")" || hold TMP
trap 'rm -rf -- "$TMP"' EXIT
while IFS='|' read -r name pin bytes; do
  path="/hands-s9/ppf/v01/$name"
  ts="$(date +%s%3N)"; nonce="$(openssl rand -hex 16)" || hold NONCE
  sig="$(printf 'GET\n%s\n%s\n%s\n%s' "$path" "$ts" "$nonce" "$EMPTY" | openssl dgst -sha256 -sign "$K" | openssl base64 -A)" || hold SIGN
  curl -fsS --max-time 25 -H "x-core-device: $DEVICE" -H "x-core-ts: $ts" -H "x-core-nonce: $nonce" -H "x-core-signature: $sig" -o "$TMP/$name" "$BASE$path" || hold SIGNED_GET
  [ "$(wc -c < "$TMP/$name" | tr -d ' ')" = "$bytes" ] || hold SIZE
  [ "$(sha256sum "$TMP/$name" | cut -d' ' -f1)" = "$pin" ] || hold SHA
done <<< "$PINS"
[ -e "$A" ] || mkdir -m 700 "$A" || hold CREATE_AUTO
[ -d "$A" ] && [ ! -L "$A" ] && [ "$(stat -c '%u:%a' "$A")" = "$(id -u):700" ] || hold AUTO_DIR_CHANGED
while IFS='|' read -r name pin bytes; do
  f="$A/$name"
  if [ ! -e "$f" ] && [ ! -L "$f" ]; then
    ( set -C; cat "$TMP/$name" > "$f" ) || hold NO_CLOBBER
  fi
  [ -f "$f" ] && [ ! -L "$f" ] && [ "$(stat -c '%u:%a' "$f")" = "$(id -u):600" ] && [ "$(wc -c < "$f" | tr -d ' ')" = "$bytes" ] && [ "$(sha256sum "$f" | cut -d' ' -f1)" = "$pin" ] || hold POSTPIN
  printf 'S9_STAGE11B_PIN_OK=%s\n' "$name"
done <<< "$PINS"
printf 'S9_STAGE11B_SOURCE_STAGED_ONLY_NO_EXECUTION\n'
)
