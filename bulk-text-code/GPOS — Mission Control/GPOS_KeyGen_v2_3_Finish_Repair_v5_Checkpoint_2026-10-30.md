# GPOS — KeyGen v2.3 finishing repair checkpoint

**Date:** 2026-10-30 (Toronto)  
**Workstream:** Existing KeyGen / Lil Baker / GPOS Grandma Relay  
**Scope/authority:** Owner said GO to repair the existing finish procedure and perform controlled TEST signing verification. NO authorization to install v2, uninstall v1, rotate keys, replace encrypted permanent-key backups or release to production.

## Owner-observed real-device evidence before repair

- Grandma S8 Termux found three existing unsigned KeyGen v2 APK candidates under `~/GPOS/LilBaker_KeyGen/runs/`: `PERMANENT_2ghw90qy`, `PERMANENT_3bggiywp`, `PERMANENT_7t5u8a8l`.
- Owner's phone SHA comparison showed all three have identical named ZIP-entry content fingerprints: `734da2c6fe802d616a3fb72c54d3d2b9522b0e17ebb0eb71063e4044c7d53514`. Whole APK hashes differed, consistent with non-payload ZIP differences. This does not independently prove source reproducibility.
- `aapt2` showed package `com.gpos.keymakerlab.permanent`, versionCode `2` on visible candidates, internal versionName `2.0-permanent`. This does not independently define the source recipe revision `v2.3`.
- `apksigner verify --min-sdk-version 28 --print-certs` verified archived v1 APK, exited 0, and printed public SHA-256 signer `348479c5ba76cf3da522433c157fc4a02317b7461a57ccd5d73888185183ecc7` under label `V3.0 Signer:`.
- `keytool -list -v` accessed Owner-local keystore `GPOSKEY1_RELEASE_v1.p12` using existing Owner-local password file, without password transcription. Its public certificate SHA-256 matched archived v1 APK: `348479c5ba76cf3da522433c157fc4a02317b7461a57ccd5d73888185183ecc7`.
- Actual Android-installed v1 certificate remains **unverified**.

## Narrow cloud repair (completed and read back)

- Existing Supabase project: `GPOS Grandma Relay`, project `jovkiokgorpwfblcmyce`.
- Existing authenticated function: `gpos-keygen-v2-source-shelf`, **v4 -> v5**, ACTIVE.
- Previous provider v4 bundle SHA-256: `8aa34d7cec8eb95c2d6e9f65cb024000636d4f726b611e5df3424dffb4083c75`.
- New provider v5 bundle SHA-256: `a29e790c9df884870bd5b68e6fc6f1efa06f1f753330ce61671242cc47e34ea9`.
- Only the `/v2-finish` script and its advertised source SHA-256 header were changed. Existing `/v2-source` and `/v2-bake` source pins are unchanged; existing S8 Hands device authentication and `verify_jwt=false` configuration preserved (function enforces its own stored device-secret authorization).
- Current delivered finishing script length **5,612 bytes**, SHA-256 **`f8a687e860ca2f2bcfa0ca8a12fb34d56eb93368c7ee5f387a3e1c71ed90efe9`**, independently re-hashed from deployed source readback.
- Script requires **exactly three expected unsigned run paths** and rechecks all named ZIP entries against each other and against the observed combined fingerprint; rejects extra/missing/changed/duplicate-entry candidates. Selects the witnessed `PERMANENT_3bggiywp` candidate explicitly, subject to all checks.
- `apksigner` public certificate parsing accepts `V3.0 Signer:` and `Signer #1` labels, checks a 64-character hex digest, and rejects conflicting multiple certificate outputs. Archived v1 certificate fingerprint pinned to Owner-observed value. Existing keystore certificate must match before signing.
- Script retains no-rebuild/no-install, no-overwrite TEST staging, local secret custody, temporary signed candidate cleanup, original v1 APK protection and hash/manifest checks.
- Cloud original v1 bakery `gpos-s8-keygen-lilbaker-v1` remains ACTIVE v16, SHA-256 `64cadef39bec73cfc1d158d9a6ee674d3ebcef6bd3caf30f10a2073c9a9a4341`.

## QA qualification and limits

- Local isolated fixture tests: 4/4 ZIP-entry-content comparisons, 4/4 cert-parser examples PASS. Bash PATCH snippet syntax PASS. Full deployed Bash script has not been executed on Grandma.
- Provider deployed v5 source readback: correct finish hash, correct fixed markers and routes, v1 bakery unchanged PASS.
- **Not verified:** authenticated real-phone `/v2-finish` fetch, SHA256 pin and `bash -n` on Termux, completed native finish signing, signed TEST APK staging, Android-installed v1 signer equality, in-place upgrade/data retention, functional QA, Spike release.
- **Gate:** v2 installation/release **PURPLE HOLD**. No password/private key bytes included here.

## Next practical action

Owner executes the single pinned authenticated Termux launcher provided in Mission Control chat, capturing either `GPOS_V2_TEST_BUN=SIGNED_AND_STAGED` or exact `GPOS_V2_HOLD=...`. If staged, perform separate read-only installed-v1 certificate check and await Owner install approval before attempting upgrade. No more rebuilds or ZIP juggling.

## Crew and learning

- **Jerry:** avoid repeated commands and unnecessary password prompts; distinguish signer certificate parsing errors from actual cryptographic mismatch.
- **Marusya:** this is the new shelf v5 checkpoint; supersedes v4 finish route only, not installed v1, old v1 bakery or other project sources. Existing Library's prior `GPOS_KeyGen_v2_3_Signer_Repair_Receipt_2026-10-30.md` is historical for the finish route.
- **Dobby, Gertruda, Bone Smuggler:** candidate reusable learning: permit exact known duplicate build candidates only after deterministic ZIP-content verification and original signer identity checks. No Bone ID or XP awarded.
