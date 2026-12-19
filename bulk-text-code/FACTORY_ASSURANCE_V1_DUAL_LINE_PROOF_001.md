# GPOS Factory Assurance v1 — Dual-Line Proof 001

**Disposition:** 🟢 OFFLINE ARTIFACT / POLICY PROOF PASSED; 🟣 v1 LIVE SUPERVISION QUALIFICATION HOLD.
**Proof implementation:** Isolated read-only `assurance_probe.py`. **This is not a run of the original RGC Dual-Line Assurance v0.1 executable**, which was not recovered. No build or GPOS Core mutation.
**Target lines:** Windows Download Manager v2 Option C and Android Material Workshop / Gecko v0.1. Other production lines unchanged.

## Actual independent operations
- Windows frozen Option C artifact SHA-256 recomputation: **4/4 MATCH** across the two screenshots, HTML design specimen and production work package.
- Gecko v0.1 ZIP: **31/31 manifest SHA-256 MATCH**, CRC PASS, unexpected unlisted files 0. Archive SHA-256 `3aa390325eef0552e78e2eabb5fea736506fcf3b3666b54aad92bd4ec96cd406`.
- Gecko archive extracted only to isolated temporary proof directory; running `node tests/gecko.test.js` produced **19/19 PASS** and `node tests/factory_audit.js` produced **9/9 PASS**. These are verified offline run results, not Android tests.
- Independent isolated adversarial-policy probe: **13/13 controlled scenarios passed**. This does not rerun the missing original v0.1 checker.
- Separate project IDs, platforms, output package IDs and expected release shelves: **True** (no alias collision in configured profiles).
- Newest available Download Manager source handoff ZIP has 3 items: **an export script, instructions, and kit manifest**. No six C# source files or compiled `.exe` are contained in this handoff.

## Production-readiness verdict per line
### DM_WIN_V2_OPTION_C: HOLD_UNVERIFIED
- HOLD `SOURCE_PROVENANCE_GAP` — Source provenance incomplete.
- HOLD `BUILD_ROAD_UNQUALIFIED` — No qualified active build road shown.
- HOLD `NO_BUILD_RECEIPT` — No real target-platform app build receipt.
- HOLD `NO_RUNTIME_PROOF` — No verified target platform run.
### MW_ANDROID_GECKO_V01: HOLD_UNVERIFIED
- HOLD `BUILD_ROAD_UNQUALIFIED` — No qualified active build road shown.
- HOLD `NO_BUILD_RECEIPT` — No real target-platform app build receipt.
- HOLD `NO_RUNTIME_PROOF` — No verified target platform run.

## Adversarial controlled checks (NOT real-world defects)
- PASS: `false_green_build_only` → expected `FALSE_GREEN`.
- PASS: `wrong_output_folder` → expected `WRONG_OUTPUT_ROUTE`.
- PASS: `stale_claims_live` → expected `STALE_AS_CURRENT`.
- PASS: `wrong_project_provenance` → expected `WRONG_PROJECT_ID`.
- PASS: `unapproved_release` → expected `RELEASE_WITHOUT_OWNER`.
- PASS: `source_hash_corruption` → expected `ARTIFACT_MISMATCH`.
- PASS: `fake_live_feed` → expected `FAKE_LIVE_FEED`.
- PASS: `cross_line_package_collision` → expected `PACKAGE_COLLISION`.
- PASS: `cross_line_output_collision` → expected `OUTPUT_COLLISION`.
- PASS: `unqualified_build_road_with_output` → expected `BUILD_ROAD_UNQUALIFIED`.
- PASS: `owner_authority_missing` → expected `NO_OWNER_AUTHORITY`.
- PASS: `project_current_missing` → expected `NO_CURRENT_CHECKPOINT`.
- PASS: `runtime_missing_despite_build` → expected `FALSE_GREEN`.

## Critical limitations / not claimed
- No original Dual-Line Assurance v0.1 executable recovered.
- No live authenticated project feed attached.
- No actual Windows executable, Android APK or target device execution proven.
- No background scheduling or notifications.
- Read-only Supabase schema-inspection attempt blocked; no bypass.
- Missing evidence produces HOLD; illustrative adversarial mutations only.
- No ability to see arbitrary parallel chats; no actual Windows project source snapshot; no Android APK; no real phone or Windows runtime execution; no connected observer scheduling, owner notifications or continuously refreshed check.
- The existing Supabase project list and public table names were viewed read-only. A further read-only schema query was blocked by safety policy; no bypass and no live job verification performed.
- The pre-existing 33/33 synthetic checker receipt is historical, not evidence of its new execution today.

## Factory crew / checkpoints
- **Ray/Gertruda:** recovered governing RGC prototype proof contract, Owner freeze, Windows DM checkpoint and Gecko package.
- **Dobby:** immutable existing artifact reads, independent digests, isolated Gecko test copy, local probe and receipts. No source LKG write.
- **Jenny/Jerry/NDT methods:** enforced platform separation, fail closed on absent runtime, and 13 controlled fault cases; no claim of independently executed named people.
- **Team Karren/Farnsworth:** project identity collision review and distinction between offline passes and live observer capability; final release v1 not justified.
- **Spike:** 🟢 offline-probe deliverable / 🟣 Factory Assurance v1 full qualification HOLD.
- **Marusya:** local receipt only; GPOS canonical CURRENT and phone/Windows files unchanged.

## Exact reopen criteria
1. Recover and SHA-verify the original `RGC_Dual_Line_Assurance_Prototype_v0_1.zip` and rerun its own original tests. Do not reconstruct it from memory under the same identity.
2. Supply two separate, latest, authoritative project CURRENT/receipts to an approved read-only collector; prove freshness and access rights for both.
3. Verify independent actual source/output hashes and postcondition receipts; rerun false-GREEN, stale evidence, wrong-road and collision faults against original checker.
4. If unattended operation is desired, separately qualify schedule reliability and an actual alert reaching Owner, with spending/authorization gates. Do not enable automatic scheduling by assumption.

## Bone Watch
**Candidate finding:** immutable artifact checks can show design integrity separately from source/build and device-runtime proof; a collector must respect those evidence types. No new Bone or XP awarded.
