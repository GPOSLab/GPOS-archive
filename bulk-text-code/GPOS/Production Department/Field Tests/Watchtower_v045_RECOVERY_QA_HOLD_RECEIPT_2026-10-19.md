# GPOS Watchtower v0.4.5 — recovery rehearsal QA receipt
Date: 2026-10-19
Status: RESTRICTED Windows recovery rehearsal. RELEASE HOLD for any actual recovery/upgrade.

Owner explicitly authorized preparation and independent testing *before* Grandpa production modifications.

## Evidence and provenance
- Owner CMD screenshot: `ORIGINAL_V045.exe` exact pinned `267629975b441ec42412d25f2c64a25aab0ef47a7cbf8e10b86ac16eac45ae9b`.
- Owner CMD screenshot: `ORIGINAL_UPDATER_V045.exe` exact pinned `4a3f3d7f0edc7792f9ddae55f0fc0a54cd0cbea34a037c7418eea305531553ff`.
- Both bytes recovered from GPOS preserved v0.4.6→v0.4.7 sandbox archive, independently hashed identical. No guessed or recreated binaries.
- Original Watchtower v0.4.5 adoption source archive preserved byte-for-byte; recovery module and test-only command are newly added. Original `internal/adoption` logic reused, no recorder changes.

## Executed offline
- `GPOS_RECOVERY_ORIG_DIR` pointing to genuine two EXEs, `go test ./... -count=1`: PASS, 12 package suites.
- `go test -race ./... -count=1`: PASS, 12 package suites.
- `GOOS=windows GOARCH=amd64 go vet ./...`: PASS.
- Windows amd64 native test-only console EXE built, PE32+ verified.
- Source/archive independent audit: 14/14 PASS; includes source byte identity, read-only production check, unique TEMP rehearsal, no-overwrite logic, collision and tamper tests, no production mutations in CMD runner.
- ZIP archive has unique enclosing folder plus inner `originals` folder: it cannot unpack directly onto canonical WATCHTOWER.exe / WATCHTOWER-UPDATER.exe / installed.json filenames.
- ZIP member digests independently read back; 7/7 files match manifest. ZIP SHA-256: `eab9035d5a69d461e0c4143576a8dd471ae3812558f0434ec5fa057f6f82a358`.

## Pending native Windows
- RUN_RECOVERY_REHEARSAL.cmd on Grandpa, real Windows temp-only additive transaction and read-only canonical preflight.
- No actual Grandpa production recovery attempted, installed app is not restored by this test.
- Future separately owner-authorized recovery executable must bind canonical root and show explicit owner approval before additive commit. No live installer or upgrade included in this package.

## Guardrails
- No Delete, Rename, overwrite, or file copy in `C:\GPOS` is performed by this test-only executable.
- Never removes existing sandbox test artifacts, user recordings, registration, or backups.
- Rehearsal creates and removes only the new unique TEMP folder it owns.
- Unexpected existing files in reserved destination slots, mismatched SHA, or symlinked installation paths => HOLD.
- No network, admin, PowerShell, RDC or external payment.
- Publisher signature is unverified; local restricted QA only.

Marusya checkpoint: pinned originals verified; generic recovery simulation and source QA PASS; real Windows recovery rehearsal and canonical apply remain HOLD. Bone Watch: additive idempotency checks avoid converting a previously failed installation into an automatic overwrite.
