# GPOS / TOOL006 — Phone-lane shortcuts: real QA, build inspection, source recovery

**Date:** 2026-11-22 America/Toronto. **Existing home:** `/GPOS/Tool Room/TOOL-006 Mission Control/`. **Type:** small additive Marusya continuity / execution checkpoint, not a new report authority, dispatcher, installed GPOS tool, build, release or protected-source edit.

## Practical result
The currently connected ChatGPT environment can read Library source packages, materialize exact ZIP bytes in an isolated session, check original hashes/manifests and run **existing read-only Python TOOL002** against an actual Android source candidate. This removes manual file shuttling and repeat P0 source checks, but does not prove a native TOOL006 receiver, phone/Windows host, signed APK or installed runtime.

## Actual executed work, not inferred capabilities
1. **Recovered original source.** Library exact source files in their existing homes:
   - `/GPOS/Tool Room/TOOL-002 Android Readiness Inspector/GPOS_TOOL002_Portable_Inspector_LAB02_Source_And_Proof_2026-11-21.zip` 111,912 bytes; SHA-256 `c507843159e2f8e5e76e8346de26fa03aab9b3bd1ec3ef79e11bbaf17b65529e`, archive CRC PASS. Jenny remains TOOL002 technical custodian.
   - `/GPOS/Production Department/APK Builder/v1-intake/Calculator_CDU/GPOS_CDU_Tools_v2_1_UI_Polish_SOURCE_ONLY.zip` 18,669 bytes; SHA-256 `348890b8cd2bd5c6298f6e1041b7d51401d289370c4c752dedd90fdd4926d24d`, archive CRC PASS.
   - `/GPOS/Tool Room/TOOL-006 Mission Control/GPOS_DataSteward_RECOVERY03_FIX10_Source_and_Evidence_2026-11-22.zip` 288,291 bytes; SHA-256 `138d17d6cd3604b98a8d03a48029b87f7d7b9cd9a43f7abe6c68204cf9cdb1fe`, archive CRC PASS.
2. **Executed original LAB02 TOOL002 portable inspector** (read-only script extracted into disposable analysis directory; no native deployment) on **CDU Tools v2.1**: process exit 0, `PASS_STATIC_BOUNDED`, 13/13 embedded SHA256SUMS content entries `VERIFIED_BOUNDED`, 14 archive files, 5 `.java`, manifest parsed, package `com.gpos.cdutools`, `minSdkVersion=29`, `targetSdkVersion=29`, zero declared permissions, existing `tools/S9_bake_signed_test.sh` inventoried but NOT executed. Authorship CURRENT authenticated separately by external file SHA; embedded sums alone do not prove trustworthy source.
3. **Negative routing guard:** same TOOL002 inspector on unrelated Data Steward FIX10 Windows/Go ZIP exited 2, `HOLD_SOURCE_INCOMPLETE` (no Android manifest or Java source). Expected wrong-tool refusal, not evidence Data Steward source is damaged.
4. **Independent Windows-source integrity admission:** inspected Data Steward FIX10 ZIP's own `MANIFEST_SHA256.json`: all **45 of 45** listed archived entries match SHA-256, zero mismatched/missing/unlisted files, CRC PASS. Source includes `engine/fix10_regression_test.go`, `TEST_FIX10_COLLISION_WINDOWS.cmd`, and preserved prior-source baseline ZIPs. No old 44/44 Go tests rerun, Windows EXE executed or customer data inspected. November 22 FIX10 engineering receipt separately reports 44/44 Go tests and 8/8 isolated CLI cases; the only new check here is full original-source archive content admission.
5. **Build-host split:** this isolated session has Python 3, Go and `javac`, but **not** `aapt2`, `d8`, `zipalign` or `apksigner`. No Android native compile/signing was attempted. Installing those tools was NOT requested or done.

## Currentness correction / protected limits
- The accepted current S9 product is **CDU Tools v2.1 TEST**, Owner-confirmed on real S9 in full-screen Calc/Convert and pop-up (20 Nov 2026); the earlier standalone Calculator v1.3 `unsigned/signed/installed` sequence is historical, NOT the present CDU Tools next build gate. See `GPOS_CDU_Tools_v2_1_S9_OWNER_FIELD_ACCEPTANCE_2026-11-20.md` and `GPOS_CDU_TOOLS_V21_TOOL_ROOM_PILOT_INTAKE_2026-11-21.md` in the existing Calculator_CDU home. Launcher icon improvement requested for a later separately authorized icon-only slice; do not rebake an accepted TEST merely to check tooling. Note the ZIP's AndroidManifest source header versionName `2.0` is known as branch metadata and must not be misreported as phone TEST `v2.0`.
- Data Steward FIX10 remains LOCAL_PASS/NATIVE_WINDOWS_PENDING; its next single native step is Owner-gated `TEST_FIX10_COLLISION_WINDOWS.cmd` in a new Windows folder with safe receipt, not a repeat local Go suite. `GPOS_DataSteward_RECOVERY03_FIX10_Marusya_Checkpoint_2026-11-22.md` is the original workcard. Older R03 real Windows fields remain separate, not FIX10 native proof.
- Global native ChatGPT→TOOL006 authenticated ingress, real live Grandpa device status and R-014F unprompted routing proof remain OPEN; Grandpa busy/PURPLE HOLD. The isolated script is a qualified local invocation of LAB02, not automatic production deployment.

## Three proven or bounded shortcuts worth exposing in existing Mission Desk
- **SOURCE OPEN:** exact original Library folder → protected ZIP copy → externally pinned SHA and archive integrity → source freshness, no manual owner shuttle. PROVEN on two source projects.
- **TOOL002 PREFLIGHT:** route an Android *source* ZIP to existing read-only TOOL002; return bounded source identity, embedded sums, manifest, build script inventory, and honest HOLD on incompatible input. PROVEN once on *new* CDU v2.1 target, plus negative guard.
- **GATE FINDER:** compare later exact device/customer/QA receipt to earlier stale stage descriptions; return smallest remaining authorized native task, not unnecessary rebuild. PROVEN via CDU v2.1 Owner field and FIX10 current workcard.

Next if Owner chooses: use the same procedure on a genuine next Android production candidate under Jenny's TOOL002 responsibility; connect to true production automation only after separate supported authenticated Owner/host gate and anti-forgery QA. Do not start another broad sweep or automatic native dispatch.

**GPOS opinion:** GREEN three useful phone-lane methods demonstrated; YELLOW source hash/manifest is source-only, not app qualification; ORANGE native TOOL006 ingress and product delivery seams remain; PURPLE devices, signing and protected integration HOLD. **Independent DM:** AGREE; use source-first direct inspection before building more control UI.

**Jerry:** earlier reply accidentally treated v1.3 signing as the next calculator stage, despite later v2.1 S9 Owner acceptance. Corrected to CURRENT. **Marusya:** this additive checkpoint, no governing replacement, no source rebuild. **Dobby/Gertruda/Bone Smuggler:** capture reuse candidate before appraisal; no Bone or XP.

## 🦴 BONE WATCH / MINING FINDINGS
MERGE candidate in existing TOOL002/Atlas/TOOL006: one approved-source pin + the existing portable inspector + explicit source-vs-native proof tier can remove Owner file transfers and prevent stale-stage restarts. Wrong-target HOLD demonstrates safe routing. No new Bone ID, XP, autonomy or promotion.
