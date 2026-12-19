#!/data/data/com.termux/files/usr/bin/bash
# GPOS CDU/Froggy v0.2 - SAME ORIGINAL HANDS PIPE, original v0.1 endpoint names, version 2 selected only by query.
# No manual Owner downloads; no Google Drive/GitHub/ZIP shuttle; no install.
set -euo pipefail
umask 077
hold(){ printf 'FROGGY_PIPE_HOLD=%s\n' "$*" >&2; exit 69; }
BASE='https://jovkiokgorpwfblcmyce.supabase.co/functions/v1/gpos-s8-cdu-test-bake-v1'
DEVICE='gpos-s8-pocketworkshop-20261023'
SOURCE_SHA='0101e348024524bc003b225fc035c4072589a629e1cba37d42dc261d73f6ea56'
BAKE_SHA='836a2a8b9ef81d317b8636954a855bb4fe828da819fdd9312956b584ab16d1c4'
K="$HOME/GPOS/Hands/s8.key"
[ -s "$K" ] && [ ! -L "$K" ] || hold 'existing S8 Hands credential missing'
KEY="$(cat "$K")"
[ "${#KEY}" = 44 ] || hold 'existing credential format invalid'
for c in curl bash sha256sum unzip python3;do command -v "$c" >/dev/null || hold "existing tool missing $c";done
ROOT="$HOME/GPOS/LilBaker"
[ -d "$ROOT" ] && [ ! -L "$ROOT" ] || hold 'existing private Lil Baker root missing'
WORK="$(mktemp -d "$ROOT/CDU_V02_PIPE_XXXXXXXX")" || hold 'private scratch creation failed'
[ -d "$WORK" ] || hold 'private scratch invalid'
for spec in "bundle|$SOURCE_SHA|source.zip" "bake.sh|$BAKE_SHA|bake.sh";do
  IFS='|' read -r route fingerprint filename <<< "$spec"
  curl --fail --silent --show-error --max-time 90 --max-redirs 0 \
    -H "x-gpos-hands-device: $DEVICE" -H "x-gpos-hands-key: $KEY" \
    "$BASE/$route?version=2" -o "$WORK/$filename" || hold "authenticated $route unavailable"
  printf '%s  %s\n' "$fingerprint" "$WORK/$filename" | sha256sum -c --status || hold "$route hash mismatch"
done
unset KEY
unzip -tqq "$WORK/source.zip" || hold 'source ZIP CRC invalid'
bash -n "$WORK/bake.sh" || hold 'delivered native recipe syntax invalid'
bash "$WORK/bake.sh" "$WORK/source.zip"
