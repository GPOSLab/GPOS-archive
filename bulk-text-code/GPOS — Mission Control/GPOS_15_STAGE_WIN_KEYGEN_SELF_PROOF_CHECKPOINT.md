# GPOS / WIN KEYGEN / Disposably signing and updating itself
2026-11-14 (America/Toronto) | Local build/QA checkpoint

## Plain English
Owner selected option 2 (new permanent signing identity and a one-time manual PIT STOP transition) as the long-term route. Next Owner instruction: “letsproveit on itself as we did with apk kygen”. This authorizes a bounded proof, NOT production rollout. We recovered the existing PIT STOP release ZIP/manifest verifier from `GPOS_PITSTOP_LAB02_STARTING_COPY_RECOVERED_2026-11-14.zip`, copied its `internal/upgrade/upgrade.go` and tests byte-for-byte, and built a disposable *WIN KEYGEN* v0.1.0/v0.2.0 Windows pair that proves local Ed25519 signing plus in-place native self-update **only if a real Windows field receipt is returned**.

## Owner-approved intent vs actual scope
- TEST app creates a fresh Ed25519 TEST identity in Grandpa's Windows user context on explicit click, with user-bound DPAPI-protected private material (`TEST_KEY_USER_DPAPI.bin`) **not included in distributed ZIP**.
- Using that SAME local key, test app signs a manifest for exact prebuilt (and independently SHA-pinned) WIN KEYGEN v0.2.0 PE update. The protected core (recovered PIT STOP `internal/upgrade`) validates the signed ZIP identity, version and member hashes.
- Only after separate on-screen Owner YES does a named companion Windows helper back up `WIN_KEYGEN_SELFTEST.exe` as LAST_KNOWN_GOOD, swap to v0.2.0, start it and await post-GUI-startup acknowledgement. New v0.2 checks that its original DPAPI identity is still recoverable before acknowledging.
- An old-key-to-new-key transition of installed PIT STOP has **not** occurred. New permanent signer generation, backup qualification, release publication and live device installation remain Owner-gated.

## Source provenance
- Recovered from `/mnt/data/GPOS_PITSTOP_LAB02_STARTING_COPY_RECOVERED_2026-11-14.zip` (existing in conversation): `RECOVERED_SOURCE_FOR_AUDIT/internal/upgrade/upgrade.go`, `upgrade_test.go` copied unchanged to `source/internal/upgrade`. Original source ZIP unchanged.
- `source/internal/selfproof/`, `source/internal/custody/`, and `source/cmd/*` are NEW disposable WIN KEYGEN adapters and tests; **NOT** original PIT STOP modules or proof that WIN KEYGEN's main production backend is complete.
- Original exact V07 WünderKinder asset `WIN_KEYGEN_V07_WINDOWS_CANDIDATE.ico` copied unchanged from the V07 candidate; hash in `evidence/BUILD_SHA256.txt`.
- Blue Dragon/Material Factory/UI Forge were NOT run. No Image Creator, RDC or Supabase changes.

## GPOS Production Cycle selected stages
1 Owner intent: self-test WIN KEYGEN identity and upgrade itself.
2 Marge reference: compact Midnight Pixel utility, actual V07 matrix.
3 Slice: disposable engineering proof only, not a production release.
4 Jenny: Windows x64 native v0.1/v0.2, self-created signer, signed feed, no hidden install.
5 Preflight: recover original PIT STOP verifier and APK KeyGen test evidence; no new updater factory.
6 UFO handoff: original upgrade sources, exact SHA receipts, V07 icon, limits; no autonomous worker claim.
7 Marge Final Cut: keep compact utility identity and correct V07 icon asset, no new visual doctrine.
8 Jenny execution: source build, local negative QA, candidate Windows field package.
9 Producer: local Go actual cross-compilation; no native Grandpa execution yet.
10 QA: Go source test suite; windows go vet; independent signed v0.2 executable ZIP smoke; wrong-key/tampered-catalog/tampered-archive negatives. Field installation pending.
11 Team Karren: not executed; no release conclusion.
12 Farnsworth: not executed; no independent final assay.
13 Spike: FINAL RELEASE HOLD.
14 Release Pack: NO production release; disposable candidate ZIP for Owner field proof only.
15 Marusya: this local checkpoint, not auto-written to external CURRENT project home.

## Qualified vs not qualified
- 🟢 Genuine Win64 GUI v0.1, v0.2 and companion helper produced (PE32+ AMD64), original V07 icon copied exactly.
- 🟢 Source tests and artifact signature verification succeeded; signed catalog test uses an ephemeral QA key deleted with its temp folder.
- 🟢 No private or temporary signing key distributed in candidate ZIP.
- 🟡 Native Windows real update not yet performed, rollback not field-tested, no true Windows GUI screenshot yet; do NOT assert successful self-update.
- 🟠 DPAPI-protected TEST key is intentionally tied to one Windows login. Independent encrypted backup/restore and portability are NOT qualified, so this is NOT a permanent key.
- 🟣 Production WIN KEYGEN, installed PIT STOP, Android KeyGen, USB, Supabase, protected originals, publication, Microsoft Authenticode and automatic unattended updates remain unchanged/HOLD.

## First actual Owner field proof
Unzip fresh. In `WIN_KEYGEN_SELFTEST_ONLY`, double-click `RUN_WIN_KEYGEN_SELFTEST.cmd`. Create key, sign update, verify; separate install YES/NO; inspect final receipt. No repeated test loops if a genuine blocker appears. The exact field receipt plus screenshot is needed for native PASS.

## Crew
Jerry catches first-run friction: double-click `.cmd`, readable native controls, no PowerShell policy instructions, tell Owner exactly when public key and receipt can be shown.
Marusya preserves v0.1/v0.2 hashes and test vs field separation, no fake synchronization.
Dobby/Gertruda/Bone Smuggler: candidate reusable signed self-update smoke procedure and old/new trust-identity continuity gate. No automatic Bones/XP.

## 🦴 BONE WATCH / MINING FINDINGS
Candidate reusable proof: separate source/crypto validity from real app self-update field proof, with the **same user-held Ed25519 identity confirmed after reboot**. Source/QA only until an on-Windows field receipt. No Bone/XP awarded.
