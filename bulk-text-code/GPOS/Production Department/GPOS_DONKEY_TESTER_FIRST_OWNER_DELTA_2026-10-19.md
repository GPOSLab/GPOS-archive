# GPOS Production Department — Tester-First / Anti-Pumpkin Delta
**Date:** 2026-10-19  
**Scope:** Amend existing `GPOS_PRODUCTION_CYCLE_CURRENT_2026-10-04.md` and `GPOS_DONKEY_AUTOMATIC_TEST_ROUTING_OWNER_DELTA_2026-10-16.md`; do **not** replace the 15-stage production chain, create a new lab, or create new character roles.  
**Origin:** Owner challenge following repeated KeyGen Android9 test failures.  
**Status:** Process correction accepted for GPOS planning; KeyGen code-level preflight and evidence gates implemented on an isolated branch, runtime acceptance still pending.

## A. Pre-programming tester brief (fix)
Before Jenny issues implementation orders, the selected existing QA specialists define observable *product* acceptance criteria and test environment prerequisites. Identify the smallest actual test, needed runtime/tool, critical negative cases, tester method, prior LKG, and what constitutes PASS / FAIL / HOLD / NOT RUN. The programmer and QA method cannot silently substitute compilation, an emulator launch, or a written review for end-user function.

## B. Donkey test-environment preflight (add)
Donkey Test #1 qualifies *its own instruments first*. For Android9 document-picker work, prove: OS fully booted, package manager and DocumentsUI present, ACTION_OPEN_DOCUMENT actually starts, DocumentsUI is visible, and System UI is responsive. Report `INFRASTRUCTURE_FAIL` before attempting to attribute any defect to KeyGen if the prerequisite does not work. No weakening security, unapproved device access, or copying secrets into logs. Android emulator proof is not physical phone proof.

## C. Two-strike rule (edit)
After **two consecutive failures with the same meaningful symptom**, do not launch another speculative code-patch/full-build cycle. Capture the exact fingerprint, stop, inspect the artifacts, and obtain a bounded tester-led diagnosis from relevant existing specialists before changing code. A third attempt requires a *different, falsifiable hypothesis* and a smaller diagnostic test. Two failures do not authorize a new QA department or permanent freeze: a classified defect and clear retest criterion reopen the route.

## D. Character QA must do work (fix)
**Jerry** checks user-facing seams/navigation, **NDT Guy** investigates cross-component failure propagation if applicable, **Kolobok** checks measurable UI/state only when applicable, **Scammer** tests adversarial cases when useful, **Homer** verifies the actual end-to-end output, **Team Karren** reconciles planned/present/missing artifacts and run IDs, **Farnsworth** challenges QA coverage and false-greens, **Spike** retains the release gate, and **Marusya** retains CURRENT truth. Select only relevant roles; don't invent attendance. A report author applying the role's method is not proof of autonomous testers or a human review. An unexecuted acceptance test remains `NOT RUN`.

## E. Evidence first, never fake green (edit)
Every altered deliverable reuses the established Donkey receipt schema:
`PROJECT | VERSION/COMMIT | CLAIM | TOOL/ENV | METHOD | RESULT | EVIDENCE | DEFECT CLASS | RETEST | OWNER GATE`.
Use exclusive defect categories: `INFRASTRUCTURE_FAIL`, `HARNESS_FAIL`, `APPLICATION_FAIL`, `SECURITY_FAIL`, `HOLD`, `UNCLASSIFIED` until proven. Use `PASS` only for executed, reproducible evidence. A previously successful subsystem (for example Android signed HTTPS updater) may remain a preserved local PASS when the overall KeyGen product run fails, but must not be promoted to product PASS.

## F. Pacemaker and delivery (edit)
Keep the original 10 verified-product milestones (currently **6/10** for KeyGen); don't increment based on build attempts. Show a *separate current acceptance gate* (environment → save → persist → reopen → wrong-password refusal → uncorrupted rereopen → independent QA) with exact PASS/FAIL/HOLD/NOT RUN. Spike never opens production release without Owner authority and signer custody. Unverified lab APKs must be labeled lab; no instruction to replace installed software with potentially mismatched signer.

## G. Concrete KeyGen adoption — source of truth
- Working branch: `GPOSLab/GPOS-Reminder-Dispatch:gpos-key-maker-document-reopen-donkey-v01`.
- Donkey preflight: `key-maker-android/donkey-android-preflight.py`.
- Recovery UI test: `key-maker-android/donkey-document-reopen-smoke.py`.
- Independent receipt classifier: `key-maker-android/donkey-qa-verdict.py`.
- Existing CI route: `.github/workflows/gpos-key-maker-document-only-android9.yml`; fail closed on missing preflight or document-recovery proof.
- The previous verified updater PASS is separate; `release-readiness/owner-hold.json` keeps production and physical phone blocked.
- This delta does **not** certify the new workflow as green or the Android document recovery as passed. Always inspect the actual live CI outcome.

## Bone Watch — reusable mechanism
**Tester-before-programmer feedback, plus laboratory self-check.** The testing equipment's malfunction must never be labeled a product defect without differential evidence. A system that says PASS based only on compilation is an unsafe release system.
