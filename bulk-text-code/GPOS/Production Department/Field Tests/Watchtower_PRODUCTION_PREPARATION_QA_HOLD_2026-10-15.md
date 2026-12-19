# GPOS Watchtower production release preparation — QA checkpoint

Date: 2026-10-15
Status: **PRODUCTION INSTALL HOLD — READ-ONLY PREFLIGHT AVAILABLE**

## Mission and authority
User GO authorizes production release preparation after successful Windows TEMP sandbox E2E, not an unsupervised canonical installation. Target on Grandpa: `C:\GPOS\Projects\STANDALONE\Watchtower Observer`. Preserve installed v0.4.5, existing rollback registration and recordings. No PowerShell, RDC, admin, subscriptions, public repository, or canonical mutation.

## Grandpa evidence from Owner screenshots
- Native Windows inherited-handle fast-exit test: PASS.
- Native Windows temporary-folder binary installation + GUI launch + rollback: PASS.
- Native Windows temporary-folder UPGRADE button v0.4.6 -> v0.4.7, successful launch: PASS.
- Native Windows migration rollback to exact original v0.4.5 app and pinned updater: PASS.
- **These checks used test-only binaries in TEMP**, not the live canonical production path.

## Actual new preparation
- Candidate version: **v0.4.6**; deliberately not v0.4.7 (0.4.7 was only sandbox exercise).
- Repaired canonical v0.4.6 Windows app & helper built by applying only the proven inherited-handle code to the verified production v0.4.6 source.
- New updater uses inherited process handle; old OpenProcess-after-exit race removed. It is pinned by exact SHA-256 in the candidate app.
- Production destination remains fixed, no QA TEMP destination, no sandbox-window title.
- v0.4.5 pins its OLD updater SHA; it cannot safely install via v0.4.5 button until a separately qualified owner-approved production migration is performed. The test-only TEMP migrator is not a production migrator.
- A **separate read-only preflight ZIP** checks exact original v0.4.5 binaries, registration, adoption baseline/receipt and conflicting partial-state files. No writes, renames, process control, network or automatic repair.

## Executed isolated QA
- Go unit suites: 10/10 packages PASS (source patch).
- Go race suites: 10/10 PASS.
- Windows-targeted `go vet`: PASS (candidate + preflight).
- Native Win64 GUI PE32+ app & updater binaries: cross-compilation PASS; not executed here.
- Actual newly sealed candidate distribution ZIP: accepted by production `upgradekit.ReviewZip` starting from 0.4.5; v0.4.6 same-version rejected.
- Both ZIP archives: CRC + all SHA256 manifest members PASS.
- Source diff vs v0.4.6 baseline: exactly TWO existing files changed (`cmd/watchtower/main_windows.go` and `cmd/watchtower-installer/main_windows.go`), plus Windows regression test added.
- All seven recorder/core source groups byte-identical to baseline.
- Preflight no-write/no-process-launch source lint PASS.
- Native read-only preflight on Grandpa: **NOT YET RUN**.
- Actual production migration, canonical startup and rollback: **NOT YET RUN**.
- Publisher authenticity: **UNSIGNED / owner-independent hash approval required**.

## Exact hashes (SHA-256)
- Existing v0.4.5 application: `267629975b441ec42412d25f2c64a25aab0ef47a7cbf8e10b86ac16eac45ae9b`
- Existing v0.4.5 updater: `4a3f3d7f0edc7792f9ddae55f0fc0a54cd0cbea34a037c7418eea305531553ff`
- New candidate v0.4.6 app: `bdf5590d2f947718e638217ad05278a5eb7c38269d65fb35c95244d658f08a79`
- New candidate v0.4.6 updater: `8718ac8082c050255e2bfb58ab5438d1e046f066406f3fbfbd7bcd77174ab36d`
- New candidate distribution ZIP, **NOT FOR INSTALL**: `82c8283692da0b59ebbedb3ffd8153579f98e48ebdd5aae240ac295ade8236f2`
- Read-only preflight ZIP: `6bd54e7bf71859632767b2608e3dd6127362f4220a8797a4aa7bfdceb0a34744`

## Operational next action (Owner on Windows)
Download / Extract All the **read-only preflight ZIP** in an ordinary Downloads folder. Double-click `01_READ_ONLY_PREFLIGHT.cmd`. Capture PASS/HOLD screenshot and return to GPOS. Do not copy or select the candidate ZIP in the original v0.4.5 UPGRADE button; do not run a production migration until a separate tested and owner-confirmed handoff exists.

## Production chain — smallest technical slice
- Marge/Jenny: technical scope fixed v0.4.5 -> repaired v0.4.6, no recorder changes.
- Gertruda/Ray: recovered original v0.4.5 and v0.4.6 source, adoption spec and known SHA values.
- Jerry/NDT Guy: fast-exit failure and migration hazard, exact candidate source delta.
- Tom/Spike: keep production destination fixed, fail-closed, don't replace pinned helper silently; RELEASE HOLD.
- Dobby: Go compiles and tests.
- Karren: ZIP manifest and SHA reconciliation.
- Farnsworth/Homer: independent challenge separating previously tested sandbox workflow from untested canonical deployment.
- Marusya: archive this state in GPOS Production Department → Field Tests.
- BONE WATCH: A passing E2E sandbox is not proof of a production hash-pinned migration. Explicit production preflight and trust transition required.
