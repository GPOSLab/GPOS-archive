# GPOS KeyGen → existing Lil Baker / Keydrainer bridge — Factory checkpoint

**Date:** 2026-10-28, Toronto. **Classification:** SOURCE-ONLY CANDIDATE / RESTRICT. **No new factory.**

## Beer-English result

The GPOS key-making brewery produces encrypted **GPOSKEY1** bottles. The older **Keydrainer** stamping machine expects its own separate GnuPG-protected key supply. We recovered both machines and built an *isolated compatibility fitting* so an Owner-pinned, recovered GPOSKEY1 can be passed to the original Android `apksigner` process, without creating another long-term key.

**A real piece of source was built and compiled; one new integration seam passed its own focused test. Nothing has been installed on Grandma. No permanent key was generated. This is not yet a production-qualified signer.**

## Source/permission record (AUSWEISE + CELLAR BEFORE BUILD)

- Owner directive: continue the existing KeyGen using actual GPOS Production Cycle, selected crew and independent review—not solo, no GitHub. Does not authorize generating/signing with real production credentials, device installation or release.
- Recovered original `KeyCreator.java` and `DonkeyEncryptedBackup.java` from existing October 24 KeyGen source ZIP. Exact SHA256: `e763e660f562ae743141722281ba257bc960f61341f56b96259aeb0149580b7d` and `349d877be738aa8a7796a38317ae5884682d3fc8b07fd5cad2f7894685eb7edc`, matching prior October 27 checkpoint.
- Recovered original Keydrainer from GPOS Library: `gpos_keydrainer_termux.py`, SHA256 `cfbc61f9dc6c8eb8ea5e2cac1b458ae6e544db7cf50fe7c4e41597ed22567770`. **Original untouched**. It uses GnuPG AES256 encrypted `.p12.gpg` backups, not GPOSKEY1, and its `create` path would generate a new signer rather than consume KeyGen's first permanent one. Existing script's real production readiness on current S8 is NOT independently verified.
- BouncyCastle 1.80 libraries recovered from protected original archive and SHA256-pinned. No network retrieval.

## Correct existing factory relationship — smallest sufficient crew

| Production responsibility | Evidence-bearing operation actually performed | Result / honest limit |
|---|---|---|
| Marge → Jenny, bounded work order | Narrow technical slice: preserve original KeyGen/LAB06, no UI change, add original GPOSKEY1 compatibility to **existing Keydrainer**; define `enroll-gposkey1` and `sign-gposkey1` as separate Owner-controlled gates | SOURCE-ONLY |
| Gertruda / Source Fairy cellar method | Recovered and hashed exact KeyCreator, Donkey backup, original Keydrainer and BC jars | Source provenance PASS; **no autonomous Fairy worker run claimed** |
| Engineering / Lil Baker method | Add `GposKeygenEncryptedSignerPort.java` using original `KeyCreator.recoverPermanentBackup`; derive `gpos_keydrainer_termux_GPOSKEY1_FIX01.py` without changing original; Java compile with actual pinned dependencies | JAVA SOURCE COMPILE PASS; Android native signer **NOT RUN** |
| Donkey Laboratory / TASTE THE BATCH | One new synthetic integration specimen through original GPOSKEY1 recovery → `verify` no-P12-output → `stage` 0600 protected P12 → wrong identity/password refusal | **11/11 focused JVM checks PASS**; no real Owner key, no physical phone |
| Team Karren / independent safety challenge method | Separate Python source/guard inspection and negative gates: original hashes, protected packages, public alias/pin, refusal without custody, refusal to use old `create` for KeyGen | **12/12 checks PASS**; written by same assistant, **not an independent human jury** |
| Lil Baker ↔ Java plumbing | Actual Python helper compiled authentic Java classes and called the Java port; bad input exited 41 before signing | COMPILATION and FAIL-CLOSED PASS; no official Android `apksigner` runtime |
| Farnsworth / security review | Challenged the unmodified product's long-term restore rule and temporary-key staging technique; see HOLDs below | **RESTRICT / HOLD**, not production approval |
| Spike / release check | No Android9 install/update test, no independent real-media custody; preserve Owner HOLD | **PURPLE HOLD** |
| Marusya / continuity | This dated source-only additive receipt and exact SHA manifest; previous LKG and installed LAB06 unchanged | DURABLE handoff prepared |

Names refer to **GPOS methods and responsibility lanes** applied to real artifacts. Do not imply live autonomous character execution or multi-person independent certification.

## New source wiring and safety behaviour

1. `enroll-gposkey1`: accepts a **new KeyGen-only stable package identity**, the alias and public SHA fingerprint the Owner obtained independently, and TWO encrypted GPOSKEY1 copies retrieved from off-phone locations. Runs original JDK recovery/pin verification against both; **no P12 written in verification mode**. Records **Owner-attested** custody only after exact typed consent. Old installed package IDs are explicitly forbidden.
2. `sign-gposkey1`: only after the enrollment receipt exists; checks the unsigned APK's package and positive versionCode, refuses already-valid signed APKs and existing output, and requires explicit typed signing consent. A transient **password-protected** PKCS12 is staged inside private owner-local temporary storage, passed to the original Termux `zipalign`/`apksigner`, and deleted by temporary-directory cleanup. Result must verify Android9 v2 signature and match the pinned public certificate. No install or release.
3. The existing old `create` command is forbidden for `com.gpos.keymakerlab...` in this **derived** candidate: the first real key must be made in KeyGen, not generated a second time in Keydrainer. Existing Keydrainer original is untouched.
4. The Java source port is deliberately PINNED by SHA256 in the derived Keydrainer. Original KeyCreator and backup classes have independent exact pins.

## Independent challenge / unresolved HOLDs

**HOLD A — important longevity bug in ORIGINAL source:** `KeyCreator.recoverPermanentBackup()` demands that the certificate have **at least 25 years remaining** at recovery time. Because the key is initially made for 30 years, a healthy backup could start being refused about five years later. This is distinct from the bridge and should be surgically reviewed before relying on keys for decades. **No silent change to original cryptographic acceptance policy was made.**

**HOLD B — protected key on local flash:** current Keydrainer works through `apksigner --ks`, requiring a short-lived password-encrypted PKCS12 on owner's local Termux filesystem. It is 0600, inside a private temp folder and deleted after, but filesystem deletion does not prove forensic erasure on flash. A reviewed in-memory Android `apksig` signing approach may be stronger, but is **NOT** implemented or claimed. Keep this port SOURCE-ONLY until threat model acceptance.

**HOLD C — independent custody**: two paths and Owner's attestation are not automatically independent custody. Real USB/cloud recovery proof is a separate supervised gate.

**HOLD D — actual APK proof**: no `apksigner` executable in this assistant sandbox, no native signing or Android9 update acceptance in this turn. Nor are the original application's signing certificate and proposed new stable package approved. Only a distinct stable KeyGen install line can be considered if existing signer continuity cannot be proven. Do not overwrite LAB06.

## What was NOT done

No GitHub (CI, Actions, branches), Supabase changes, live phone access, real permanent key generation, KeyGen UI unfreeze, APK build/sign, installation, public private key content, automatic delivery or release. No Original, v4, BETA, LAB06, Keydrainer or Lil Baker LKG overwritten. No invented PASS, Bone or XP.

## Next precise action — GPOS TURN, not Owner

Apply a separately reviewed, minimal repair to the *long-term recovery policy* while protecting the original source and hash trail; review whether the temporary encrypted PKCS12 staging policy is acceptable for Owner-local Android signing. **Do not** ask Owner to repeat temporary-key tests or Termux package queries. If admitted, stage **one** qualified native signing run through existing Lil Baker under the necessary separate signing permission, then return for actual independent backup and installation gates.

## Verdict

**GPOS: GREEN** for actual source recovery, Java integration and source QA; **YELLOW** for the overall KeyGen-to-Bakery connection (APK signing unexecuted). **Independent DM: ORANGE** owing to long-term recovery expiry and encrypted-key staging policy. **Spike: SOURCE-ONLY RESTRICT / production PURPLE HOLD.**

**BONE WATCH / MINING FINDINGS:** (1) real `GPOSKEY1`/GnuPG interface incompatibility explains the broken handoff; (2) 25-year-remaining restore test can lock out a valid 30-year signer approximately five years after creation. Candidate findings only, no Bone or XP awarded.
