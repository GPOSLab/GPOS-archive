# GPOS Watchtower — one-time verified legacy adoption
**Date:** 2026-10-13 | **Target:** Windows 10 x64 / Grandpa
**Owner authority:** GO after actual installed v0.4.5 SHA-256 proof
**Status:** RESTRICTED WINDOWS FLIGHT TEST — INSTALLATION ADOPTION HOLD until real Grandpa result

## Exact known inputs
Active file: `C:\GPOS\Projects\STANDALONE\Watchtower Observer\WATCHTOWER.exe`
Active SHA-256 (verified with CMD/CertUtil by Owner): `267629975b441ec42412d25f2c64a25aab0ef47a7cbf8e10b86ac16eac45ae9b`
Upgrader SHA-256 (pinned in v0.4.5): `4a3f3d7f0edc7792f9ddae55f0fc0a54cd0cbea34a037c7418eea305531553ff`
Original release ZIP SHA-256: `c9da24c66fa3e914104c8acc113faadf77ea8ad048865f6ae854653100a4dcc4`

## Scope
New **one-time adoption helper**; NOT a new Watchtower v0.4.6 app build.
Does not replace or touch the active `WATCHTOWER.exe`.
Checks fixed canonical root, source/active updater hashes, absence of installed.json, non-overwrite rollback/receipt slots and unresolved pending/failed exe; Owner confirmation required.
Writes after rechecking: independent baseline copy, optionally original pinned updater if missing, pre-registration receipt, then installed.json through exclusive create/readback. Unknown updater, backup collisions, existing metadata, tampering or redirected dirs HOLD. No automatic upgrade, no network, no admin, no PowerShell.

## Checks performed in isolated Linux build environment
- Original v0.4.5 source archive compared to preserved source: no original `.go` or `go.mod` changed.
- `go test ./... -count=1`: PASS, all 11 internal packages.
- `go test -race ./... -count=1`: PASS, all 11 internal packages.
- `GOOS=windows GOARCH=amd64 go vet ./...`: PASS.
- `GOOS=windows GOARCH=amd64 go build ... -H=windowsgui`: PASS, new adoption binary is PE32+ x64 GUI.
- Additional new hermetic tests: registration, add-only backup and updater, SHA mismatch, existing registration, occupied rollback, unexpected/symlink updater, pending output, read-only preflight.
- Dirty Thirteen structural/provenance audit: 13/13 PASS after repairing an overly broad string matcher in the audit (not product code).
- Original updater matched exact pinned digest.

## HOLD/limitations
- Not executed on Grandpa yet. Startup and GUI approval/protected file writes are not native-Windows proven.
- The pre-existing canonical root might have unknown files, installed.json, helper, or rollback entries. The helper must HOLD rather than overwrite or clean these.
- An interrupted adoption may leave additive backup/receipt artifacts but no registration. DO NOT manually delete; reconcile HOLD.
- App publisher signing is not established by package-internal hashes; use the trusted independent release receipt.
- Actual future upgrades and rollback on Windows remain separate acceptance gates; this only registers the known current version.

**Next:** Close Watchtower, extract ZIP outside project folder, run `WATCHTOWER-ADOPT.exe`, confirm exact destination and hashes, inspect resulting dialog. No manual file moves or deletes.
**Spike:** RESTRICTED FLIGHT TEST; release/installer not yet qualified.
