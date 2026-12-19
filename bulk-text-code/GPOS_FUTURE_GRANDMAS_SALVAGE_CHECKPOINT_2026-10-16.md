# GPOS — Future Grandmas Salvage Checkpoint
**Date:** 16 October 2026
**Mission:** Preserve what works, retire the lost S20 FE, distinguish source/valuable evidence from redundant experiments.
**Execution status:** Read-only Drive / GitHub / Library archaeology in this continuation. NO additional cloud/database writes; prior Grandma device disable is recorded in the earlier retirement receipt. NO Grandpa, no S8, no RDC.

## Salvage receipts
1. **Grandma identity:** Historical cloud UPDATE RETURNING already established `grandma-s20fe.enabled=false`, not deleted. Independent follow-up SQL was blocked in the preceding mission; do not claim a separate subsequent verification.
2. **Private code repositories:** `GPOSLab/Beerlicity`, `GPOSLab/GPOS-Reminder-Dispatch`, and `GPOSLab/Crooked-Hand-Artist-Mobile` exist and are private. Presence does not certify completeness or build readiness.
3. **Cockpit source rescued / located:** `GPOSLab/GPOS-Reminder-Dispatch`, branch `cockpit-lite-v0.6-fleet-attention`, directory `cockpit/`; earlier source branch `cockpit-v0.1-lab`. The latter includes an explicit read-only signed RSA/Keystore identity path. The former has actual Gradle settings `applicationId=com.gpos.cockpit`, `minSdk=26`, `targetSdk=35`, `versionCode=7`, `versionName=0.6.0`. Android 9 compatibility is *plausible from minSdk*, not runtime proven.
4. **Reusable secure updater code located:** `gpos-android-shared/updater/` in the same cockpit-lite source branch. Contract is HTTPS -> manifest verification -> APK SHA-256 -> expected package -> expected signer -> Android user installation gate. Auth remains the app's separate responsibility. Do not duplicate this updater per product.
5. **Material Factory update centre:** Source on `gpos-mf-update-centre-lab`, `mf-update-centre-lab/CURRENT.md`. Android 9 emulator navigation reportedly passed; durable signing and actual in-place phone updates are still held. The documented LAB endpoint expires 2026-10-22; do not treat as durable production infrastructure. This is a known reuse candidate, not guaranteed runtime proof.
6. **Google Drive GPOS shelf:** Root contains one Material Factory API36 RC1 debug APK (457809 bytes), Factory and CHA folders. `GPOS/FACTORY/F1` has historical template and 2026-10-03 factory checkpoint. `GPOS/CHA/ARTIFACTS` contains `CHA_ORGAN003_45_TO_50.gpospkg.zip` (4711 bytes). The inspected `GPOS/CHA/SOURCE`, `/LKG`, and `/CURRENT` folders were empty in this sweep. Do not claim those folders are complete backup sources.
7. **Retired-device source dependencies from earlier deployed-function examination:** `grandma-relay`, `grandma-supervisor`, `gpos-cockpit`, and `gpos-cha-mobile` contain literal `grandma-s20fe`; cockpit and CHA mobile can queue commands for that old identity. Changes to deployed code are NOT approved/performed here. No replay or deletion of old queued/claimed instructions.

## Disposition / Atlas directions
- **KEEP / PROTECT:** Relay command/receipt protocol, GPOS Core identity & approval, Cockpit source, shared signed updater, Grandpa Bridge/Lifeboat records, Factory F1 templates/receipts, Photo Organizer engine, all preserved hashes and failure receipts.
- **REWORK BEFORE USE:** All hardcoded lost-phone routing; identity-to-queue coupling; updater signing continuity; credentials and per-device authorization; a limited Android 9 slow-device profile with no persistent poller until proven.
- **RETAIN AS HISTORICAL:** old Grandma command queues, pairing rows, claimed instructions, obsolete build receipts; don't move these into a successor's live queues.
- **INSPECT BEFORE ANY RETIREMENT:** temporary updater lab Edge Functions, debug release APKs, old cockpit branches, archived packages. Labels like `temporary`, `debug`, `lab`, or `v0.1` do not prove redundancy.
- **NO DELETION OR MUTATION:** no repo branches, cloud functions, stored secrets, Drive files, or old commands were deleted or rewritten in this continuation.

## Recommended smallest next engineering slice (not authorized implementation)
A. Build a device-neutral connection configuration from existing approved code on an isolated candidate branch; absolutely no `grandma-s20fe` routing in any new execution path.
B. Tests: new device cannot read old jobs; old device authentication fails; status is based on fresh heartbeats; offline status is honest; report authentication rejects; updater enforces exact package/signature, no auto-install.
C. Preserve photos on S8 before any installation; perform owner-approved fresh pairing only later, with new Keystore identity and empty queue.
D. Reconcile validated source and QA receipts to established Atlas building cards / CURRENT without replacing original history.

## Specialist findings
- Gertruda/Dobby: source continuity recovered, but build and deployed-runtime continuity remain separate.
- Jerry: repo branch names, outdated README version labels and dev-APK signers can mislead; verify Gradle/manifest/package/signing for the selected version.
- Marusya: this is a *local candidate handoff*, not canonical CURRENT or a deployed change.
- Bone Smuggler: reusable secure updater + phone identity separation = candidates, not new Bone awards.
- Ray/Pumpkin: restore existing roads rather than clone the old phone; keep retired identities from claiming successor jobs.

## HOLDs
Full platform adviser scan and deeper cloud verification were previously blocked or timed out. Do not work around safety blocks. Live phone, Grandpa, device pairing, credential changes, worker restart, command replay and deletes remain unexecuted.
