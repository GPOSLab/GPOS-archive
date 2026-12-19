# GPOS Watchtower — Homer Windows Handoff QA / HOLD
Date: 2026-10-14
Classification: SOURCE-ONLY, unreleased QA candidate. NOT installable, NOT qualified.

## Owner scope
Repair the failing v0.4.5 → v0.4.6 Windows updater handoff after `cannot open parent for exit wait: The parameter is incorrect`. User requests TASTE THE BATCH before any final EXE handoff. No RDC, no PowerShell, no new charges, preserve Grandpa.

## Source provenance
The candidate was copied from `/mnt/data/GPOS_WATCHTOWER_v0.4.6_SOURCE_AND_QA.zip`. Original saved unchanged in GPOS Library. Only these source files changed:
- `cmd/watchtower/main_windows.go`: DuplicateHandle of current process (inheritable), pass via SysProcAttr.AdditionalInheritedHandles and bounded CLI argument.
- `cmd/watchtower-installer/main_windows.go`: wait on inherited process handle, verify GetProcessId matches expected original PID, reject timeout and invalid handles; NO late OpenProcess.
- New `cmd/watchtower-installer/handoff_windows_test.go`: native Windows child-process inherited handle tests including fast exit and mismatched PID.

All capture engine modules `internal/capturelog`, `internal/focusguard`, `internal/frameclock`, `internal/mediacore`, `internal/mjpegavi`, `internal/raster`, `internal/storage` compared byte-for-byte with source baseline: unchanged.

## Executed tests (isolated Linux)
- `go test ./... -count=1`: PASS, ten existing package suites.
- `go test -race ./... -count=1`: PASS, ten existing package suites.
- `GOOS=windows GOARCH=amd64 go vet ./...`: PASS.
- Windows-targeted Win64 builds of GUI app and updater: PASS (PE compilation only, binaries not released).
- `GOOS=windows GOARCH=amd64 go test -c ... ./cmd/watchtower-installer`: PASS compile. **NOT executed on native Windows**.

## Hard HOLD / missing Homer tasting
1. Native Windows test of inherited process handle when parent exits early, invalid/mismatched handle and delayed exit.
2. Real process coordination during GUI shutdown; no actual Windows evidence available here.
3. Real isolated Windows installer upgrade, startup receipt, rollback after forced failure, preservation of working files.
4. v0.4.5 pins old updater SHA-256, so installing a corrected updater requires separately approved, verified migration path. Do not silently replace it.
5. Actual user Windows Grandpa installation must not be used as the first tester of this unqualified patch.
6. No authorized native Windows runner or dedicated Watchtower private CI repository currently identified. Connected GitHub repositories are unrelated private projects; no remote changes were made.

## Owner-visible truth
Working Grandpa Watchtower v0.4.5 is unchanged by this session. No executable was supplied or claimed ready. Spike/Homer: HOLD.
