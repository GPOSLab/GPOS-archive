#!/data/data/com.termux/files/usr/bin/bash
# GPOS: patch existing permanent KeyGen 'go' to live v16 source pin, preserve v15 LKG.
# Does not sign, install, or create an Owner key. Fails closed on any unexpected launcher.
(
set -euo pipefail
umask 077
f="$PREFIX/bin/go"
b="$PREFIX/bin/go.v15-lkg"
old='1947dd313ad8efd3b7968cb4dbf22f616afbb1d79971add00a5cff5b188460e2'
new='ed84d251b90b7b4ac90b7e5056206d1e37f3afadf969fce90a2796fe37807ba6'
a='5229e2b13e4cd9192b61a7d31d7ac96a55ceb4dd8f08a29df6b26ac8ac26c2c2'
z='072b0cd0812cc93e241ad159b39ef51ef2dd476f7d3271358634ff1c30f65879'
[ -f "$f" ] && [ ! -L "$f" ] || { echo 'GPOS_GO=HOLD_UNEXPECTED_LAUNCHER'; exit 41; }
current="$(sha256sum "$f" | cut -d ' ' -f1)"
if [ "$current" = "$old" ]; then
    if [ -e "$b" ] || [ -L "$b" ]; then
        [ -f "$b" ] && [ ! -L "$b" ] && [ "$(sha256sum "$b" | cut -d ' ' -f1)" = "$old" ] || { echo 'GPOS_GO=HOLD_BACKUP_COLLISION'; exit 41; }
    else
        cp -p -- "$f" "$b"
        [ "$(sha256sum "$b" | cut -d ' ' -f1)" = "$old" ] || { echo 'GPOS_GO=HOLD_BACKUP_FAILED'; exit 41; }
    fi
    t="$(mktemp "$PREFIX/bin/.gpos-go-v16-XXXXXXXX")"
    trap 'rm -f -- "$t"' EXIT
    sed "s/$a/$z/" "$f" > "$t"
    [ "$(sha256sum "$t" | cut -d ' ' -f1)" = "$new" ] || { echo 'GPOS_GO=HOLD_PIN_HASH'; exit 41; }
    chmod 700 "$t"
    mv -f -- "$t" "$f"
    echo 'GPOS_GO=V16_PIN_READY_LKG_SAVED'
elif [ "$current" = "$new" ]; then
    echo 'GPOS_GO=V16_ALREADY_READY'
else
    echo 'GPOS_GO=HOLD_UNRECOGNIZED_VERSION'
    exit 41
fi
go
)
