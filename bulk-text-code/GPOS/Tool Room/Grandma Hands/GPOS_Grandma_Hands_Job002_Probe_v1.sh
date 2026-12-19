#!/data/data/com.termux/files/usr/bin/bash
# GPOS S8 Hands — Job002 two-read-only-job probe.
# Owner-approved bounded connection test. No install, no daemon, no boot hooks, no file cleanup.
set -euo pipefail
umask 077
BASE='https://jovkiokgorpwfblcmyce.supabase.co/functions/v1/gpos-s8-hands-v1'
KEYFILE="$HOME/GPOS/Hands/s8.key"
PIN='30193d979fb5de5ca3e337bbb1f2fc0f5a61a16a55a56979c6d4566143d26bc7'
if [[ ! -s "$KEYFILE" ]]; then echo 'JOB002_HOLD=EXISTING_S8_KEY_MISSING'; exit 20; fi
key_length="$(wc -c < "$KEYFILE")"
# Do not print key or its bytes. We accept an optional terminal LF but do not alter the key.
if [[ "$key_length" -ne 44 && "$key_length" -ne 45 ]]; then
  echo 'JOB002_HOLD=EXISTING_S8_KEY_LENGTH'; exit 21
fi
for tool in curl sha256sum bash mktemp; do
  command -v "$tool" >/dev/null || { echo "JOB002_HOLD=MISSING_TOOL:$tool"; exit 22; }
done
tmp="$(mktemp)" || { echo 'JOB002_HOLD=TEMP_FAILED'; exit 23; }
trap 'rm -f -- "$tmp"' EXIT
if ! curl --fail --silent --show-error --max-time 25 "$BASE/client" -o "$tmp"; then
  echo 'JOB002_HOLD=SOURCE_DOWNLOAD'; exit 24
fi
actual="$(sha256sum "$tmp")"; actual="${actual%% *}"
if [[ "$actual" != "$PIN" ]]; then
  echo 'JOB002_HOLD=SOURCE_SHA_MISMATCH'; exit 25
fi
if ! bash -n "$tmp"; then echo 'JOB002_HOLD=SOURCE_SYNTAX'; exit 26; fi
printf 'JOB002_SOURCE_VERIFIED\n'
# Three attempts allow two already-queued harmless PING jobs plus a NO_JOB confirmation.
# The original S8 client accepts ONLY PING/TOOLS; no custom shell/job payloads.
for turn in 1 2 3; do
  if ! bash "$tmp"; then echo "JOB002_HOLD=CLIENT_ERROR_AT_POLL_$turn"; exit 27; fi
done
printf 'JOB002_LOCAL_POLLS_COMPLETE=3\n'
# Remote PASS is established by independently reading actual cloud receipts, not this marker.
