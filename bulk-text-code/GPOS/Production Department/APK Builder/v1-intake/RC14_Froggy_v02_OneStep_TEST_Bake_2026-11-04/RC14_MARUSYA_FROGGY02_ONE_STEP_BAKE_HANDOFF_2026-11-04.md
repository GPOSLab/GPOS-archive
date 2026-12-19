# GPOS — RC14 Froggy Green v0.2 • one-step Grandma native TEST-bake handoff

Date: 2026-11-04 America/Toronto (conversation work). Home: EXISTING GPOS Production Department > APK Builder v1-intake. This is an additive TEST source-to-native handoff, **not an installed APK, signed release or executed phone run**.

## Owner authority and direction
Owner said "Okay, let's go. Finally we can do two things. Listen to music and try to prove that our key generator is doing its job." Scope: existing green Froggy player v0.1 TEST (user-confirmed installed and working) to same-looking v0.2 TEST with owner-reported missing Update button and inaccessible EQ panel repaired. Future true CDU appearance is deferred; original `com.gpos.mediaplayer` remains protected. No Owner approval to modify protected original or release production. Installation of named signed candidate still requires the Owner's explicit Android action and verification.

## Actual work
- Recovered the existing 82-entry Froggy v0.2 source ZIP `GPOS_Froggy_Green_v0.2_Updater_EQ_SOURCE_ONLY_2026-11-04.zip` SHA256 `5b6d3ad014c6611c4a4972eb406e19fc9f07d177a37f9348a3902f90f680ef6c`, original 151/151 local QA receipt, existing KeyGen offline-updater source and v0.1 Grandma bakery script.
- Read back **LIVE** `gpos-s8-cdu-test-bake-v1` Supabase GPOS Grandma Relay function version 8. It serves PINNED V0.1 source, not v0.2; re-running would recreate the wrong version. **No changes** to this remote function, credentials, existing sources, original APK, or phone.
- Created self-contained, single-file `FROGGY02.sh` (150847 bytes) with embedded exact source ZIP. It verifies bundle hash, archive CRC, all 78 exact source-member SHA/size values, package `com.gpos.mediaplayer.cdu`, and versionCode `2`. No separate ZIP or cloud function alteration is necessary for this one bounded run.
- Build script adapts the existing native Android 35/libVLC 3.7.6 `aapt2 → javac → d8 → zipalign → apksigner` route. It uses private isolated scratch; reuses existing SDK, original/private previous pinned libVLC when available, and only fetches official SHA-pinned SDK/AAR privately if absent. Preserves existing v0.2 XML alias and does **not** duplicate the old fallback alias (prevents duplicate resource definition). No permanent system modifications.
- Script refuses to generate a replacement Froggy signer; requires existing `~/GPOS/LilBaker/CDU_Test_Signer/cdu-test-only.jks` and previously staged **exact signed** v0.1 APK hash `7ec5c0bf238bb4fffdf89eb3bba9cf07b1ad94d4384c98e30333150cd2b92a04`. Requires exact publisher certificate fingerprint match between v0.1 and new v0.2, higher versionCode, launcher, libVLC JNI files. Only saves to existing `Internal storage/GPOS/APKs/TEST/CDUMediaPlayer/` and `Internal storage/GPOS/Downloads/` using verified no-overwrite/idempotent SHA copies. `INSTALL=NOT_RUN` remains.
- Real `javac/java` policy test: **8/8 PASS** (one matching package/newer/signer case, seven refusal cases). `bash -n`: **PASS**. The previously documented KeyGen v5 brittle certificate-parser failure was prevented by recognizing either `V3.0 Signer:` or `Signer #1 certificate SHA-256 digest:` output and rejecting missing/conflicting values: **6/6 isolated parser cases PASS**. Independent embedded source decode/hash/CRC/78-member admission: **PASS**. Fail-closed mock host with no TEST keystore: `EXIT=69`, correct HOLD **PASS**. These are local checks; do not claim actual AAPT2 compile or audible EQ acceptance.
- Executable native Android host is Grandma's Termux, **not available through this assistant's present tools**. Native Disposable Teen check reported `OFFLINE_NOT_CONNECTED`, `command_dispatch=NOT_AVAILABLE` (historical as-of Oct29). No native APK created or installed by assistant. No direct Grandma action authorized/executed.

## Exact file and owner step
Local script: `/mnt/data/FROGGY02.sh` SHA-256 `4f30d127a49054a6820435ce366ec80389ba2e6f8db5626379bee2f7c490c0c0` (150847 bytes). Preserve full provenance under `GPOS_Froggy_v02_OneStep_Grandma_TEST_Bake_2026-11-04.sh` matching bytes.

On Grandma, save **the single script** as `Internal storage/GPOS/Downloads/FROGGY02.sh` and copy/paste ONE hash-check + run command in Termux:

```
F="$HOME/storage/shared/GPOS/Downloads/FROGGY02.sh"; printf '%s  %s\n' '4f30d127a49054a6820435ce366ec80389ba2e6f8db5626379bee2f7c490c0c0' "$F" | sha256sum -c && bash "$F"
```

If PASS, the script prints exact APK path/hash and `FROGGY_V02_NATIVE_APK=PASS`; otherwise it prints `FROGGY_BAKE_HOLD=` with cause and does not install/replace the working v0.1. Keep v0.1 PLAYABLE. After signed output, independently inspect identity and get Owner's Android installation confirmation; compare playing music/EQ audible ON/BASS/FLAT and playlist persistence. The updater cannot yet be fully tested until a later v0.3 CDU APK signed by the **same** Froggy TEST signer is prepared with higher versionCode and user-selected in v0.2 Settings.

## Separate KeyGen proof: no conflation
Historical user device evidence: KeyGen v1 generated and locally reopened one encrypted permanent `gpos-keygen` key backup, with public certificate fingerprint `73b94ee960bf5890c2324899be063a73dd7f428b9a5f8d8d25cb189dd9b16c7b`; independent second restore and real signing through that key remain HOLD. KeyGen **app** v1->v2 Android in-place update was observed Oct30, **signed with existing GPOSKEY1 app signer** (different from in-app generated key). Froggy's v0.1->v0.2 MUST use its pre-existing `cdu-test-only.jks`; cannot be signed with a newly generated KeyGen key and update v0.1. Proving KeyGen's new key signs/install-updates requires a separately Owner-authorized test lineage or equivalent, with actual signing + verification, not just normal player update.

## Crew / actual role-method effects
- Gertruda/Ray: recovered original/source/current v8; distinguished stale v0.1 cloud source and later v0.2 source.
- Jenny/Luigi: refused duplicate v0.1 rebuild, adapted one isolated v0.2 bake with v2 source hashes/version requirements.
- Mario: checked signer/package/version and connected asset→compilation→staging contracts.
- Jerry/Chef: one-file, one-command route; avoids repeated manual ZIP and obsolete rebuild.
- Dobby: immutable manifest, bundle SHA and existing original/keystore non-write guard.
- Maya/Donkey/Farnsworth: 8/8 Java policy cases; archive exactness; fail-closed mock; native audio and install still HOLD.
- Shaun: prior R-014F routing issue remains OPEN; no magic auto-fire from a documented script.
- Marusya: source-only build-to-real-device handoff and exact next action, historical claims not inflated.
- Bone Mining: candidate reusable pattern 'preserve signer before cross-product updater; do not rebuild stale source endpoint; one file offline-admitted source'. Dedupe/appraisal pending; no new Bone or XP.

## Verdicts
GPOS 🟢 local runner prepared, source/hash/trial checks PASS; 🟠 native/tester connection not qualified; 🟣 native build/install/audio/KeyGen-new-key signing NOT RUN/Owner-gated.
DM 🟢 preserve installed working Froggy and use existing signer in v0.2; 🟡 do not confuse Android successful update with KeyGen signing-key proof.
