(
set -euo pipefail
umask 077
G="$HOME/GPOS"; H="$G/Hands"; P="$H/PPF_v0_1"; A="$H/Auto"; B="$HOME/.termux/boot"
KEY="$H/s9-core.key"; PUB="$H/s9-core.pub.der"
BASE='https://jovkiokgorpwfblcmyce.supabase.co/functions/v1/gpos-core'
DEVICE='core-d881358430718cbea4afcb19'
PUBPIN='d881358430718cbea4afcb19d4c182854f5062d96d07677a85116999df01aa8e'
EMPTY='e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855'
OLD_HANDLER_PIN='2b09a59ed431cd4a730f95bb7249b3a14c9026abdba093d1ae969db22668685c'
OLD_WORKER_PIN='c668659f09c358413233ddea6bbb32b8ae71df3016768e2f890ceab2100e4448'
BOOT_PIN='a3dc233387d2d77b0e00baf4097490c5a6152786c307d46b44bbb27630ec1375'
NEW='gpos_s9_ppf_selfinspect_v02.py|200cd3515576380bc65dc0ffa88e61302e5acf95b275d2ebe3a3b926ea3bd10d|14091|P
s9_job003_ppf_auto_worker_v02.sh|074c642aff518884af452c1cbe89a7428c94a721eae881f0dfb785e133e49e49|3873|A'
hold() { printf 'S9_STAGE12_HOLD=%s\n' "$1" >&2; exit 45; }
for d in "$G" "$H" "$P" "$A" "$HOME/.termux" "$B"; do
  [ -d "$d" ] && [ ! -L "$d" ] || hold UNSAFE_DIRECTORY
done
[ "$(stat -c '%u:%a' "$A")" = "$(id -u):700" ] || hold AUTO_MODE
[ "$(stat -c '%u:%a' "$B")" = "$(id -u):700" ] || hold BOOT_MODE
[ -f "$KEY" ] && [ ! -L "$KEY" ] && [ "$(stat -c '%u:%a' "$KEY")" = "$(id -u):600" ] || hold KEY
[ -f "$PUB" ] && [ ! -L "$PUB" ] && [ "$(sha256sum "$PUB" | cut -d' ' -f1)" = "$PUBPIN" ] || hold DEVICE_IDENTITY
[ -f "$A/STOP" ] && [ ! -L "$A/STOP" ] && [ ! -s "$A/STOP" ] && [ "$(stat -c '%u:%a' "$A/STOP")" = "$(id -u):600" ] || hold STOP_REQUIRED
[ ! -e "$A/OWNER_BOOT_ENABLE" ] && [ ! -L "$A/OWNER_BOOT_ENABLE" ] || hold OWNER_ENABLE_PRESENT
[ ! -e "$A/LOCK" ] && [ ! -L "$A/LOCK" ] || hold WORKER_ACTIVE_OR_LOCKED
for spec in "$P/gpos_s9_ppf_selfinspect_v01.py|$OLD_HANDLER_PIN|600" "$A/s9_job003_ppf_auto_worker_v01.sh|$OLD_WORKER_PIN|600" "$B/99-gpos-hands-job003|$BOOT_PIN|700"; do
  IFS='|' read -r path pin mode <<< "$spec"
  [ -f "$path" ] && [ ! -L "$path" ] && [ "$(stat -c '%u:%a' "$path")" = "$(id -u):$mode" ] && [ "$(sha256sum "$path" | cut -d' ' -f1)" = "$pin" ] || hold OLD_SOURCE_OR_BOOT_CHANGED
done
[ "$(find "$B" -mindepth 1 -maxdepth 1 -print | wc -l | tr -d ' ')" = 1 ] || hold BOOT_UNEXPECTED_ENTRIES
while IFS='|' read -r name pin bytes dir; do
  case "$dir" in P) dest="$P/$name" ;; A) dest="$A/$name" ;; *) hold INVALID_TARGET ;; esac
  if [ -e "$dest" ] || [ -L "$dest" ]; then
    [ -f "$dest" ] && [ ! -L "$dest" ] && [ "$(stat -c '%u:%a' "$dest")" = "$(id -u):600" ] && [ "$(wc -c < "$dest" | tr -d ' ')" = "$bytes" ] && [ "$(sha256sum "$dest" | cut -d' ' -f1)" = "$pin" ] || hold TARGET_COLLISION
  fi
done <<< "$NEW"
TMP="$(mktemp -d "$H/.s9stage12.XXXXXXXX")" || hold TMP
trap 'rm -rf -- "$TMP"' EXIT
while IFS='|' read -r name pin bytes dir; do
  path="/hands-s9/ppf/v02/$name"
  ts="$(date +%s%3N)"; nonce="$(openssl rand -hex 16)" || hold NONCE
  sig="$(printf 'GET\n%s\n%s\n%s\n%s' "$path" "$ts" "$nonce" "$EMPTY" | openssl dgst -sha256 -sign "$KEY" | openssl base64 -A)" || hold SIGN
  curl -fsS --max-time 30 -H "x-core-device: $DEVICE" -H "x-core-ts: $ts" -H "x-core-nonce: $nonce" -H "x-core-signature: $sig" -o "$TMP/$name" "$BASE$path" || hold SIGNED_GET
  [ "$(wc -c < "$TMP/$name" | tr -d ' ')" = "$bytes" ] || hold DOWNLOAD_SIZE
  [ "$(sha256sum "$TMP/$name" | cut -d' ' -f1)" = "$pin" ] || hold DOWNLOAD_SHA
 done <<< "$NEW"
while IFS='|' read -r name pin bytes dir; do
  case "$dir" in P) dest="$P/$name" ;; A) dest="$A/$name" ;; esac
  if [ ! -e "$dest" ] && [ ! -L "$dest" ]; then
    (set -C; cat "$TMP/$name" > "$dest") || hold NO_CLOBBER
  fi
  [ -f "$dest" ] && [ ! -L "$dest" ] && [ "$(stat -c '%u:%a' "$dest")" = "$(id -u):600" ] && [ "$(wc -c < "$dest" | tr -d ' ')" = "$bytes" ] && [ "$(sha256sum "$dest" | cut -d' ' -f1)" = "$pin" ] || hold FINAL_PIN
  printf 'S9_STAGE12_SOURCE_PIN_OK=%s\n' "$name"
done <<< "$NEW"
[ -f "$A/STOP" ] && [ ! -L "$A/STOP" ] && [ ! -e "$A/OWNER_BOOT_ENABLE" ] && [ ! -e "$A/LOCK" ] || hold FINAL_SAFETY
printf 'S9_STAGE12_SOURCES_STAGED_ONLY_NO_EXECUTION\n'
)
