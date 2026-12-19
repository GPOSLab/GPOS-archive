# GPOS PHOTO ORGANIZER — ANDROID-ONLY RECONSTRUCTION BRIEF
**Date:** October 22, 2026  
**Maturity:** 🟣 CONCEPT / RECONSTRUCTION PROPOSAL — NOT APPROVED BUILD, NOT ORIGINAL SOURCE  
**Product lineage:** Original Android-only application on previous Grandma S20 FE. **NO WINDOWS PHOTO ORGANIZER PRODUCT LINE EXISTS.**

## A. Proven heritage versus candidate requirements
| Claim | Evidence class | Disposition |
|---|---|---|
| An original Android Photo Organizer existed on the previous Grandma phone | Owner recollection | Keep as true project history; installed APK and source not independently recovered |
| Owner designed the original first app icon | Owner recollection | Preserve identity; exact artwork/pixels/hash **UNKNOWN** |
| Original package/application ID, version, signer, actual feature set, Android API support | No independently verified original artifacts | **UNKNOWN / HOLD**; do not invent |
| The later Python/Tk scanner classifies images, hashes duplicate candidates and provides review-only planning | Isolated non-Android source and synthetic tests | Reusable **design/algorithm candidate** only, not original Android functionality |
| Android-style v1.2 mockup has Home, Scan, Review, Compare, Evidence, Organize, User/Pro views | Later static HTML/PNG design | UI concept only; displayed 131 files / old 4/4 tests are illustrative/hardcoded, never live proof |
| UI Forge v1 has a simple normal-user, photo-first navigation and Advanced Details | Later responsive static prototype | Optional UX reference, not original app acceptance |
| Partial-scan warnings were tested in Python GUI | Separate Python lab repair | Transfer the **behavior requirement** after native Android design/tests; do not port Unix symlink warnings literally |

## B. Recommended *candidate* Android scope (requires separate Owner design acceptance)
1. **Read-only first:** User selects a photo collection through an Android-supported, least-privilege media/document route (MediaStore or Storage Access Framework as applicable). No broad access assumed from unrelated devices/apps.
2. **Truthful scan:** Show `COMPLETE`, `PARTIAL`, `FAILED`, or `UNKNOWN` only from actual scan status; counts and test evidence must be bound to a real result, not a mocked button.
3. **Review duplicates without harm:** Detect possible exact duplicates from bytes/hashes when safely readable; label near-similar images as *suggestions* requiring human review. Never present similarity as identity.
4. **Explain skipped items:** Show count and useful, privacy-respecting reason (`permission denied`, `unsupported item`, `unreadable URI`, `cancelled`, `provider failure`, or `unknown`), with expandable detail. Redact personal paths from shareable reports.
5. **No autonomous destructive actions:** Scan/preview/compare/review are separate from any future move, rename or delete operation. Such operations require explicit proposal, preview, destination/conflict handling, rollback where feasible, and a separate Owner authorization gate.
6. **Simple Android UX:** One obvious scan action, understandable progress/result, optional advanced proof for GPOS Pro. Respect small-screen scrolling, system Back behavior, cancellation and permission denial.
7. **Reusability:** Inspect the existing GPOS Android builder, Donkey Lab and UI Forge *when actually authorized to build*. Reuse only components that meet the native Android evidence contract; never reinterpret Python source as an APK.
8. **No platform invention:** An Android 9 / Galaxy S8 compatibility goal may be proposed because an existing GPOS QA phone uses that platform; **it is not proven to be an original app requirement**. Confirm actual supported API policy at project admission.

## C. Proposed stage gates (not completed milestones)
- **P0 — Provenance:** original APK/source/first icon identity recovered or explicitly marked unknown; no replacement pretending to be original.
- **P1 — Owner requirement acceptance:** this candidate brief is reviewed/adjusted; establish minimal feature and no-delete rules.
- **P2 — Native source only:** after separate authorization, develop isolated Android source with existing factory; distinct package ID and disposable signing identity pending Owner decision.
- **P3 — Donkey Lab native tests:** artificial images, varied format metadata, false positives, partial scan/permission denial, cancellation, duplicate-order determinism, actual URI/SAF/MediaStore behavior, independent QA.
- **P4 — Device test:** explicitly Owner-authorized on a supported Android phone; no personal-gallery access without fresh approval.
- **P5 — Safety/release:** independent evidence, signing/update continuity, Owner acceptance and final Spike gate. Production signer HOLD until specifically authorized.

## D. Exclusions and protection
No Windows version. No assumption that `run_windows.bat` is an original app build. No Python-to-Android equivalence. No first-icon substitution by later Blue Dragon variants. No real photograph moves, renames or deletes. No hidden/large-backup extraction, Grandpa or phone actions, CI dispatch, signing keys, Google Drive storage, or KeyGen interference. No automatic work after the chat ends.

## E. Immediate handoff
**NEXT STEP:** Owner may approve a *design-only Android P1 intake* after reviewing this brief, or a separately scoped source-recovery action if new evidence becomes safely available. **Do not start coding by default.**

**GPOS WILL DO ON THAT FUTURE AUTHORIZED STEP:** Marge refines plain-language mobile flow; Jenny converts accepted behaviours into native requirements; Jerry checks permissions/usability; Dobby compares existing components; Donkey/Farnsworth derive independent acceptance cases; Marusya keeps source history separate.

**YOUR ACTION RIGHT NOW: NOTHING.** KeyGen remains the active production priority in its other chat.

**BONE WATCH:** Existing evidence-currentness and user-visible partial-results mechanics are potential reuse sockets; no new Bone/XP.
