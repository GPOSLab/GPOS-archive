# GPOS Key Generator — LAB04 source gate / 24 October 2026

**Donkey Test #1 / SOURCE FAIRY + TOOL005 + Jenny:** 🟢 Remote source truth located and verified. **Android native build:** 🟡 HOLD. **Production permanent signer/install:** 🟣 Owner HOLD.

## Real evidence, not a new product or new factory

- GitHub read-only immutable commit `d03750cb2c6ee2433bb88bd8c1c33dd1872a1ea3` exists. Its complete Git tree has 189 entries and is not truncated.
- Compared all **22 protected GPOS Key Maker file paths/blobs** against `SOURCE_PINS.json`: **22/22 exact match**, 0 missing or changed. The full original source has **not** been copied into this sandbox or included in the LAB04 ZIP.
- Actual `MainActivity.java` at this commit is 45,828 bytes, Git blob `9151d2d9e8b9152f58081a6565b4ac27c242c71f`. All **four** LAB04 string rewrite anchors appear **exactly once in the actual source**. The actual Python patch was previously tested only on synthetic fixtures, not this fully recovered file; this is source-anchor verification, not a compiled application.
- The real source tree contains the expected 15 main Java classes plus LAB03 activity. Read-only import inspection found BouncyCastle and AndroidX DocumentFile, not unexpected direct AndroidX Core source imports.
- Current `release-readiness/owner-hold.json` at that exact commit remains `OWNER_HOLD`; all production signing, permanent key, backups, release/distribution and physical-phone changes are unapproved.
- LAB04 OfflineSafe v02 from the preceding session remains intact; its 17/17 **disposable JVM disk/cryptographic** tests previously PASSED. No repeat needed.

## Exact blocker

This sandbox has Java/Javac/keytool but **does not have the locally restored complete Android project, official Android SDK35 android.jar, AAPT2, D8, zipalign, apksigner, or AndroidX documentfile AAR**. Network DNS to raw.githubusercontent.com fails here. No packages installed, no toolchain remotely downloaded, no GitHub Actions jobs launched, no Android package compiled or phone changed. The source is **not lost**, just not staged in this build environment.

**Next qualified operation:** use the existing `stage_source_ONCE_termux.sh` only on an already authorized workstation with source-network access, or recover an existing verified checkout there; verify 22/22 SHA pins and complete toolchain; one `--preflight-only` followed by a single bounded LAB04 build when green. Do not use real Owner signers or keys. Preserve Galaxy S8 BETA 13/13 existing PASS and all release gates.

**Maya:** present scenario and acceptance coverage; **Kirill:** repeated/hostile tap pressure to be executed on actual LAB04 runtime (NOT RUN). **Jerry:** original source remote ≠ usable locally; no fake native GREEN. **Marusya:** this is a scoped lab checkpoint, not canonical replacement. **Dobby/Gertruda/Bone Smuggler:** dedupe source recovery finding; no new Bone/XP.

**GPOS OPINION 🟡:** Proceed when source and official build prerequisites share a qualified workbench; do not waste CI quotas. **DM OPINION 🟢 on direction, 🟡 on native readiness:** agree; stop this environment at evidenced blocker.

### 🦴 BONE WATCH / MINING FINDINGS
Candidate: one immutable-commit Git-tree verification of all source pins before expensive clone/build. Reuse existing Source Fairy/TOOL005; no new framework or Bone promotion.
