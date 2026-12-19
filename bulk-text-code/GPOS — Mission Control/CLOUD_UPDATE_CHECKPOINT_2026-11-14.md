# GPOS / WIN KEYGEN — Cloud update lane, NO OWNER ZIP DOWNLOADS

Date: 2026-11-14 (Toronto). Existing GPOS Mission Control / WIN KEYGEN and PIT STOP homes remain authoritative. This is a **local candidate checkpoint**, not automatic writeback to the external CURRENT home.

## Owner intent / My English
The Owner no longer wants to download and manually extract a growing pile of ZIP builds. WIN KEYGEN should check our existing GPOS cloud, authenticate the next release, download its payload silently into an app-managed staging directory, obtain one explicit Owner YES for install, restart, retain one rollback copy, then clean disposable staging. Use the proven PIT STOP cloud signed-feed machinery and WIN KEYGEN signed restart/rollback; no replacement factory or separate updater authority.

## What is actually created now
- Source `work/source/internal/cloudfeed/feed.go`: exact WIN KEYGEN LAB03 endpoint and product/channel pin, Ed25519 signed catalog verification using caller-supplied locally verified public key, semantic version selection, exact package URL pin, 50MB cap, streaming SHA-256/size check, non-Desktop temp staging, damaged download cleanup, and read-only ZIP safety verification through existing `upgrade.Review`.
- Source `work/source/internal/cloudfeed/feed_test.go`: 8 test groups for valid feed/stage, wrong key, other product/channel, tampering, corrupt download cleanup, unsafe URL/downgrade, redirect, and verified archive contract.
- Source `work/source/cmd/keygen/main_windows.go`: candidate-added **CHECK CLOUD (READ ONLY)** button, asynchronous fetch with UI heartbeat remaining active, no cloud installation permitted. This is not the already-installed v0.2, and has not been field tested.
- `work/edge/index.ts`: new additive read-only WIN KEYGEN lab03 Edge gateway **NOT DEPLOYED**; private Storage `gpos-updates/windows/winkeygen/lab03`, signed catalog & release ZIP served only after independent verification. Requires server env with public verification key, no private signer.
- Compiled one direct file `WIN_KEYGEN_CLOUD_LAB03_READ_ONLY_CANDIDATE.exe` **NOT SIGNED OR FIELD QUALIFIED**, to be retained as engineering evidence rather than downloaded by Owner now. No new ZIP output created.

## Verified local results
- 🟢 `go test ./...` passed for cloudfeed, selfproof, upgrade on Linux host; cloudfeed `go test -race` passed.
- 🟢 `GOOS=windows GOARCH=amd64 go vet ./...` passed.
- 🟢 Win64 GUI candidate cross-compiled (PE32+ AMD64); not run on Grandpa.
- 🟢 Edge TypeScript syntax transpilation passed; Deno runtime and live Supabase integration NOT tested.
- 🟢 `custody_windows.go`, `selfproof/proof.go`, `upgrade/upgrade.go`, `cmd/selfhelper/main_windows.go` byte-identical to UI PASS02 original source.
- 🔴 No WIN KEYGEN cloud function published, no signed cloud release, no true cloud update yet.
- 🟣 Field-proven disposable v0.2 on Grandpa unchanged. No remote deployment, installation, signer creation or overwrite.

## Critical technical boundaries
1. The existing field-proven v0.2 has no cloud-feed code. It needs **one explicitly approved cloud-capable bootstrap**. A signed cloud feed cannot magically alter an old executable without a client.
2. There is no permanent owner-custodied signing identity yet. Existing self-proof test key is **not production**; never equate test signatures with a durable publisher identity.
3. The new LAB03 gateway must have a trusted Ed25519 public verifier matching the Owner-local signer before deployment; signing private key never on cloud or sent in chat.
4. The additively proposed endpoint `gpos-updates-win-keygen-lab03` is distinct from the live PIT STOP LAB02 endpoint and Android Universal Updater labs. No cross-product release allowed.
5. Current code covers trusted discovery, download and package review; cloud-specific **install integration** is still pending. The existing helper is hardcoded for v0.1 -> v0.2; do not claim it can do v0.3 -> v0.4 yet.
6. `UserStagingDir()` uses `%LOCALAPPDATA%\GPOS\WinKeyGen\UpdateStaging` rather than Desktop/Downloads; successful staged file should be deleted by the future install/decline path, which is not connected yet.

## Correct next production slice (no new ZIPs)
- Qualify and safeguard WIN KEYGEN permanent owner-local signer and two recovery proofs.
- Wire cloud bootstrap installer and generalize helper's versioned restart/LKG/rollback receipts, with one native Windows disposable field test.
- Under separate explicit Owner cloud GO, provision additive LAB03 read-only endpoint with pinned public key, signed catalog and release bytes in existing private Storage; verify real remote HTTP readback.
- Publish v0.4 from the owner-approved key, then one Owner-authorized in-app v0.3 -> v0.4 field update. Application downloads staging internally; one LKG; cleanup on success and decline.
- Promote only after QA/Team Karren/Farnsworth/Spike as applicable. Do not repeat v0.1 -> v0.2 tests, or create further manual ZIP handoffs.

## Crew/routing
Marge/Jenny product/technical briefs preserved. Jerry: one action, clear cloud state, no dead space or download cemetery. Marusya: local source candidate and missing gates explicit. Dobby/Gertruda/Bone Smuggler: candidate reusable adapter built from PIT STOP feed plus WIN KEYGEN self-proof, no invented Bones/XP.

## 🦴 BONE WATCH / MINING FINDINGS
1. Proven source algorithms can be reused only after separating product/channel/public-key trust and adding signed metadata verification before download, plus ZIP/PE checks after download.
2. Visible 'no ZIP downloads' means no manual file handling; the network still transfers release bytes to app-controlled temporary staging.
3. The one-time client bootstrap is unavoidable when the current installed EXE lacks cloud awareness.
No Bone or XP awarded. No cloud or device changes made.
