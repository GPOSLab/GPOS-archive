(
set -euo pipefail; umask 077
H="$HOME/GPOS/Hands"
D="$H/PPF_v0_1/gpos_s9_ppf_selfinspect_v01.py"
PIN='2b09a59ed431cd4a730f95bb7249b3a14c9026abdba093d1ae969db22668685c'
hold() { echo "S9_PPF_HOLD=$1" >&2; exit 45; }
[ -d "$H/PPF_v0_1" ] && [ ! -L "$H/PPF_v0_1" ] || hold STAGE9_MISSING
if [ -e "$D" ] || [ -L "$D" ]; then
  [ -f "$D" ] && [ ! -L "$D" ] || hold EXISTING_HANDLER_UNSAFE
else
  P='/hands-s9/ppf/v01/gpos_s9_ppf_selfinspect_v01.py'
  F="$(mktemp "$H/.ppf10.XXXXXXXX")"; trap 'rm -f "$F"' EXIT
  T="$(date +%s%3N)"; N="$(openssl rand -hex 16)"
  S="$(printf 'GET\n%s\n%s\n%s\n%s' "$P" "$T" "$N" e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 | openssl dgst -sha256 -sign "$H/s9-core.key" | openssl base64 -A)"
  curl -fsS --max-time 25 -H 'x-core-device: core-d881358430718cbea4afcb19' -H "x-core-ts: $T" -H "x-core-nonce: $N" -H "x-core-signature: $S" -o "$F" "https://jovkiokgorpwfblcmyce.supabase.co/functions/v1/gpos-core$P" || hold SIGNED_FETCH
  [ "$(sha256sum "$F" | cut -d' ' -f1)" = "$PIN" ] || hold DOWNLOADED_SOURCE_HASH
  python - "$F" "$D" <<'PY'
import os,sys
src,dest=sys.argv[1:]
fd=os.open(dest,os.O_WRONLY|os.O_CREAT|os.O_EXCL|getattr(os,'O_NOFOLLOW',0),0o600)
try:
 with os.fdopen(fd,'wb') as w,open(src,'rb') as r:
  while True:
   b=r.read(65536)
   if not b:break
   w.write(b)
except:
 raise
PY
fi
[ "$(sha256sum "$D" | cut -d' ' -f1)" = "$PIN" ] || hold STAGED_HANDLER_HASH
python "$D" --session
)
