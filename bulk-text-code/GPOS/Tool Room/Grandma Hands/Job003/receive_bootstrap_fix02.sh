(
set -euo pipefail
umask 077
H="$HOME/GPOS/Hands"; D="$H/receive_only_fix02.py"
P='/hands-s9/inbox/v01/receive_only_fix02.py'
PIN='c8916c76ea3e1fd4d89e555d4b99df9eb42312b2a8b1d0777523531abe4ff5bb'
[ -d "$HOME/GPOS" ] && [ ! -L "$HOME/GPOS" ] && [ -d "$H" ] && [ ! -L "$H" ] || exit 45
[ -f "$H/s9-core.key" ] && [ ! -L "$H/s9-core.key" ] || exit 45
case "$(stat -c %a "$H/s9-core.key")" in 400|600) ;; *) exit 45;; esac
[ -f "$H/s9-core.pub.der" ] && [ ! -L "$H/s9-core.pub.der" ] || exit 45
[ "$(sha256sum "$H/s9-core.pub.der" | cut -d' ' -f1)" = 'd881358430718cbea4afcb19d4c182854f5062d96d07677a85116999df01aa8e' ]
if [ ! -e "$D" ] && [ ! -L "$D" ]; then
 F="$(mktemp "$H/.receive-stage.XXXXXXXX")"; trap 'rm -f -- "$F"' EXIT
 T="$(date +%s%3N)"; N="$(openssl rand -hex 16)"
 S="$(printf 'GET\n%s\n%s\n%s\n%s' "$P" "$T" "$N" e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 | openssl dgst -sha256 -sign "$H/s9-core.key" | openssl base64 -A)"
 curl --noproxy '*' --proto '=https' -fsS --max-time 25 --max-filesize 4451 -H 'x-core-device: core-d881358430718cbea4afcb19' -H "x-core-ts: $T" -H "x-core-nonce: $N" -H "x-core-signature: $S" -o "$F" "https://jovkiokgorpwfblcmyce.supabase.co/functions/v1/gpos-core$P"
 [ "$(wc -c < "$F")" -eq 4451 ] && [ "$(sha256sum "$F" | cut -d' ' -f1)" = "$PIN" ] || exit 45
 (set -C; cat -- "$F" > "$D")
fi
[ -f "$D" ] && [ ! -L "$D" ] && [ "$(sha256sum "$D" | cut -d' ' -f1)" = "$PIN" ] || exit 45
python3 "$D" --receive-one
)
