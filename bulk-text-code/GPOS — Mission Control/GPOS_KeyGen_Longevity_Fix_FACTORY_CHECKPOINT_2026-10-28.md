# GPOS — KeyGen/Lil Baker FIX02, 28 October 2026

**Status: actual SOURCE-ONLY FIX + real JVM acceptance; Android signing / permanent-key use / phone installation still HOLD.**

## 🍺 Beer-English

The brewery's original stamp is meant to work for 30 years. Our old inspection rule required it to have **25 years still left on the clock every time** we reopened the safe. A perfectly good six-year-old stamp would therefore be rejected. That is a longevity bug, not evidence the stamp is spoiled.

**FIX02 repairs only the inspection rule:** a recovered stamp must be **valid today**, exactly match the Owner's previously pinned alias and certificate SHA-256, be strong enough, and prove that its private key matches its public certificate. The new-stamp machine still makes a **30-year RSA-3072** stamp. We do not extend an expired certificate or silently rotate identity.

## Source continuity / manufacturing boundaries

- Existing GPOS factory and current LAB06 stay in place; no new app/factory/department, GitHub, Android install, real credentials or phone work.
- Original `KeyCreator.java` (SHA-256 `e763e660f562ae743141722281ba257bc960f61341f56b96259aeb0149580b7d`) remains untouched in prior recovered source; original Keydrainer and last-known-good signing candidate remain untouched.
- New surgical **qualified copy** `recovered_qualified/KeyCreator.java`: SHA-256 `57ffe870900005d4e63dd65ab7571296b99f667298dcd6a655460c7afbc7a1dd`.
- Existing Keydrainer derivative `gpos_keydrainer_termux_GPOSKEY1_FIX02.py`: SHA-256 `decb96ff693eeefaf42774e694504af6991cbfab18b7a6158bc752ace4b892f7`.
- The derivative's source-manifest pin now points specifically to **qualified** KeyCreator, not the old copy. Original `DonkeyEncryptedBackup.java`, encrypted GPOSKEY1 format, original Java port, and BouncyCastle 1.80 pin are unchanged. This is a staged source dependency: compile needs the files in their defined relative positions, and an authorized local execution environment.
- **Android UI source is not yet patched/rebuilt.** The qualified KeyCreator policy must accompany any later Owner-approved final KeyGen build to avoid a split between the UI and the signing adapter.

## Actual specialist work and evidence

| Existing production responsibility | Exact operation and output | Evidence level |
|---|---|---|
| Marge/Jenny — scope | Recovery longevity and safe local signing, no visual changes or broadened product work | Bounded work order |
| Gertruda/Source Fairy — cellar | Recovered and compared the original hash-pinned source, Java adapter and existing Keydrainer | Recovered real files, no autonomous Fairy run |
| Engineering/Lil Baker | Changed **only** the recovered-source policy copy and Keydrainer pin; used actual `javac` on the original encrypted backup and signer port plus pinned libraries | Compile PASS, no Android APK |
| Donkey/TASTE THE BATCH | One new targeted cryptographic regression: still-valid aged key accepted; wrong alias, pin, two passwords, expired cert and future cert rejected | **7/7 actual JVM checks PASS** (synthetic key) |
| Karren/Farnsworth — separate challenge method | 19 source/pin/permission checks plus real scoped compiler and missing-backup refusal | **19/19 PASS**; same assistant performed checks, not independent human jurors |
| Spike | Keygen's production signature, off-phone custody and installation still Owner HOLD | **RESTRICT / PURPLE HOLD** |
| Marusya | Additive artifact + hashes + exact unresolved next step | Durable checkpoint |

## Security decision: ephemeral encrypted `.p12` during signing

The existing `apksigner --ks` integration expects a PKCS12 keystore file. The current bridge produces a **password-protected** `.p12` only inside an Owner-local private temporary directory, mode `0600`; it validates the recovered fingerprint, signs with local Android tools, verifies v2 + same SHA-256, then removes the temporary files. The original GPOSKEY1 backups remain encrypted; no keys or passwords flow through ChatGPT or cloud builds.

**This is a reasonable candidate for a small, explicitly authorized Owner-local lab signing trial, not proof of production security.** The key file and a short-lived password file coexist on local storage; deletion does not guarantee forensic erasure on flash. A compromised/rooted Android9 phone or hostile app with elevated privileges could expose the signer, and Android9 is an unsupported security environment. Therefore we retain two gates: (1) Owner approves this temporary-local-file risk before use with real production credentials; (2) production custody requires two independently retrievable encrypted backups and supervised restores. Do not equate an Owner typed attestation with automatically proven physical-media independence. A verified in-memory signer path would reduce storage risk but is not implemented and is not silently substituted.

## Real runtime gaps

1. No `apksigner`, `zipalign`, `aapt` binary in this assistant sandbox. **No native Android signing, install, self-update or data continuity test ran**.
2. No real permanent KeyGen signer or two Owner-controlled off-phone backups exist in this workstream.
3. Existing LAB06 has disposable signing lineage. A newly generated key cannot generally overwrite its installed signature. Final stable package ID and first protected installation path need independent package/signature approval without replacing LAB06.
4. Native KeyGen application source must pick up the same qualified recovery policy before any permanent build. `PERMANENT_UI_ENABLED` remains Owner HOLD.
5. The external BouncyCastle 1.80 JARs and the unchanged original port/source are needed when assembling a local Lil Baker candidate; verify exact pins, don't fetch arbitrary dependencies.

## Next turn — GPOS, then Owner gate

**GPOS:** Prepare one bounded Android9 native disposable signing acceptance using the existing local Lil Baker `apksigner` path and an unsigned *new isolated-package* specimen; no user-production signer, no physical phone update. For a real permanent identity: Owner first approves key creation and custody procedure, distinct stable package, risk of temporary on-disk encrypted `.p12`, and later a separate install/update. No more old temporary-key engine loops or Termux package-manager queries.

**GPOS opinion: GREEN** for narrow repaired source and dedicated test. **Independent DM: YELLOW/ORANGE** for signing method and untested native/physical custody. **SPIKE: SOURCE-ONLY RESTRICT, production PURPLE HOLD**.

**BONE WATCH / MINING FINDINGS:** A remaining-lifetime minimum belongs to *first issuance*, not every later identity recovery; using it at recovery can break a valid long-lived signing lineage. Candidate finding recorded, no minted Bone or XP.
