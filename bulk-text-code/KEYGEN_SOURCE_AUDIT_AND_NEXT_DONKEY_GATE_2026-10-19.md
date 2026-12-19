# GPOS Universal Key Generator — source audit / next Donkey acceptance gate
Date: 2026-10-19 (Toronto)
Status: SOURCE AUDIT ONLY. Android runtime test NOT executed in this turn. 6/10 product gates (60%) unchanged. Owner production HOLD intact.

## Evidence identities
Repository: GPOSLab/GPOS-Reminder-Dispatch
Branch: gpos-key-maker-android9-https-session-v01
Proven preceding CI run: 39196746369. Archived source checkpoint identifies CI-tested SHA c459b05a7b08b54d5fb178eb9368a374bf92b4f2.
Source reviewed: MainActivity.java, KeyCreator.java, LabUpdater.java, DonkeySignedHttps.java, release-readiness/owner-hold.json, GPOS_UNIVERSAL_KEY_MAKER_CURRENT.md, GPOS_ANDROID9_HTTPS_SESSION_DONKEY_LKG_2026-10-19.md.

## Read-only findings
1. MainActivity creates a temporary encrypted PKCS12 using KeyCreator.makeTemporaryKey and ACTION_CREATE_DOCUMENT, then writes to ContentResolver.openOutputStream(uri, "w"). It does NOT reopen the persisted document URI and verify the bytes and PKCS12 password/key entry post-write. A green SAVED message establishes output-stream write success, not post-storage recovery.
2. KeyCreator.makeTemporaryKey generates RSA-3072 with SecureRandom, stores PKCS12 under alias and tests reopening the in-memory serialized PKCS12. Wrong-password/document-provider recovery are not shown as Android end-to-end tests in this source.
3. No broad file permissions are visible in these Java paths, but manifest and runtime permission assertions still require explicit test before saying this is verified across all variants.
4. DonkeySignedHttps pins origin https://10.0.2.2:8765, an emulator-host fixture. This is not an actual phone-reachable production HTTPS URL. Manifests and public verifier from disposable fixture are not permanent credentials.
5. owner-hold.json sets release_enabled=false, production_distribution_approved=false, permanent_key_generation_authorized=false, physical_phone_modification_authorized=false. No gates changed.
6. Current production checkpoint explicitly prioritizes Android document-picker export/save/reopen, wrong-password refusal, and least-privilege permission validation ahead of additional updater mocks.

## Donkey test prescription — next bounded build (NOT RUN)
- On disposable Android emulator, use UI to name an app, enter a >=12-character test-only password and confirm it.
- Tap CREATE TEMPORARY KEY; verify Android ACTION_CREATE_DOCUMENT picker and save a `.p12` to an isolated test provider.
- Close/reopen the persisted file via ContentResolver; prove exact byte count, PKCS12 load and alias/private-key entry under the correct password, and compare certificate SHA-256 with the app's displayed fingerprint.
- Try a wrong password and require denial, without leaking private material or falsely reporting success.
- Cancel the document picker and verify no leftover accessible temporary key; simulate failed output stream and ensure no SAVED state.
- Inspect manifest permissions and actual app runtime permission prompts for broad storage permission absence.
- Confirm saved file location and document-provider behavior, app pause/resume and device rotation where practicable.
- Record emulator API level, build revision, test logs, file hash, screenshots and exact PASS/FAIL outcomes, and pass to independent QA.

## Safety gates
Do not generate permanent release signers, modify Owner's installed apps, deploy public HTTPS endpoints, promote disposable fixture keys, or declare physical-phone acceptance. Any key created for tests must be disposable, locally scoped and excluded from public artifacts.

## Opinions
GPOS: YELLOW / proceed to bounded document recovery test, PURPLE owner release hold.
DM: Agree; verifying output-provider recovery is higher-priority than another emulator updater demo. UI SAVED may be technically true but misleading without persistent readback.

## Crew
Donkey: test plan and evidence gates. Jerry: SAVED wording and recovery confusion. Marusya: this source audit record and next handoff. Tom/Spike: signing and release holds.

## BONE WATCH / MINING FINDINGS
Candidate: In-memory PKCS12 reopen success is not durable SAF document recovery. Test the exported bytes from the same provider URI before promoting file-save reliability. No Bone ID or XP assigned.
