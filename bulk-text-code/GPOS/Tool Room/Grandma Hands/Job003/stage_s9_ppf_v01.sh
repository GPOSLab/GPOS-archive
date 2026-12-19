(
set -euo pipefail
umask 077
G="$HOME/GPOS"; H="$G/Hands"; K="$H/s9-core.key"
DEVICE='core-d881358430718cbea4afcb19'
BASE='https://jovkiokgorpwfblcmyce.supabase.co/functions/v1/gpos-core'
EMPTY='e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855'
DEST="$H/PPF_v0_1"
hold() { printf 'S9_PPF_HOLD=%s\n' "$1" >&2; exit 45; }
[ -d "$G" ] && [ ! -L "$G" ] && [ -d "$H" ] && [ ! -L "$H" ] || hold 'UNSAFE_GPOS_HOME'
[ -f "$K" ] && [ ! -L "$K" ] && [ -r "$K" ] || hold 'MISSING_OR_UNSAFE_S9_KEY'
[ ! -e "$DEST" ] && [ ! -L "$DEST" ] || hold 'ALREADY_STAGED_NO_OVERWRITE'
TMP="$(mktemp -d "$H/.s9-ppf-v01.XXXXXXXX")" || hold 'PRIVATE_TEMP'
trap 'rm -rf -- "$TMP"' EXIT
# Exact hardcoded signed-source paths; never fetch a user-provided URL.
while IFS='|' read -r NAME EXPECTED SIZE; do
  [ -n "$NAME" ] || continue
  PATH_="/hands-s9/ppf/v01/$NAME"
  TS="$(date +%s%3N)"; NONCE="$(openssl rand -hex 16)"
  SIG="$(printf 'GET\n%s\n%s\n%s\n%s' "$PATH_" "$TS" "$NONCE" "$EMPTY" | openssl dgst -sha256 -sign "$K" | openssl base64 -A)" || hold 'SIGN_FAILURE'
  curl --fail --silent --show-error --max-time 25 -H "x-core-device: $DEVICE" -H "x-core-ts: $TS" -H "x-core-nonce: $NONCE" -H "x-core-signature: $SIG" -o "$TMP/$NAME" "$BASE$PATH_" || hold 'SIGNED_SOURCE_FETCH'
  [ -f "$TMP/$NAME" ] && [ ! -L "$TMP/$NAME" ] || hold 'SOURCE_TYPE'
  [ "$(wc -c < "$TMP/$NAME" | tr -d ' ')" = "$SIZE" ] || hold 'SOURCE_SIZE'
  [ "$(sha256sum "$TMP/$NAME" | cut -d' ' -f1)" = "$EXPECTED" ] || hold 'SOURCE_SHA'
done <<'FIXED_SOURCE_PINS'
ppf.py|e9a97912598cd8727cc0f9e6153856f4c564502aebdef04d0b5fb0dff333791b|3780
gpos_s9_hands_ppf_binding_v01.py|2a8edb6f2bf693b730c3f41ad9576893c8c1309ffe246a94f7b7fecbf887e2f8|8441
gpos_s9_hands_ppf_session_v01.py|6aa5e5578ef9743c73ec6d65be2d5ee9779b4d99ee056e79eee6601a70ef5213|5197
FIXED_SOURCE_PINS
[ ! -e "$DEST" ] && [ ! -L "$DEST" ] || hold 'TARGET_CHANGED'
python - "$TMP" "$DEST" <<'PY'
import os,sys
from pathlib import Path
src,dst=map(Path,sys.argv[1:])
if dst.exists() or dst.is_symlink() or src.is_symlink() or not src.is_dir():
    raise SystemExit('S9_PPF_HOLD=FINAL_TARGET')
try:
    os.rename(src,dst)
except OSError:
    raise SystemExit('S9_PPF_HOLD=ATOMIC_STAGE')
PY
printf 'S9_PPF_SOURCE_STAGED_ONLY_NO_EXECUTION\n'
)
