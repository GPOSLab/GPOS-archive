# GPOS / TOOL-006 — PDF Reader priority and Little Baker readiness note
**Date:** 2026-11-23 (America/Toronto)
**Class:** Additive Mission Control Owner decision/readiness checkpoint; not a build or permission to install/release. Keep all project-specific source and Owner gates.

## Owner's latest intent
- Owner now identifies the simple PDF Reader with printing as **first candidate for the next Android build**, ahead of Excel Reader and Froggy Radio, because a quick, useful application is wanted. This **adjusts the earlier no-new-app focus ordering only for the contemplated PDF Reader**; it does not silently cancel unfinished Data Steward, KeyGen or Grandma Hands obligations, or grant device/cloud/signer actions.
- Owner asks whether the existing Little Baker/Bakery requires upgrading or a reusable helper before this build. Discussion/readiness review, not actual source edit, build, install or publication in this turn.

## Exact source evidence read
- 2026-11-20 CDT Tools v2.1 on Samsung S9 Android 10: real Owner screenshots and acceptance of TEST app in fullscreen and Samsung pop-up; existing S9 Termux/Lil Baker one-paste native route; SDK android-35 jar routing failure resolved by SHA-verified existing JAR discovery with GPOS_ANDROID_JAR. Receipt does not include final native build command/hash; not production-release proof.
- 2026-11-07 Froggy/CDU v0.2 real S8 local signed TEST build/installed and frozen local-baker method; historic S8 field acceptance not a universal S9 app-build guarantee.
- 2026-10-25 GPOS_BAKERY_ARTIFACT_LIFECYCLE_CURRENT: protected source, TEST/RELEASED/ARCHIVE separation, immutable hashes, package ID and signing witness, shelf readback, Owner/SPike gate; common policy does not prove automatic integration in every builder.
- Android platform: PdfRenderer and system PrintManager/PrintDocumentAdapter already available for Android 10, though actual file handling, printing and device behavior need real tests.

## Recommendation and status
- **GPOS opinion GREEN:** Reuse established S9 Little Baker and the canonical shelves. **NO preemptive Little Baker upgrade** or new factory/helper application.
- **DM opinion GREEN, YELLOW limits:** Agree. Build isolated PDF Reader read-only TEST via existing oven when the Owner opens that job. First use minimal existing-policy-derived preflight: locate/hash current SDK/build tools, compare package/minSdk, permissions/File Picker, test signing, verify generated APK, SHA/shelf readback; reuse shared policy rather than inventing new servants. Make tiny adapter only upon identified reproducible gap.
- **HOLD:** production signer/key custody, actual APK build/install, phone printer actions, public release, ads and automation until separate explicit action/QA. No current state overwritten. PDF Reader first new candidate; Data Steward finish remains an unfinished task.

## Relevant roles and learning
- Jerry: minimize friction, distinguish device-ready from universal bakery currency; no PDF complexity creep.
- Marusya: additive scoped priority reconciliation; original Owner focus freeze remains evidence of the prior decision, not blanket authority over later explicit Owner direction.
- Dobby, Gertruda, Bone Smuggler: existing-baker reuse versus unnecessary enhancement; candidate for dedupe, no new Bone/XP.
