# GPOS Lil Baker — Chat cockpit prototype 01 | 2026-11-26
Status: YELLOW interactive chat prototype; no installed app, no remote executor or live status feed. Owner requested trying half-working subsystem before Grandma's Hands completion. Existing Lil Baker/Grandma's Hands/TOOL006 route unchanged. Scope is UI trial and manual existing recipe delivery, not a new bake, deployment, key or cloud change.

## Current order (real source)
- Order: Reminder TEST01 SIGNFIX01; source R02; com.gpos.reminder.test; versionCode 7, versionName 0.7.0-test01; S9 SM-G960W API29; disposable retained signer only, never regenerate in SIGNFIX01.
- Recipe: GPOS_Reminder_TEST01_S9_BAKE_SIGNFIX01.txt, SHA256 9ec965304e6191c6b6a90bd7a90bfa62e6137d3c6ff1c274316683ccd752b783, 2581557 bytes; current local hash matches checkpoint, bash -n passes 2026-11-26.
- Current device evidence: earlier TEST01 reached signing verification but failed TEST_SIGNER_MISMATCH. Corrected recipe pending actual Grandma run; no shelf APK, install or release claimed. No new evidence of successful retry.
- Existing exact manual command: `bash ~/storage/downloads/GPOS_Reminder_TEST01_S9_BAKE_SIGNFIX01.txt OWNER_GO_REMINDER_TEST01_SIGNFIX01`
- Expected receipt: GPOS_REMINDER_TEST01_SIGNED_APK_PASS; destination Internal storage/GPOS/APKs/GPOS_Reminder_TEST01_SIGNED.apk; installation separate.
- Cloud parked; permanent signing parked until local acceptance; no automatic install. Source reference: GPOS_Reminder_TEST01_SIGNFIX01_Checkpoint_2026-11-26.md in APK Builder/v1-intake.

## Prototype interaction contract
Reopen by asking `GPOS — OPEN LIL BAKER COCKPIT` (conversational shorthand, not new Owner command doctrine). Recover latest real job and receipt, not this historical order blindly. Show one current order and provenance, recipe file link only if current path verified, expandable details, manual readiness confirmation, copy exact command, receipt return and explicit disabled direct Bake. Controls may change local presentation and copy text, or submit a chat request. They do not change phone state, dispatch commands, validate unobserved downloads or declare successful bake. Local UI state is ephemeral, not a database; a user checkbox is self-report, not device evidence. A receipt must be inspected before promotion. Recipe download/manual command is an interim existing route, not universal new default. No separate Android app required for this UI trial. Future authenticated dispatch requires existing Grandma's Hands execution and receipt path qualification, not arbitrary shell execution from shared files.

## Next
Owner tries cockpit controls with current order; sends actual screenshot or error. Evaluate usability before polishing. Record any concrete findings; no Bone/XP awarded. No native execution in this turn.
