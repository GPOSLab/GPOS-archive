# GPOS Key Generator — 2026-10-24 Donkey / Pocket Bakery LAB04 v02

**Status:** 🟢 source packet integrity and JVM permanent-flow test PASS; 🟡 native LAB04 APK / Android9 permanent UI / external custody HOLD; 🟣 production signer, installation, release Owner HOLD.
**Scope:** New isolated supplementary laboratory checkpoint. Original v3, installed beta, signers, GitHub repository and production apps unchanged. Nothing installed, purchased, remotely fetched or deployed.

## Original checkpoint preserved

- Verified actual Samsung Galaxy S8 Android9 Key Maker BETA v0.2 (separate ID) achieved 13/13 supervised acceptance on 2026-10-19, including temporary save, fresh app restart, password acceptance/refusal and certificate fingerprint. This is **not** permission to treat permanent-key UI as tested.
- Original v3 MainActivity preserved with `PERMANENT_UI_ENABLED=false`. The LAB04 patch targets a separate debug/lab flavor and ID `com.gpos.keymakerlab.permtrial` versionCode 4. The 22 original project pins are referenced but the full source tree is not in the packet.
- Preexisting `GPOS_Key_Generator_v4_LAB04_Pocket_Bakery_Termux_2026-10-23.zip` 20-file offline checksum PASS and its four synthetic source-patch contract assertions PASS. No actual native compile.

## This session's actual changes

1. Created new **LAB04 OfflineSafe v02**, derived from the original Owner Library LAB04 packet, no overwritten original files.
2. Removed launcher `--allow-androidx-download` default. Offline by default; only an exact explicit one-run `KEYGEN_ALLOW_ANDROIDX_DOWNLOAD=I_APPROVE_ONE_OFFICIAL_ANDROIDX_FETCH` permits the existing bounded official AndroidX fetch method. No download was requested or performed.
3. Included only two ORIGINAL exact-source Java core classes for lab QA (not a full Android app): `KeyCreator.java` and `DonkeyEncryptedBackup.java` from Owner Library `GPOS_KeyGen_JDK17_Core_Verification_2026-10-23.zip`. Git blob pins `e89e7b5da66df963df6d7ff147a5fafffa2bbb45`, `0d509fa859309be6a4a1b0c914a25ff7f067ecac` matched.
4. Added a bounded `qa/run_v4_disk_smoke.sh` for `javac --release 17` + bundled BC 1.80 Java jars, exercising actual 3072-bit permanent-key generation and real local filesystem close/reopen.
5. Added standalone source-patch regression verification and fail-closed missing-project preflight receipt. No installed Android tools required for these offline checks.

## Executed evidence

- `python verify_packet_offline.py` — **PASS 29 files** after v02 pack assembly.
- `python test_lab04_patch.py` — **PASS four synthetic contract cases** (exact gated patch, duplicate denied, changed source denied, wrong manifest ID denied).
- `bash -n run_KEYGEN_LAB04_ONCE_termux.sh` — **PASS**.
- Offline-only launcher assertion — **PASS**, no implicit `--allow-androidx-download`.
- `bash qa/run_v4_disk_smoke.sh` — **PASS 17/17** using Java21 runtime / compiler targeting Java17, BC1.80 and synthetic disposable secrets. Demonstrated two separately saved/reopened encrypted disk files, pinned alias/fingerprint match, RSA3072 certificate, >25yr validity, restored PKCS12 key, and SHA256withRSA signature proof on both; wrong outer/inner passwords, tamper, alias and fingerprint mismatch refused; deleted second copy detected. Ephemeral files deleted, no real Owner key generated/persisted and no key bytes included in receipts.
- `python build_keygen_lab04.py --project missing --out isolated --preflight-only` — **expected HOLD exit69** `FULL_KEYGEN_PROJECT_NOT_FOUND`, writes honest PACEMAKER JSON and makes no network calls.
- ZIP archive CRC check **PASS**. New packet SHA256: `9a749cb29fab037f221532d5f0cb00ea20bc8ca58e4bf06eb7261a5e4a8e65a8`, size 7,252,810 bytes.

## Not proven / hard boundaries

- Complete pinned original v3 Android source tree **not available in this session**. The included Java subset only supports the lab crypto proof.
- This environment lacks approved official Android SDK35 platform `android.jar`, AAPT2, D8, zipalign, apksigner and AndroidX documentfile AAR; native `LAB04` APK **NOT BUILT**.
- Android UI, SAF document picker/copy reopen, phone install/runtime, orientation and damaged touchscreen **NOT TESTED for permanent LAB04**.
- Both disposable copies were on the same filesystem; this **does not** satisfy independent off-device backup storage or restore.
- No real permanent key, owner/private signer, production PKCS12, GitHub Actions run, API spend, Dropbox write, phone modification or authorized release.
- Historical 6/10 product milestones remain **6/10**; do not upgrade based on this narrower lab PASS.

## Next smallest product work

1. Recover the exact pinned 22-file original v3 source via the smallest qualified **read-only** source route (GitHub only as last-resort backup, no CI runs), preserve provenance.
2. Confirm Android SDK/API35 toolchain + AndroidX AAR on an already qualified workbench. Do not install on phone or buy/build tooling without separate Owner approval. If absent, honest HOLD.
3. ONE native LAB04 build in isolated disposable environment, then targeted real Android9 permanent-flow test with only synthetic key material, no Owner signer. Keep icon continuity and screen-usability scenarios in applicable UI QA.
4. Independently verify actual off-device backup custody and signatures before any real production key commission. Owner controls final signer/release gate.

**Character QA / roles:** Maya scenario generation applied to missing second copy and interrupted/partially inaccessible screen; Kirill Owner Stress applicable to rapid repeat requests at UI runtime (NOT run on Android LAB04); Jenny/Source Fairy source pin check; Donkey/Test Fairy actual local JVM test; Jerry false-green/recovery wording and network opt-in; Marusya scoped continuity; Dobby/Gertruda/Bone Smuggler dedupe/reuse candidacy. No claim of independent autonomous people or actual phone QA.

**GPOS:** 🟢 meaningful core proof and safer packet; 🟡 native build and custody incomplete. **DM:** agrees, no additional speculative rebuild loops. **🦴 BONE WATCH / MINING FINDINGS:** existing reusable principles upheld: true disk post-save authenticated recovery; preserve provenance; explicit network permission; source-only PASS ≠ Android/device/release PASS. No new Bone IDs or XP.
