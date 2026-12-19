# GPOS PIT STOP — MARUSYA CHECKPOINT: SIGNER CUSTODY GATE
Date: 2026-11-14 America/Toronto
Current intended home: `/GPOS/Projects/Pit Stop/`. This is a **local additive handoff**; no external CURRENT home has been modified.

## Owner intent and scope
Owner authorized progress on permanent auto-updates after prior LAB02 self-update PASS. Selected smallest P0/15-stage technical production slice: recover relevant CURRENT source and receipts, inspect public signer trust chain, create and locally qualify **one read-only Windows key-custody probe**. No key issuance, production signing, Supabase mutation, Grandpa control/RDC, app installation, backup overwrite or release.

## Evidence CURRENT vs historical
- Field receipt `SELF_UPDATE_RECEIPT_1.2.0_TO_1.3.0(1).json` inspected directly: `PASS_DISPOSABLE_SELF_UPDATE`, dated 2026-11-14 14:01:47 UTC, acknowledges v1.3 boot, old exe retained `LAST_KNOWN_GOOD`, test folder only. This is **prior Owner field evidence**, not re-executed Windows flight now.
- Recovered source `/mnt/data/GPOS_PITSTOP_AUTOMATED_UPDATE_PROOF_2026-11-14/disposable_source/internal/releasefeed/feed.go`: static `Endpoint` points to `gpos-updates-pitstop-catalog-lab02`; pinned `Product=gpos.pitstop.selfupdate.test`, channel `pitstop-lab02` and public Ed25519 verification key.
- Live connected Supabase read-only `get_edge_function` and `list_edge_functions` confirm `gpos-updates-pitstop-catalog-lab02` ACTIVE v1 (2026-11-14); its source expires after `2026-11-30T23:59:59Z`, uses only test public key, no test private signer.
- Original old test key private/seed custody reported historically as disposable local; its exact path was never recorded. Local input ZIPs/disposable source have no obvious private key file by filename; Library checkpoints and Dropbox filename search did not recover actual old signer. **This DOES NOT prove the key is lost on Grandpa.**
- Current WIN KEYGEN remains a visual/design candidate. Its identity generator has not been qualified as an installed secure signing-custody producer.

## Fresh artifact/result
- New self-contained **Windows x64 console executable** (unsigned) `GPOS_PITSTOP_LAB02_SIGNER_CHECK_WINDOWS_AMD64.exe`; source: `main.go`, `main_test.go`; Go 1.23.2 stdlib only; no network dependencies or I/O side effects besides selected candidate read and console result.
- Tests: 7 named Go test groups PASSED (multi-format parse includes six independent supported encodings), offline `go vet ./...` PASSED, `go test -race ./...` PASSED on Linux, Windows PE/AMD64 crosscompile PASSED, Linux synthetic selftest PASS. **No native Grandpa Windows binary execution proven.**
- Explicit-input test checks seed/key derivation; locally signs a fixed test challenge and verifies with the already-pinned public key. Does not print or transmit secret, does not generate permanent identity, does not publish any catalog. UNSUPPORTED is not a wrong-key verdict.
- Auxiliary Win10 batch launcher + filename-only PowerShell discovery script (safe limited roots, not exhaustive); `README_FIRST.md` with security and result definitions.

## Bridge path (not executed)
1. Recover old test signer in Owner offline custody (MATCH proof), or take missing-key branch.
2. Separately qualify offline **NEW permanent** Ed25519 release signer; verify recoverable encrypted independent Grandpa + USB copies; never expose seed to ChatGPT, cloud or update clients. Pin new **public** key/fingerprint in new PIT STOP verifier.
3. Design bridge candidate based on original qualified PIT STOP source; new verifier trusts new permanent key/endpoint and refuses wrong product/channel and rollback attacks. Preserve last-known-good and owner install consent.
4. **Only after Owner publication GO**, sign a transition catalog entry using the *old* signer and publish to original LAB02 before its November 30 2026 expiry. Test actual current PIT STOP in disposable folder, then migrate to new trusted key/endpoint.
5. Prove a subsequent release signed with new private signer, plus safe failed-update/rollback evidence; only then propose permanent production adoption. A new key alone cannot update an old verifier that pins a different public key.
6. If old signer cannot be recovered, one-time manually controlled bootstrap must be Owner-approved; no fake 'automatic bridge' claim and no recurring ZIP replacement.

## Opinion and gating
GPOS: GREEN existing one-button update prior field evidence; GREEN safe new source/binary cross-build; ORANGE legacy key custody still unknown; PURPLE permanent publication/install HOLD.
DM: Agrees, prioritize old-signer proof before producing/rotating permanent key; validate native checker on Grandpa once before using candidate conclusions.
Jerry: Simple key filename search + one local MATCH/HOLD outcome, no secret pastes, no new endless source retest loop.
Marusya: No external memory/database auto update claim; local handoff only.
Dobby/Gertruda/Bone Smuggler: Candidate reusable signer's public/private custody preflight and cryptographic trust-bridge gate; not appraised or awarded as Bone/XP.
