(
set -euo pipefail
H="$HOME/GPOS/Hands"; P='/hands-s9/ppf/v01/stage_s9_ppf_v01.sh'
F="$(mktemp "$H/.ppf-stage.XXXXXXXX")"; trap 'rm -f "$F"' EXIT
T="$(date +%s%3N)"; N="$(openssl rand -hex 16)"
S="$(printf 'GET\n%s\n%s\n%s\n%s' "$P" "$T" "$N" e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 | openssl dgst -sha256 -sign "$H/s9-core.key" | openssl base64 -A)"
curl -fsS --max-time 25 -H 'x-core-device: core-d881358430718cbea4afcb19' -H "x-core-ts: $T" -H "x-core-nonce: $N" -H "x-core-signature: $S" -o "$F" "https://jovkiokgorpwfblcmyce.supabase.co/functions/v1/gpos-core$P"
[ "$(sha256sum "$F" | cut -d' ' -f1)" = '4dd80ddb64354d15c5c7e02466d02eea5f85504109a0d629bbd9148100aa22cd' ] || { echo S9_PPF_HOLD_BOOTSTRAP_HASH; exit 1; }
bash "$F"
)
