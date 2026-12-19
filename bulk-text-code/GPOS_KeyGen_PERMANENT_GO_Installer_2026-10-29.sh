#!/data/data/com.termux/files/usr/bin/bash
# Owner-authorized one-time installation of the existing GPOS `go` permanent build dispatcher.
# Preserves the last-known-good go as $PREFIX/bin/go.v11-lkg; never runs BUN01.
set -euo pipefail
umask 077
old="$PREFIX/bin/go"
backup="$PREFIX/bin/go.v11-lkg"
oldpin='7486d5f72c0f9e5ea8913a1705e48081e703dcbb7aa1a612405b516ea7574f49'
newpin='249e9341edda70720733bc3895e46ed79ae057e3456fc30236078b953cf2e28d'
sourcepin='6bbc310d403115de7181ea59997ccf38927229ed26c906e249984d88e42315b5'
[ -f "$old" ] && [ ! -L "$old" ] || { echo 'GPOS_GO_INSTALL=HOLD_EXISTING_GO_NOT_SAFE'; exit 41; }
observed="$(sha256sum "$old" | cut -d ' ' -f1)"
if [ "$observed" = "$newpin" ]; then
  echo 'GPOS_GO_INSTALL=ALREADY_READY'
elif [ "$observed" = "$oldpin" ]; then
  if [ -e "$backup" ] || [ -L "$backup" ]; then
    [ -f "$backup" ] && [ ! -L "$backup" ] && [ "$(sha256sum "$backup" | cut -d ' ' -f1)" = "$oldpin" ] || { echo 'GPOS_GO_INSTALL=HOLD_LKG_BACKUP_COLLISION'; exit 41; }
  else
    cp -p -- "$old" "$backup"
    [ "$(sha256sum "$backup" | cut -d ' ' -f1)" = "$oldpin" ] || { echo 'GPOS_GO_INSTALL=HOLD_BACKUP_NOT_VALID'; exit 41; }
  fi
  # Fetch the expected byte-pinned NEW dispatcher from the SAME authenticated bakery.
  keyfile="$HOME/GPOS/Hands/s8.key"
  [ -r "$keyfile" ] && [ ! -L "$keyfile" ] || { echo 'GPOS_GO_INSTALL=HOLD_MISSING_HANDS_KEY'; exit 41; }
  key="$(cat "$keyfile")"
  [[ "$key" =~ ^[A-Za-z0-9+/]{43}=$ ]] || exit 41
  stage="$(mktemp "$PREFIX/bin/.gpos-go-permanent-XXXXXXXX")"
  trap 'rm -f -- "$stage"' EXIT
  curl -fsS --max-time 50 \
    -H 'x-gpos-hands-device: gpos-s8-pocketworkshop-20261023' \
    -H "x-gpos-hands-key: $key" \
    'https://jovkiokgorpwfblcmyce.supabase.co/functions/v1/gpos-s8-keygen-lilbaker-v1/permanent-go' \
    -o "$stage" || { echo 'GPOS_GO_INSTALL=HOLD_DELIVERY'; exit 41; }
  key=''
  [ "$(sha256sum "$stage" | cut -d ' ' -f1)" = "$newpin" ] || { echo 'GPOS_GO_INSTALL=HOLD_DISPATCHER_HASH'; exit 41; }
  chmod 700 "$stage"
  mv -f -- "$stage" "$old"
  echo 'GPOS_GO_INSTALL=PASS; LAST_KNOWN_GO_PRESERVED'
else
  echo 'GPOS_GO_INSTALL=HOLD_EXISTING_GO_CHANGED; NO_OVERWRITE'
  exit 41
fi
# `go` performs only source fetch + unsigned build. No signer/credentials installed.
"$old"
