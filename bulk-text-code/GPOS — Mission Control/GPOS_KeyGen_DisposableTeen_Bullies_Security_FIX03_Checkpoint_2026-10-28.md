# GPOS — KeyGen Disposable Teen / adversarial “Bullies” methods — 28 October 2026

## Beer-English result
**The brewery's stamp-handling machine was too trusting.** Two deliberately bad conditions using **only an invented throwaway key** passed in the original bridge: a readable-by-others password file (mode `0644`) and a stamping directory open to others (mode `0755`). This was a defect in the *unreleased bridge candidate*, not proof of a leak or compromise on Grandma. A protected Java-only FIX03 now refuses both, while the correctly private route still works.

No new `.py` file delivered or generated for Grandma. No GitHub, phone commands, Android installs, real private keys or source mutations to installed KeyGen. The code was compiled and tested locally under `/tmp` with original pinned KeyGen source and BouncyCastle 1.80 JARs. The test key/container was disposable and the workspace was removed after the checks.

## Precisely what was used
- Owner direction: **NO MORE PY** delivery; route through existing Donkey Laboratory / Disposable Teen, with verified Bullies if available.
- “Bullies” could **not** be independently identified as an installed autonomous GPOS component in the current Project/Library, relevant prior context or searched Dropbox. These were **adversarial QA methods performed in an isolated Disposable Teen test**, NOT a claim that separate Bullies agents executed.
- Original byte-pinned `KeyCreator.java` FIX02, original `DonkeyEncryptedBackup.java`, existing `GposKeygenEncryptedSignerPort.java`, existing disposable Java fixture, and original Bouncy Castle 1.80 JARs from protected October 24 ZIP. All hashes verified before compiling.
- **Original bridge:** `GposKeygenEncryptedSignerPort.java`, SHA256 `a31d6b11282526ff7a95c685e83e7f0b61cdc9e95e2fffa68c0f2cc3673e0939`, preserved.
- **New isolated source-only bridge FIX03:** `GposKeygenEncryptedSignerPort_PrivatePaths_FIX03_2026-10-28.java` (same Java public class name inside), SHA256 `b4552c2372d61b599ee95086da3bb9563c665222c90d1f0619e70e0c76e19b24`. Its filename is for evidence; build integration must name the compiled source `GposKeygenEncryptedSignerPort.java`.

## The actual A/B test, not an imagined PASS
1. Baseline original, correct private password files: `PASS_VERIFY`.
2. Baseline original, password file set `0644`: unexpectedly **PASS_VERIFY** — safety defect confirmed.
3. Baseline original, staging parent set `0755`: unexpectedly **PASS_STAGE** — safety defect confirmed. Staged PKCS12 itself had `0600`, but directory policy was unguarded.
4. FIX03 Java compilation: **PASS** using authentic pinned KeyGen/BC source.
5. FIX03, correct private password file and directory: **PASS_VERIFY**.
6. FIX03, world-readable password `0644`: **REFUSED (exit 41)**.
7. FIX03, world-traversable staging directory `0755`: **REFUSED (exit 41)**; no staged file created.
8. FIX03, correct private staging: **PASS_STAGE**, new stage file mode **0600**.
9. FIX03, deliberately wrong certificate fingerprint: **REFUSED (exit 41)**. First test-oracle attempt did not actually alter the fingerprint; corrected the input and then obtained genuine refusal. Do not count the mistaken run as a product failure.
10. FIX03, group-readable backup password `0640`: **REFUSED (exit 41)**.

**Focused corrected checks: 6/6 PASS**, following two adversarial baseline failures, not “six Android tests.” All source validation and Java execution were real local operations. This does not establish that external human reviewers were involved.

## Tiny surgery
- `readPassword` now requires a real regular file, not symlink, and checks the file has POSIX owner-only access (no group/other bits); fails closed when the filesystem cannot attest these permissions.
- `stage` now requires its direct parent to be a real directory with POSIX owner-only access and a new, nonexisting target. The existing `CREATE_NEW`/`0600` target behavior and original GPOSKEY1 format remain intact.
- No key algorithms, lifetime policies, passwords, UI, package identity, original Keydrainer source or LAB06 changed.

## Honest release and integration gate
- **FIX03 is not yet wired to live Lil Baker/Keydrainer.** The FIX02 adapter pins the older bridge's hash and would need a separately admitted source/manifest update. Do not send a new Python file to Grandma or silently update live relay.
- **No official Android `apksigner` native run of GPOSKEY1 bridge.** The prior October 28 Grandma test stopped at `TOOL_FAILURE_ZIPALIGN`; the source-only ZIPALIGN FIX01 was prepared but not executed. The preexisting, separate Disposable Teen original temporary-key APK v2/v3 signing test passed on October 27; that result cannot be substituted for a native FIX03 test.
- Password-protected PKCS12 staging is still flash-backed; deleting a file cannot prove secure erasure. Two external, independently retrieved encrypted backups and Owner credential/release gates remain outstanding.
- **SPIKE: SOURCE-ONLY / RESTRICT; production permanent key, signing and installation PURPLE HOLD.**

## Crew and current status
- Gertruda/Dobby **method**: preserved original and sourced pinned ingredients; not autonomous worker proof.
- Jenny/Lil Baker **engineering method**: Java-only two-guard surgical patch, no replacement tool.
- Disposable Teen / Donkey “Bullies” **adversarial method**: actual failing A/B tests and focused regression.
- Karren/Farnsworth **review method**: compared diff and refused unsupported Android/release claims; not an independent human or separate autonomous execution.
- Marusya **checkpoint**: this is an additive repair; latest installed Grandma LAB06 remains `0.6-shared-form-lab`, unchanged; no promoted production source.

**Next GPOS-only step:** admit FIX03 into the existing Lil Baker signing source selection and update the old bridge fingerprint in a protected source manifest, without producing a `.py` file for the Owner. When a qualified non-phone Android build environment is genuinely callable, perform one official bridge APK signature test under a separate approval; otherwise preserve this result without another loop.

**BONE WATCH / MINING FINDINGS:** “A private key file being 0600 does not establish private signing custody if caller-supplied password-file and staging-directory permissions are not checked.” Candidate reusable security finding; no Bone/XP awarded.
