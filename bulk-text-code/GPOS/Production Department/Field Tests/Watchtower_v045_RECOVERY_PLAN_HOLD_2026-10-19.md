# GPOS Watchtower v0.4.5 — controlled recovery plan (HOLD)
Date: 2026-10-19
Status: Native Windows recovery rehearsal pending. No live recovery authorized by this test package.

## Ground truth
- Owner's real Windows CMD proved `C:\GPOS\Projects\STANDALONE\Watchtower Observer\ORIGINAL_V045.exe` SHA-256 `267629975b441ec42412d25f2c64a25aab0ef47a7cbf8e10b86ac16eac45ae9b`.
- Owner proved `ORIGINAL_UPDATER_V045.exe` SHA-256 `4a3f3d7f0edc7792f9ddae55f0fc0a54cd0cbea34a037c7418eea305531553ff`.
- The original `WATCHTOWER.exe` and `installed.json` at the canonical root were missing in the last observed preflight. Root contains E2E test artifacts; preserve them.
- Adoption helper source requires the exact installed `WATCHTOWER.exe` to be present before registration.

## Test-only qualification
- Two original binaries independently retrieved from preserved GPOS E2E package; hashes match Owner evidence.
- Generic additive recovery package `internal/recovery` uses original tested `internal/adoption` logic, adds exclusive placement for missing executable.
- Tests use authentic source binaries, not synthetic hash lookalikes.
- Native Windows tester uses unique Windows TEMP directory for its transaction, checks actual resulting EXE/updater/baseline/metadata, ensures no unrelated files changed, and rejects a repeated invocation.
- Native Windows tester checks canonical root and original local source files READ-ONLY (never commits to production).
- GO test/race, cross-target vet and Windows compilation pass; native Windows tester NOT YET RUN by Owner.

## Recovery apply gate (future, separately authorized)
1. Verify the native Windows recovery rehearsal result includes `SANDBOX PASS` and `PRODUCTION READ-ONLY READY`.
2. Preserve a manifest/inventory of preexisting unrelated files, registration and rollback state; if collision or state drift, HOLD.
3. Confirm Watchtower is closed. Require explicit Owner confirmation of exact target and pinned original file hashes.
4. Only then use separately qualified additive recovery: exclusive, never-overwriting `WATCHTOWER.exe`, backup + verified updater + `installed.json` and receipt. No deletion or rename of pre-existing files. On any partial failure, HOLD with evidence; do not automatically retry or clean up.
5. Verify original EXE/updater/baseline hashes and registration readback on Grandpa, then launch original v0.4.5 and inspect status. No v0.4.6 update until a distinct release gate is passed.

No PowerShell, no automatic repair, no network, no admin, no RDC, no signature claim.
