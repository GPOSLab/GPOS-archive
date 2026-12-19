# GPOS Pit Stop LAB02 — test-only self-update field candidate

**Date:** 2026-11-01 (Toronto). **Status:** 🟢 Real Windows x64 executable + helper + release ZIP cross-built, Go/negative/offline checks PASS. **🟡 Native self-install and recovery NOT RUN.** **🟣 Protected releases/installations HOLD.**

## Owner objective
Verify the Pit Stop upgrade mechanism by having Pit Stop upgrade **itself**, analogous to the KeyGen in-place proof, without typing product ID, current version or SHA-256. Use an **isolated sacrificial test copy**, preserving successfully running LAB01 UI FIX01 and other GPOS installed software.

## What changed
- FIX01 Win32 GUI **extended** with a TEST SELF-UPGRADE button, auto-population of its own EXE identity/current version, selected test ZIP and SHA-256 expected release digest.
- Original `SOURCE/internal/upgrade/upgrade.go` **byte-identical** to FIX01.
- Reuses `upgrade.Review` against the ordinary `gpos-release.json` package; independent test package SHA and separate helper-executable SHA are embedded in current test EXE after release production (not read from the package itself).
- New narrowly scoped Windows `PitStop_SelfUpdate_HELPER_TEST_ONLY.exe` refuses paths outside an exactly named disposable folder, detects old-test state and reparse/symlink ancestor risks, verifies release and existing app again, attempts backup + one EXE replacement + new process, expects v1.1.0 boot acknowledgement, and attempts rollback if the new process does not prove startup.
- Backups retained. No automatic download, updater service, user-account/admin or remote execution.
- This does NOT establish a general authenticated publisher channel nor universal auto-detection for other applications.

## Real artifacts
- Old sacrificial Pit Stop v1.0.0 SHA256: `4be99421b55ae850fb2ecb0fed5589d92d417b87940729f191960f825d32658b`
- New Pit Stop v1.1.0 EXE SHA256: `88b2b7ddd5f864f4cb5677bc4d1506eabe723dad3047ecd71c63770854c93cc3`
- Bounded Win64 helper SHA256: `dcf22d4078896bd546ae87611c97020e1b15a98c287c419086e8f6b57d8150cf`
- Candidate ordinary release ZIP SHA256: `5341ef6b05cc2fbebd988a358df79a8eb27bf9722cef6ab9559a42c1c9a7d60e`

## Offline evidence and limitations
- Original engine byte-identical: PASS.
- Two independent cross-build passes, three PE EXEs byte-identical: PASS.
- Go unit/negative tests and Windows go vet: PASS. Native Windows code is cross-compiled, not executed here.
- Real PE/ZIP checksum, manifest identity/version, positive trust pin, negative wrong-product/version/wrong-pin/untrusted/stage/no-overwrite: PASS.
- Independent Python archive CRC/member SHA/PE header and deliberate package tamper SHA mismatch: PASS.
- **Actual Win10 self-update/backup/ack/rollback: UNKNOWN, NOT RUN.** Do not claim actual upgrade before Owner screenshot and new `SELF_UPDATE_RECEIPT.json` readback.

## Acceptance gates
Only the folder `PitStop_SelfUpdate_TEST_ONLY` is eligible for the updater. Owner explicitly authorizes a bounded test with an on-screen YES/NO decision. A passing flight requires v1.1.0 window AND receipt `PASS_DISPOSABLE_SELF_UPDATE` AND preserved `.LAST_KNOWN_GOOD.exe`. Failure evidence retained. Any production update remains separately gated.

## Existing GPOS crew / real execution
- Jenny & Plastic Surgeon: minimal implementation preserving existing core, not independently dispatched external agents.
- Jerry: eliminate manual ID, version and digest entry for the self-update flight; rest of GPOS product auto-discovery still open.
- Marusya: standalone new candidate and original FIX01 preserved; exact QA field gate/open actions.
- Donkey/Farnsworth method: source/unit/negative/static reviews actually executed; no native Disposable Teen plugin test or live Fairy worker claimed.
- Dobby/Gertruda/Bone Smuggler: potential reusable pattern `bounded Windows external-helper + original backup + verified restart`, not yet promoted as a Bone/XP.
- Spike: final release HOLD.
