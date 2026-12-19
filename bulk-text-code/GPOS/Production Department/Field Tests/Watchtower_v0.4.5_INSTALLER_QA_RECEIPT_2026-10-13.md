# GPOS Watchtower v0.4.5 — Owner-Confirmed Local Installer / Rollback Flight-Test Receipt

Date: 2026-10-13
Authority: Owner authorized completing the actual in-application UPGRADE workflow and specified the canonical project destination.

## Pinned destinations
- Program: `C:\GPOS\Projects\STANDALONE\Watchtower Observer\WATCHTOWER.exe`
- Local updater: `C:\GPOS\Projects\STANDALONE\Watchtower Observer\WATCHTOWER-UPDATER.exe`
- Rollback: `C:\GPOS\Projects\STANDALONE\Watchtower Observer\Rollback\`
- Startup/install receipts: `C:\GPOS\Projects\STANDALONE\Watchtower Observer\UpgradeWork\`
- Existing gameplay recordings remain under `C:\GPOS\Tests\Watchtower Observer\Sessions\`.

## Workflow
- The existing v0.4.3 and v0.4.4 binaries remain unchanged, so a one-time first installation of v0.4.5 must occur from its extracted ZIP.
- `WATCHTOWER-UPDATER.exe` (double-click from extracted ZIP) checks `gpos-update.json` and the adjacent `WATCHTOWER.exe`, checks SHA-256 and product/version, confirms no unknown target executable/metadata exists, asks Owner to compare an independently approved hash and confirm, installs only to the canonical GPOS project folder, launches and requires a startup receipt. A failed initial launch leaves a failed artifact rather than calling it installed.
- Future versions: launch installed Watchtower, press UPGRADE, choose a newer valid release ZIP, compare the package hash to the independent release receipt, approve, then the bounded updater waits for Watchtower to exit, verifies again, copies candidate, preserves the known previous version and metadata, launches the new one and rolls back after a missing startup receipt.
- No internet, remote desktop, admin, PowerShell or unattended installation, no changes to Diablo or RGC, and no recording deletion.

## Verified OFFLINE
- Go ordinary tests: PASS in all 10 internal packages.
- Go race tests: PASS in all 10 internal packages.
- Win64 target: `go build` PASS for both `WATCHTOWER.exe` and `WATCHTOWER-UPDATER.exe` (PE32+ x86-64 GUI).
- `GOOS=windows GOARCH=amd64 go vet ./...`: PASS.
- Source/structural Dirty Thirteen: 13/13 PASS after repairing one comment-matching false positive in the checker.
- One-package ZIP internal integrity: PASS (6 declared files + manifest), actual package read and hashes verified.
- Actual package upgrade verifier acceptance v0.4.4 -> v0.4.5, same-version rejection and non-overwrite staging in isolated tests: PASS.
- Upgrade/rollback pure-file tests: initial install, existing backup collision, upgrade and rollback success in disposable test directory.
- Existing v0.4.4 capturePixels code remains byte-identical; frameclock, MJPEG writer, focusguard, storage, session logger unchanged.

## Unverified / HOLD
- The Windows installer helper has NOT executed on Grandpa yet; true process exit wait, Windows file rename semantics, startup handshake, after-failure rollback and active-video regression are NOT native-Windows-proven.
- Upgrades are authenticated through explicit Owner comparison to an independently approved SHA, NOT signed publisher identity. Package-internal hashes alone are not source authentication.
- The helper refuses to overwrite an unknown or unregistered existing Watchtower exe. It may report HOLD if canonical folder has a pre-existing unregistered `WATCHTOWER.exe`; do not bypass this.
- A successful startup receipt proves launch readiness, not full functional correctness. Re-test Diablo capture and settings separately.

## Fingerprints
- Package: `c9da24c66fa3e914104c8acc113faadf77ea8ad048865f6ae854653100a4dcc4` (SHA-256).
- App EXE: `267629975b441ec42412d25f2c64a25aab0ef47a7cbf8e10b86ac16eac45ae9b` (SHA-256).
- Installer helper EXE: `4a3f3d7f0edc7792f9ddae55f0fc0a54cd0cbea34a037c7418eea305531553ff` (SHA-256).

## Independent acceptance still needed
1. Before executing, read-only inventory of the Owner's canonical destination; if an unknown existing exe exists, STOP.
2. One-time setup into canonical folder, verify startup, hash and version on actual Windows.
3. Separately produce a qualified newer release, test UPGRADE from the canonical installed app to that version, confirm backup metadata and launched new version.
4. Deliberately induce a bounded bad startup candidate in isolated Windows test lane and prove rollback; do not risk the live production installation.
5. Repeat a bounded Diablo recording/STOP to confirm preservation.

Spike: RESTRICTED WINDOWS FLIGHT TEST — RELEASE HOLD on native process/install/rollback evidence.
