(
set -euo pipefail
umask 077
g="$PREFIX/bin/go"; b="$PREFIX/bin/go.v14-lkg"
old='249e9341edda70720733bc3895e46ed79ae057e3456fc30236078b953cf2e28d'
new='1947dd313ad8efd3b7968cb4dbf22f616afbb1d79971add00a5cff5b188460e2'
a='6bbc310d403115de7181ea59997ccf38927229ed26c906e249984d88e42315b5'
c='5229e2b13e4cd9192b61a7d31d7ac96a55ceb4dd8f08a29df6b26ac8ac26c2c2'
[ -f "$g" ] && [ ! -L "$g" ] || { echo 'GPOS_GO=HOLD_UNEXPECTED_LAUNCHER'; exit 41; }
state=$(sha256sum "$g" | cut -d ' ' -f1)
if [ "$state" = "$old" ]; then
  if [ -e "$b" ] || [ -L "$b" ]; then
    [ -f "$b" ] && [ ! -L "$b" ] && [ "$(sha256sum "$b" | cut -d ' ' -f1)" = "$old" ] || { echo 'GPOS_GO=HOLD_BACKUP_CONFLICT'; exit 41; }
  else
    cp -p "$g" "$b"
    [ "$(sha256sum "$b" | cut -d ' ' -f1)" = "$old" ] || { echo 'GPOS_GO=HOLD_BACKUP_VERIFICATION'; exit 41; }
  fi
  t=$(mktemp "$PREFIX/bin/.gpos-go-repair-XXXXXXXX"); trap 'rm -f "$t"' EXIT
  sed "s/$a/$c/" "$g" > "$t"
  [ "$(sha256sum "$t" | cut -d ' ' -f1)" = "$new" ] || { echo 'GPOS_GO=HOLD_REPAIR_SHA256'; exit 41; }
  chmod 700 "$t"; mv -f "$t" "$g"
  echo 'GPOS_GO=PIN_REPAIRED_AND_BACKED_UP'
elif [ "$state" = "$new" ]; then
  echo 'GPOS_GO=ALREADY_PIN_REPAIRED'
else
  echo 'GPOS_GO=HOLD_UNKNOWN_EXISTING_VERSION'; exit 41
fi
# One native build of the SAME permanent app, not a disposable product.
go
)
