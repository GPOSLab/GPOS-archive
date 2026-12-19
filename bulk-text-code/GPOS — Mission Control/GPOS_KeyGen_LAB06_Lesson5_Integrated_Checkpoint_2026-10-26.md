# GPOS KeyGen LAB06 — Learning Lesson 5 integrated gated Bakery candidate

**Date:** 2026-10-26 (Toronto). **Status:** YELLOW, isolated executable handoff/recipe proven; **Android native and physical S8 not run in this handoff**. Existing Donkey Laboratory and Production Cycle; no replacement factory.

## Owner intent and scope
Owner asked to apply one of seven GPOS Learning v0.5 lessons, not solely inside Donkey Laboratory. Existing pending candidate **Point 5 — bacterial / modular evidence contracts** selected. Previous isolated source handoff pilot: `GPOS_LEARNING_POINT5_KEYGEN_HANDOFF_PILOT_2026-10-26.md`. This pass made the contract executable at the entry to **LAB06 Lil Baker source→native→TEST shelf**, not an automatic cross-chat Learning Runtime hook.

## Actual scoped implementation
- New single-file Python `GPOS_KeyMaker_LAB06_Lesson5_Gated_Baker_2026-10-26.py` (28,436 bytes; SHA256 `e681dd2370ebfc758424dfb8b2db84664a11924a97e5425e4962d7a2d6336d00`). **Original LAB05 script and recipe unchanged.** The file embeds exact pinned versions of existing source patch, its 18-test suite, the 16-event Java harness, previous Lesson5 contract and previous LAB06 source-only receipt.
- Targets existing, physically available Grandma / Termux `~/GPOS/LilBaker_KeyGen/LAB05_Compact_Temp_Source`, original `key-maker-android` and current source pins. Checks exact original builder SHA, golden-key icon SHA, source commit and LAB05 script SHA before cloning to `LAB06_Shared_Form_Lesson5_Source`; clone is non-overwriting and idempotent only when exact bytes match.
- Patched **only the cloned builder**: apply existing LAB04, LAB05 compact and LAB06 shared-form patches in order; distinct lab package `com.gpos.keymakerlab.sharedtrial`, versionCode 6; fix earlier `aapt2 dump xmltree --file AndroidManifest.xml` CLI format; use original source pin, signer, icon and Android build-policy checks; permanent-key UI preview allowed but creation hard-coded Owner HOLD.
- Source-entry gate re-executes 18 Python source-contract tests and 16 Java event-behaviour checks on the actual embedded code. Native exit and receipt alone cannot copy the APK: independent Android 9 signature, package, sdk, permissions, CRC/DEX, assembled Java mode-switch and permanent Owner HOLD are checked again before TEST-shelf copy. Different existing destination => HOLD, never overwrite. **No auto install or release.**
- Default without CLI flags prepares source only. Optional `--bake-once` invokes the existing Termux native build **once** in a new isolated `LAB06_<timestamp>` work dir, then attempts restricted copy to existing `Internal storage/GPOS/APKs/TEST/KeyMaker/` only after all checks pass. If it fails, record first HOLD; no loops.

## Executed verification (this pass)
- Existing prior Lesson 5 independent handoff negative suite rerun **15/15 PASS**, including deliberately rehashed miswired Permanent radio branch detected by actual Java harness. This is a previous isolated-contract scenario, NOT a native Android test.
- NEW integrated single-file wrapper fixture tests **7/7 PASS**, exercising real unpacking, compilation/test re-execution, copy-source identity, safe resume, refusal of source/child modification, missing original input and missing SDK refusal **before** attempting a build. Test's dummy icon pin is explicitly fixture-only; real phone path requires the genuine protected original hash.
- Full builder transformation against actual archived LAB05 builder source and Python syntax **PASS**. Total current separate handoff/wrapper suites 22/22; source and Java child execution is repeated inside those tests, not extra unique test-count inflation.
- No configured Android `android.jar`, `aapt2`, `d8`, `apksigner` in this assistant container. **LAB06 APK NOT BUILT HERE. No native Android runtime/UI or S8 test. No new signing/key material.**

## Steps / turns
1. **DONE — GPOS:** isolated one-lesson production integration and 22/22 handoff/wrapper tests.
2. **NEXT — OWNER (manual S8 Termux):** download exact script to existing `Internal storage/GPOS/Downloads/`, confirm SHA-256, run `python3 <path> --bake-once` only for the isolated LAB06 disposable TEST APK. No ZIP/RDC/GitHub/new SDK. Report exact output `LAB06_SIGNED_TEST_SHELF_VERIFIED` or FIRST `LAB06_HOLD`. Do not install or create a permanent key in this step.
3. **NEXT — GPOS:** inspect actual native receipt and source/signed APK evidence, complete Donkey/Homer TEST checkmark card, and then request separate Owner approval before device installation/field UI tests.

## Authorization, safety, and continuity
All installed apps and signing continuity remain untouched; no permanent signer, app install, release, cloud deployment, original recipe overwrite, canonical CURRENT replacement, lesson owner approval, Bone or XP. Test APK staging is **not** authorization to install. If the new runner is not delivered or executed on Grandma, no real phone integration claim is allowed. Lesson #5 remains `PENDING` in original Learning v0.5; global automatic Lesson-trigger regression R-014F remains OPEN.

**GPOS:** GREEN for isolated gate, YELLOW for native/field qualification. **Independent DM:** the wrapper is actionable but depends on real original phone environment; stop on first failure rather than repeated builds.

**Jerry:** Existing owner checkmark cards apply. **Marusya:** add this supplementary receipt in Donkey Laboratory, preserving originals and supersession boundaries. **BONE WATCH:** one applied existing lesson, no new Bone/XP.
