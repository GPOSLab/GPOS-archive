#!/data/data/com.termux/files/usr/bin/bash
# GPOS S8 Hands v1: one bounded, owner-invoked read-only action. No daemon, no arbitrary shell.
set -euo pipefail
umask 077
BASE='https://jovkiokgorpwfblcmyce.supabase.co/functions/v1/gpos-s8-hands-v1'
DEVICE='gpos-s8-pocketworkshop-20261023'
KEYFILE="$HOME/GPOS/Hands/s8.key"
if [ ! -s "$KEYFILE" ]; then echo 'HOLD: S8 key missing'; exit 20; fi
KEY="$(cat "$KEYFILE")"
if [ "${#KEY}" -ne 44 ]; then echo 'HOLD: S8 key invalid length'; exit 21; fi
COMMAND="$(curl --fail --silent --show-error --max-time 20 -X POST "$BASE/poll" -H "x-gpos-hands-device: $DEVICE" -H "x-gpos-hands-key: $KEY")"
if [ -z "$COMMAND" ]; then echo 'S8_HANDS_CONNECTED: NO_JOB'; exit 0; fi
ID="${COMMAND%%|*}"
ACTION="${COMMAND#*|}"
if ! [[ "$ID" =~ ^[0-9a-fA-F-]{36}$ ]]; then echo 'HOLD: invalid job ID'; exit 22; fi
CODE=0
case "$ACTION" in
  PING) RESULT="S8_HANDS_PING_OK arch=$(uname -m) sdk=$(getprop ro.build.version.sdk)" ;;
  TOOLS) RESULT="$(java -version 2>&1; javac -version 2>&1; aapt2 version 2>&1; d8 --version 2>&1; apksigner version 2>&1)" || CODE=1 ;;
  *) echo 'HOLD: unapproved action'; exit 23 ;;
esac
printf '%s' "$RESULT" | jq -Rs --arg id "$ID" --argjson code "$CODE" '{id:$id,exit_code:$code,result:.}' | \
  curl --fail --silent --show-error --max-time 20 -X POST "$BASE/receipt" \
  -H 'content-type: application/json' -H "x-gpos-hands-device: $DEVICE" \
  -H "x-gpos-hands-key: $KEY" --data-binary @-
echo "S8_HANDS_RECEIPT_SENT action=$ACTION"
