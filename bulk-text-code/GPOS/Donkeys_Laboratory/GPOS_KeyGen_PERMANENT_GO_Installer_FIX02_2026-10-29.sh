#!/data/data/com.termux/files/usr/bin/bash
# Owner-authorized one-time installation of the existing GPOS `go` permanent build dispatcher.
# Preserves existing v11/v14 go baselines with separate pinned backups; never runs BUN01.
set -euo pipefail
umask 077
old="$PREFIX/bin/go"
backup="$PREFIX/bin/go.v11-lkg"
oldpin='7486d5f72c0f9e5ea8913a1705e48081e703dcbb7aa1a612405b516ea7574f49'
oldpermanentpin='249e9341edda70720733bc3895e46ed79ae057e3456fc30236078b953cf2e28d'
newpin='1947dd313ad8efd3b7968cb4dbf22f616afbb1d79971add00a5cff5b188460e2'
sourcepin='5229e2b13e4cd9192b61a7d31d7ac96a55ceb4dd8f08a29df6b26ac8ac26c2c2'
[ -f "$old" ] && [ ! -L "$old" ] || { echo 'GPOS_GO_INSTALL=HOLD_EXISTING_GO_NOT_SAFE'; exit 41; }
observed="$(sha256sum "$old" | cut -d ' ' -f1)"
if [ "$observed" = "$newpin" ]; then
  echo 'GPOS_GO_INSTALL=ALREADY_READY'
elif [ "$observed" = "$oldpin" ] || [ "$observed" = "$oldpermanentpin" ]; then
  if [ "$observed" = "$oldpin" ]; then
    backup="$PREFIX/bin/go.v11-lkg"
    backup_pin="$oldpin"
  else
    backup="$PREFIX/bin/go.v14-lkg"
    backup_pin="$oldpermanentpin"
    legacy="$PREFIX/bin/go.v11-lkg"
    if [ -e "$legacy" ] || [ -L "$legacy" ]; then
      [ -f "$legacy" ] && [ ! -L "$legacy" ] && [ "$(sha256sum "$legacy" | cut -d ' ' -f1)" = "$oldpin" ] || { echo 'GPOS_GO_INSTALL=HOLD_LKG_BACKUP_COLLISION'; exit 41; }
    fi
  fi
  if [ -e "$backup" ] || [ -L "$backup" ]; then
    [ -f "$backup" ] && [ ! -L "$backup" ] && [ "$(sha256sum "$backup" | cut -d ' ' -f1)" = "$backup_pin" ] || { echo 'GPOS_GO_INSTALL=HOLD_PREVIOUS_GO_BACKUP_COLLISION'; exit 41; }
  else
    cp -p -- "$old" "$backup"
    [ "$(sha256sum "$backup" | cut -d ' ' -f1)" = "$backup_pin" ] || { echo 'GPOS_GO_INSTALL=HOLD_BACKUP_NOT_VALID'; exit 41; }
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
