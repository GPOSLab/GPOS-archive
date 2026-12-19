#!/data/data/com.termux/files/usr/bin/bash
# GPOS ORIGINAL GRANDMA RELAY / existing Froggy TEST lineage.
# Public bootstrap ONLY: fetch hash-pinned private job through existing authenticated Hands shelf.
# NO manual file transport, no install, no new signer and no change to old CDU endpoint.
set -Eeuo pipefail
umask 077
hold(){ printf 'FROGGY_V02_SHELF_HOLD=%s\n' "$*" >&2; exit 69; }
BASE='https://jovkiokgorpwfblcmyce.supabase.co/functions/v1/gpos-s8-cdu-test-bake-v1'
DEVICE='gpos-s8-pocketworkshop-20261023'
RUNNER_SHA='4f30d127a49054a6820435ce366ec80389ba2e6f8db5626379bee2f7c490c0c0'
for c in curl sha256sum bash mktemp; do command -v "$c" >/dev/null || hold "existing Termux command missing: $c"; done
ROOT="$HOME/GPOS/LilBaker"
KEYFILE="$HOME/GPOS/Hands/s8.key"
[ -d "$HOME/GPOS" ] && [ ! -L "$HOME/GPOS" ] || hold 'existing GPOS root missing/unsafe'
[ -d "$ROOT" ] && [ ! -L "$ROOT" ] || hold 'existing LilBaker root missing/unsafe'
[ -s "$KEYFILE" ] && [ -f "$KEYFILE" ] && [ ! -L "$KEYFILE" ] || hold 'existing Hands credential unavailable/unsafe'
KEY="$(cat "$KEYFILE")"
[ "${#KEY}" -eq 44 ] || hold 'existing Hands credential format mismatch'
WORK="$(mktemp -d "$ROOT/.froggy02-shelf-XXXXXXXX")" || hold 'private stage unavailable'
[ -d "$WORK" ] && [ ! -L "$WORK" ] || hold 'private stage unsafe'
trap 'unset KEY; rm -rf -- "$WORK"' EXIT
curl --fail --silent --show-error --max-time 90 --max-redirs 0 \
 -H "x-gpos-hands-device: $DEVICE" -H "x-gpos-hands-key: $KEY" \
 "$BASE/froggy-v02.sh" -o "$WORK/bake.sh" || hold 'authenticated Froggy v0.2 source retrieval failed'
unset KEY
printf '%s  %s\n' "$RUNNER_SHA" "$WORK/bake.sh" | sha256sum -c --status || hold 'Froggy v0.2 source SHA mismatch'
bash -n "$WORK/bake.sh" || hold 'Froggy v0.2 recipe syntax invalid'
printf 'FROGGY_V02_SHELF_AUTH_AND_HASH=PASS\n'
bash "$WORK/bake.sh"
