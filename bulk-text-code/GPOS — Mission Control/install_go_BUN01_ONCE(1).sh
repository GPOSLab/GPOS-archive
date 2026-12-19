#!/data/data/com.termux/files/usr/bin/bash
# One-time replace of exact v11 diagnostic `go` with authenticated BUN01 build `go`.
# Preserves original as go.v11-lkg; fail closed on any version drift.
(
  set -euo pipefail
  umask 077
  old="$PREFIX/bin/go"
  backup="$PREFIX/bin/go.v11-lkg"
  expected_old='7486d5f72c0f9e5ea8913a1705e48081e703dcbb7aa1a612405b516ea7574f49'
  expected_new='b12d4c97d0882612b6233816255e8957ba9df53b91432b6c3ede7f99faa8ad5b'
  [ -f "$old" ] && [ ! -L "$old" ] || { echo 'GPOS_BUN01_SETUP=HOLD_MISSING_GO'; exit 41; }
  current="$(sha256sum "$old" | cut -d ' ' -f 1)"
  if [ "$current" = "$expected_new" ]; then echo 'GPOS_BUN01_SETUP=ALREADY_INSTALLED'; exit 0; fi
  [ "$current" = "$expected_old" ] || { echo 'GPOS_BUN01_SETUP=HOLD_EXISTING_GO_CHANGED'; exit 41; }
  if [ -e "$backup" ] || [ -L "$backup" ]; then
    [ -f "$backup" ] && [ ! -L "$backup" ] && [ "$(sha256sum "$backup" | cut -d ' ' -f 1)" = "$expected_old" ] || { echo 'GPOS_BUN01_SETUP=HOLD_EXISTING_BACKUP_DIFFERENT'; exit 41; }
  else
    cp -p "$old" "$backup"
    [ "$(sha256sum "$backup" | cut -d ' ' -f 1)" = "$expected_old" ] || { echo 'GPOS_BUN01_SETUP=HOLD_BACKUP_HASH'; exit 41; }
  fi
  stage="$(mktemp "$PREFIX/bin/.gpos-bun01-go-XXXXXXXX")"
  trap 'rm -f -- "$stage"' EXIT
  cat > "$stage" <<'GPOS_NEW_GO'
#!/data/data/com.termux/files/usr/bin/bash
# GPOS KeyGen BUN01 via EXISTING Lil Baker v12, no install/release or production signer.
set -euo pipefail
umask 077
[ "$#" -eq 0 ] || { echo 'GPOS_BUN01=HOLD_ARGS_FORBIDDEN'; exit 64; }
command -v curl >/dev/null && command -v sha256sum >/dev/null && command -v python3 >/dev/null || { echo 'GPOS_BUN01=HOLD_MISSING_EXISTING_TOOL'; exit 41; }
keyfile="$HOME/GPOS/Hands/s8.key"
[ -r "$keyfile" ] && [ ! -L "$keyfile" ] || { echo 'GPOS_BUN01=HOLD_NO_HANDS_KEY'; exit 41; }
key="$(cat "$keyfile")"
[[ "$key" =~ ^[A-Za-z0-9+/]{43}=$ ]] || { echo 'GPOS_BUN01=HOLD_INVALID_HANDS_KEY'; exit 41; }
tmp="$(mktemp "${TMPDIR:-$PREFIX/tmp}/gpos-bun01-XXXXXXXX")"
trap 'rm -f -- "$tmp"' EXIT
curl -fsS --max-time 40 -H 'x-gpos-hands-device: gpos-s8-pocketworkshop-20261023' -H "x-gpos-hands-key: $key" 'https://jovkiokgorpwfblcmyce.supabase.co/functions/v1/gpos-s8-keygen-lilbaker-v1/bun01-source' -o "$tmp" || { echo 'GPOS_BUN01=HOLD_AUTHENTICATED_DELIVERY'; exit 41; }
key=''
printf 'a06ac1425fde45fa4eb36fc7804791f1899c1fd4ceceba69ec92277e78513ca2  %s\n' "$tmp" | sha256sum -c --status || { echo 'GPOS_BUN01=HOLD_SOURCE_SHA256'; exit 41; }
echo 'GPOS_BUN01=RUNNING_PINNED_ANDROID9_TEST_BUILD'
python3 "$tmp" --bake-once
GPOS_NEW_GO
  [ "$(sha256sum "$stage" | cut -d ' ' -f 1)" = "$expected_new" ] || { echo 'GPOS_BUN01_SETUP=HOLD_STAGED_HASH'; exit 41; }
  chmod 700 "$stage"
  mv -f -- "$stage" "$old"
  echo 'GPOS_BUN01_SETUP=PASS; OLD_GO_BACKED_UP'
)
