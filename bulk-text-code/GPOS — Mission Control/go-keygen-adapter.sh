#!/usr/bin/env bash
# GPOS Lil Baker v13 local-only candidate, invoked without arguments by an existing go dispatcher.
# This file is NOT the installed go command. No networking, permanent key, or APK operations.
set -u
umask 077

hold() { printf 'GPOS HOLD | %s\n' "$1" >&2; exit "${2:-78}"; }
[[ "$#" -eq 0 ]] || hold 'NO_ARGUMENTS_ALLOWED' 64
[[ -n "${GPOS_PINNED_RUNNER:-}" && -n "${GPOS_PINNED_SHA256:-}" ]] || hold 'TRUST_ROOT_MISSING'
[[ "$GPOS_PINNED_SHA256" =~ ^[0-9a-f]{64}$ ]] || hold 'PIN_INVALID'
runner=$GPOS_PINNED_RUNNER
[[ -f "$runner" && ! -L "$runner" && -r "$runner" ]] || hold 'RUNNER_UNAVAILABLE'
command -v sha256sum >/dev/null 2>&1 || hold 'HASH_UTILITY_UNAVAILABLE'
actual=$(sha256sum -- "$runner" | cut -d' ' -f1) || hold 'HASH_READ_FAILED'
[[ "$actual" == "$GPOS_PINNED_SHA256" ]] || hold 'PIN_MISMATCH'
receipt_dir=${GPOS_RECEIPT_DIR:-"${TMPDIR:-/tmp}/gpos-lilbaker-receipts"}
[[ ! -L "$receipt_dir" ]] || hold 'RECEIPT_DIR_SYMLINK' 73
mkdir -p -- "$receipt_dir" || hold 'RECEIPT_DIR_UNAVAILABLE' 73
chmod 700 -- "$receipt_dir" || hold 'RECEIPT_DIR_PERMISSION' 73
run_id=$(date -u +%Y%m%dT%H%M%SZ)-$$
receipt="$receipt_dir/$run_id.receipt"
# Capture neither stdout nor stderr, including potentially sensitive runner messages.
# Only a fixture synthetic runner is admitted by this locally supplied SHA.
bash "$runner" >/dev/null 2>&1
rc=$?
status=HOLD
failure=RUNNER_NONZERO
if [[ "$rc" -eq 0 ]]; then status=PASS; failure=NONE; fi
if ! ( set -C; {
    printf 'schema=gpos.lilbaker.go-adapter.receipt/2\n'
    printf 'run_id=%s\n' "$run_id"
    printf 'component=keygen\n'
    printf 'candidate_version=v13\n'
    printf 'source_sha256=%s\n' "$actual"
    printf 'runner_exit=%s\nstatus=%s\nfailure_class=%s\n' "$rc" "$status" "$failure"
    printf 'proof_scope=synthetic_runner_exit_only\n'
    printf 'delivery=local_only_unverified\n'
  } > "$receipt" ); then hold 'RECEIPT_WRITE_FAILED' 73; fi
chmod 600 -- "$receipt" || hold 'RECEIPT_PERMISSION' 73
printf 'GPOS %s | local candidate v13 | exit=%s | receipt saved\n' "$status" "$rc"
exit "$rc"
