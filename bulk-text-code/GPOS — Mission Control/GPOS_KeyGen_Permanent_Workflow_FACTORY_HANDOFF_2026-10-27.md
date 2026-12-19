# GPOS — KeyGen permanent-workflow final stretch | Existing Production Factory

**Local checkpoint:** 2026-10-27 (America/Toronto). **Authority:** Owner said “Go” to *prepare the permanent workflow using existing source and machinery*. This permits read-only recovery, source qualification and a nonsecret inventory plan; it is **not** permission to generate or export a real signing key, enable permanent UI, build/install a phone APK, change the established release signer, access personal backups, or lift Spike's HOLD.

## Practical result — no new app, no GitHub

The permanent cryptographic methods were **already present** in the recovered original `KeyCreator.java` and `DonkeyEncryptedBackup.java`. The proven `LAB06` signed **disposable** APK is `com.gpos.keymakerlab.sharedtrial`, versionCode 6. Its permanent-creation guard is deliberately `false`. The distinct historic v4 PERMANENT LAB is `com.gpos.keymakerlab.permtrial`, with separate disposable/debug signing lineage. `com.gpos.keymakerlab` and `.trial` are different potentially installed lineages; *actual currently installed package certificates/versions still need read-only confirmation*. A newly generated production signer cannot ordinarily upgrade an installed app with a mismatched signing certificate.

**Owner's previously approved direction:** KeyGen's **first** permanent signer is reserved for KeyGen itself; default **one permanent signing identity per application** thereafter; owner-supervised first use, encrypted independent recovery, original appearance/icon preserved, Android 9 support. Permanent creation, actual encrypted backups/restore, installation and final release require separate gates. Cosmetics remain outside this narrow functional mission.

## Source/provenance checks actually performed this turn

| Check | Evidence / result | Scope |
|---|---|---|
| Exact original `KeyCreator.java` | SHA256 `e763e660f562ae743141722281ba257bc960f61341f56b96259aeb0149580b7d` **MATCH** (11,652 bytes) | SHA over archived source, NOT installed DEX |
| Exact original `DonkeyEncryptedBackup.java` | SHA256 `349d877be738aa8a7796a38317ae5884682d3fc8b07fd5cad2f7894685eb7edc` **MATCH** (6,094 bytes) | Source identity only, not security audit |
| LAB06 Lil Baker FIX01 | Six embedded component blobs decompressed and SHA256+length verified **6/6 PASS** | Original builder script read-only, no native APK compiled |
| Permanent authorization | LAB06 source contains `LAB06_PERMANENT_CREATION_APPROVED = false;` and entry guard | **HOLD preserved**; UI presence is not authorization |
| AUSWEISE inspection helper | Bash syntax PASS; 5/5 synthetic CLI contract scenarios PASS (good result, invalid APK signer, mismatched package, denied package path, missing aapt) | **NOT executed on Grandma**; mock signatures not proof |
| Existing actual on-phone temporary flow | Owner's Oct 27 screenshot sequence: TEMP saved; valid password REOPEN VERIFIED; wrong password REOPEN REFUSED | Prior Owner-observed LAB06 field acceptance, not repeated |
| Official Android signing | Prior isolated `apksigner` v2 / v3 + tamper PASS in GitHub runner logs | Prior executable result, **NOT** Android install/update |
| Android 9 install/update/data preservation | **NOT TESTED** | Prior emulator preparation was blocked; no further GitHub use |

## The shortest safe existing-factory production path

1. **AUSWEISE — only new first action.** In existing Grandma Termux, read-only inspect currently installed `com.gpos.keymakerlab`, `.permtrial`, `.trial`, `.uxtrial`, `.compacttrial`, `.sharedtrial` **public** signing certificates and versions. The accompanying small `GPOS_KeyGen_AUSWEISE_READ_ONLY_Grandma.sh` uses only existing `pm`, `aapt` and `apksigner`; no file writes or network, no keys/passwords accessed. Owner can instead paste a direct one-line check with no download. Absence/permission failure => HOLD, not invented version. The command does not expose private signing secrets. Do **not** run a new build just to identify existing signer.
2. **Factory decision after identity evidence.** Use existing Gertruda/Dobby source recovery, Marge→Jenny work order and Jerry usability review, with *actual evidence-bearing* handoffs to Lil Baker. If no authorized matching existing signer exists, **do not overwrite** any installed package: prepare a new isolated stable KeyGen self-signer line for an Owner-approved first install, preserving the original, BETA, v4 and LAB06. Distinguish this from replacing the old package. If a matching signer exists, first independently verify its custody before any in-place upgrade.
3. **Custody admission BEFORE production signing.** Owner chooses a safe way to retain unique generated key password and separate encrypted-backup password (24+ characters each per recovered source; different values). No secrets in chats, screenshots, CI, logs or source archives. **Real independent destinations** (e.g. dedicated disconnected USB and an independently encrypted externally retrieved copy) and two real restores to the same public certificate are required. Earlier two-restore *single runner* tests are not proof of independent media. A KeyGen PKCS12 `.p12` and a GPOSKEY1 encrypted backup are different artifacts; neither is automatically an independent backup when merely duplicated on the same phone.
4. **One native candidate, not repeated disposable builds.** When the preceding package/custody contract and explicit build approval are satisfied, existing Lil Baker stages a minimal permanent-workflow candidate from the pinned original with its icon and Android 9 compatibility. Donkey checks real save/readback, recovery identity and failure cases; permanent feature can be enabled only by explicit Owner authorization and a separately reviewed gate revision. Preserve LKG and original build/signer continuity; never silently uninstall or upgrade.
5. **First KeyGen identity / self-upgrade proof.** With distinct Owner approval for key creation, backup custody and device installation, generate **one** stable KeyGen signing identity locally, perform two independent encrypted restorations, verify the same SHA256 public certificate, sign the initial **authorized** stable-ID candidate and a higher-version update with that **same** identity, prove Android accepts the upgrade and retains data. Wrong-signer/downgrade refusal on emulator or controlled device remains an important separate gate. No installation without approval.
6. **SPIKE FINAL GATE.** Independent Donkey/Karren/Spike receipt and Marusya CURRENT checkpoint; only after acceptance move to per-app identities for Media Player, browser, etc. No release or XP by plan alone.

## Actual smallest crew and handoff contracts

- **Gertruda / Dobby** (read-only recovery): exact archived `KeyCreator.java`, backup source, original builder and current app identity; outputs hashes and differences, not ceremonial participation.
- **Marge → Jenny + Lil Baker** (future *approved* source-only/native work): existing FIX01 code and protected originals, stable package ID/version/SDK/icon pins, explicit permissions; native work not started in this checkpoint.
- **Donkey / Farnsworth** (existing QA): only the unproven real independent-custody and self-upgrade gates; no 34/34 or v2/v3 repeated.
- **Jerry**: exactly one action per Owner phone turn, legible errors on touchscreen-impaired Grandma; no unnecessary ZIP or download.
- **Marusya + Spike**: preserve LKG, receipt and Owner HOLD; avoid claiming current GPOS runtime or independent departments executed when only source checks were run.

## WHOSE TURN — one action, not another research spiral

**OWNER:** On Grandma in existing Termux, run only the **read-only identity inventory** (the one-line command given in the accompanying chat response, no download necessary) and show the public package/version/signing-fingerprint output. No APK install or permanent key creation. If access is blocked, report the HOLD once; do not retry repeatedly.

**GPOS NEXT:** Match those observed public certificates to actual existing source/build lineage, choose the *least destructive* KeyGen self-signer bootstrap route, and present **one** coherent Owner-reviewed permanent-key custody/onboarding step. Do not ask the Owner to repeat already passed temporary-key tests.

## Opinions and continuity

**GPOS: YELLOW** (permanent source and fixed Bakery guards recovered, needed on-phone package facts still absent); **independent DM: ORANGE** (a stable production self-upgrade identity and two independent backups are not proven and cannot be inferred from a debug LAB). **PURPLE HOLD** on production signer generation/install/release.

**MARUSYA CHECKPOINT:** additive production-workflow preparation; no replacement of current governing record, original APK or previously frozen LKG, no package/signing change, no credential created or transmitted. Existing cosmetics and broader design remain outside scope. Receipt scripts are *assistants* to existing AUSWEISE, not another department or authority.

**BONE WATCH / MINING FINDING:** the first irreversible choice is a signing lineage (package ID + signing certificate + update continuity), not a new button or a simulated backup. Record candidate, no awarded Bone/XP.
