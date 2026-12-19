#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
bash -n go go-keygen-adapter.sh
sandbox=$(mktemp -d)
trap 'rm -rf "$sandbox"' EXIT
mkdir -p "$sandbox/bin"
cp go "$sandbox/bin/go"
# Place adapter alongside stand-in go. We simulate the exact command "go", not "go ykg".
cp go-keygen-adapter.sh "$sandbox/bin/go-keygen-adapter.sh"
chmod 700 "$sandbox/bin/go"
printf '#!/usr/bin/env bash\nprintf "TOP_SECRET_STRING\\n"; exit 0\n' > "$sandbox/pass.sh"
printf '#!/usr/bin/env bash\necho TOP_SECRET_STRING >&2; exit 5\n' > "$sandbox/fail.sh"
pass_sha=$(sha256sum "$sandbox/pass.sh" | cut -d' ' -f1)
fail_sha=$(sha256sum "$sandbox/fail.sh" | cut -d' ' -f1)
export PATH="$sandbox/bin:$PATH"
checks=0
ok() { checks=$((checks+1)); printf 'PASS %02d: %s\n' "$checks" "$1"; }
GPOS_PINNED_RUNNER="$sandbox/pass.sh" GPOS_PINNED_SHA256="$pass_sha" GPOS_RECEIPT_DIR="$sandbox/receipts" go | grep -q 'GPOS PASS'; ok 'go alone succeeds on synthetic runner'
grep -q '^candidate_version=v13$' "$sandbox"/receipts/*.receipt && grep -q '^proof_scope=synthetic_runner_exit_only$' "$sandbox"/receipts/*.receipt; ok 'receipt labels scope and version honestly'
grep -q "^source_sha256=$pass_sha$" "$sandbox"/receipts/*.receipt; ok 'receipt records verified public hash'
[[ $(stat -c %a "$sandbox/receipts") == 700 && $(stat -c %a "$sandbox"/receipts/*.receipt) == 600 ]]; ok 'private local receipt file modes'
if GPOS_PINNED_RUNNER="$sandbox/pass.sh" GPOS_PINNED_SHA256="$pass_sha" go ykg >/dev/null 2>&1; then exit 1; fi; ok 'go ykg rejected'
if GPOS_PINNED_RUNNER="$sandbox/pass.sh" GPOS_PINNED_SHA256="$pass_sha" go abc >/dev/null 2>&1; then exit 1; fi; ok 'go extra arguments rejected'
if GPOS_PINNED_RUNNER="$sandbox/pass.sh" GPOS_PINNED_SHA256="$(printf '0%.0s' {1..64})" go >/dev/null 2>&1; then exit 1; fi; ok 'wrong hash stops execution'
if GPOS_PINNED_RUNNER="$sandbox/pass.sh" GPOS_PINNED_SHA256=invalid go >/dev/null 2>&1; then exit 1; fi; ok 'bad pin format rejected'
if go >/dev/null 2>&1; then exit 1; fi; ok 'missing trust root stops execution'
if GPOS_PINNED_RUNNER="$sandbox/missing" GPOS_PINNED_SHA256="$pass_sha" go >/dev/null 2>&1; then exit 1; fi; ok 'missing runner stops execution'
ln -s "$sandbox/pass.sh" "$sandbox/link.sh"
if GPOS_PINNED_RUNNER="$sandbox/link.sh" GPOS_PINNED_SHA256="$pass_sha" go >/dev/null 2>&1; then exit 1; fi; ok 'symlink runner rejected'
if GPOS_PINNED_RUNNER="$sandbox/fail.sh" GPOS_PINNED_SHA256="$fail_sha" GPOS_RECEIPT_DIR="$sandbox/receipts" go | grep -q 'GPOS HOLD'; then exit 1; else rc=$?; [[ $rc -eq 5 ]]; fi; ok 'nonzero runner remains failure'
grep -R -q '^failure_class=RUNNER_NONZERO$' "$sandbox/receipts"; ok 'failure receipt records class'
if grep -R -q 'TOP_SECRET_STRING' "$sandbox/receipts"; then exit 1; fi; ok 'secret-bearing stdout and stderr not retained'
ln -s "$sandbox/receipts" "$sandbox/link-receipts"
if GPOS_PINNED_RUNNER="$sandbox/pass.sh" GPOS_PINNED_SHA256="$pass_sha" GPOS_RECEIPT_DIR="$sandbox/link-receipts" go >/dev/null 2>&1; then exit 1; fi; ok 'receipt directory symlink rejected'
[[ $(find "$sandbox/receipts" -type f -name '*.receipt' | wc -l) -eq 2 ]]; ok 'only executed runner creates receipts'
printf 'RESULT: %s/%s local tests PASS; NOT a real Grandma/Termux deployment\n' "$checks" "$checks"
