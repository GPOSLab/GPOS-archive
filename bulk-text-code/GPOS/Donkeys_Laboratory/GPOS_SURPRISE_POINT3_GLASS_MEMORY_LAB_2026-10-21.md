# GPOS Surprise Expedition — Point 3: Glass memory → archive survival and truthful restore

**Date:** 2026-10-21 (Owner-local, America/Toronto). **Status:** 🟡 BOUNDED DISPOSABLE LAB TESTED; not production-integrated, not a certified GPOS backup/restore, not Learning Runtime v0.5 ingestion, not Bone promotion.
**Found by:** Owner (expedition continuity); GPOS / Donkey (specific test insights).
**Existing homes:** GPOS Donkey Laboratory (specimen), Gertruda (source/evidence), Source Ferry v0.1 RC1 / Doomsday (potential future application), Shaun Reliability (gaps), existing Learning Runtime v0.5 (future prospective test when actually commissioned).

## Scientific source / analogy boundary

Microsoft Project Silica Team, *Laser writing in glass for dense, fast and efficient archival data storage*, **Nature** 650, 606–612 (published **2026-02-18**), https://doi.org/10.1038/s41586-025-10042-w. The paper reports laser-written glass storage, read/write demonstration, and accelerated-ageing data **suggesting** very long material lifetimes; it does not show a single actual object surviving 10,000 years. No glass medium was created or tested here.

**Transferable principle:** archival durability is a joint claim about (1) surviving bytes, (2) trusted evidence of which bytes are correct, (3) complete logical content, (4) compatible reading/restoration, and (5) appropriate independent copies. CRC or SHA-256 alone is insufficient to prove all of these.

## Existing GPOS machinery inspected before test

GPOS 2026-10-20 Grandma Cellar Salvage Audit distinguishes:
- **September 10 Doomsday Survival Kit v1.1:** 11,334,279 bytes; SHA-256 and ZIP CRC previously verified, 68 members; NOT a full October phone/source-state recovery.
- **Source Ferry v0.1 RC1:** original source snapshot & manifest ZIP; previous read-only inspection reported 23/23 offline unit tests pass, but installation/real Windows use not universally qualified.
- **October 13 Dropbox critical-core archive:** metadata exists; downloaded cloud-byte hash and restore are **HOLD**. Explicitly DO NOT copy/extract or claim its protected contents here.
- **Previous Expedition Point 2:** already showed that correct byte *length* is not enough to prove content integrity.

**Scope of this experiment:** Use the *actual existing Point 2 experiment report* as one benign archive member (SHA-256 `828f6a4d5da0cf4f17ea2e182b731053733c052bfb46195000106be43f3b2fcf`), plus two synthetic app/current-state files. No real protected backup, credentials, proprietary code, source repositories, cloud copy, Grandpa, or Owner device was modified or extracted.

## Test contract

Tester compares ZIP against **a separately supplied expected archive SHA-256**, a generation/version expectation, and a required logical inventory with independent per-file SHA-256. A ZIP-internal JSON manifest also records each member's size+hash. In the disposable restore test, verified files are extracted into an isolated staging directory, reread, and published to a **new unoccupied destination** only when all checks pass; an injected interruption must leave no destination and no stage leftovers.

**Trust warning:** A separately supplied hash is only meaningful if its source is trustworthy and cannot be altered along with the ZIP. This experiment does not implement cryptographic signatures, secure key custody, policy approval, anti-rollback guarantees, fsync/durability, or an atomic production restore on Windows/Android.

## Actual executed outcomes

- **22/22 baseline tests PASS** with Python warnings treated as errors (`python3 -Werror test_archive_lab.py`). The twenty-two tests include intentionally invalid inputs and three conceptual weaknesses; 22/22 is **test-expectation match**, not "every backup survived." See `evidence/test_results.json` and `evidence/final_stderr.txt`.
- Valid archive: actual prior GPOS report restored with byte-exact SHA-256.
- Corruption and short/truncated ZIP: independent archive pin detected mismatches.
- Repackaged false content: ZIP CRC still passed! Archive pin blocked it.
- Repackaged content + recalculated archive pin: separately expected *member* hashes caught changed required content.
- Correctly hashed stale generation: rejected as **old**.
- Correctly hashed but incomplete inventory: rejected as **missing mandatory**.
- Wrong internal manifest digest, duplicate member names, traversal path, oversized archive, malformed manifest: rejected.
- Corrupted first candidate + verified second: correct fallback restored to a new destination, with final readback.
- Both copies corrupted: **HOLD**, no invented recovery.
- Injected failure during stage: destination untouched, staging cleaned; later fresh restore succeeded.
- Existing destination/data present: refused overwrite.
- **Expected limitation reproduced:** if the attacker/maintainer can rewrite **both** the entire archive and ALL its supposed reference hashes, SHA-256 consistency can be made to pass false data. Stronger provenance/trust is required for adversarial tampering.
- **Expected limitation reproduced:** a fully intact, hashed snapshot missing a required APK Builder source is still not a complete rebuild package.

### Test-the-tester (mutant)

In an isolated copy, disabled the outer archive SHA comparison. **Five formerly green detector tests failed**, including corrupted ZIP rejection and corrupted-copy fallback. Original source was unchanged. See `evidence/mutation_result.json` and `evidence/mutation_stderr.txt`.

## Interpretation: what did GPOS learn?

1. **ZIP CRC PASS** verifies its internal container consistency, not the historical truth or authorization of its contents. Easy to repack with a fresh valid CRC.
2. **SHA-256 PASS** authenticates bytes **only relative to a trustworthy expected digest**; it does not establish completeness, date/currentness, creator identity, or runtime usability.
3. **Completeness is a separate gate:** maintain *required exact content/inventory* for each recovery goal. An accurate September backup cannot magically substitute for October's needed sources.
4. **At least one verified fallback matters:** do not claim two copies if both depend on the same failure/trust domain; here backup copies lived on the same disposable filesystem and this was NOT physically tested.
5. **Restore must be tested, not merely stored:** verify a staged extraction and a complete independent readback before Owner-facing `RECOVERED` claims; protect original destinations.
6. **Test-the-tester matters:** a disabled archive-integrity check was caught by the existing mutation checks, not hidden behind green labels.

## Limitations / gates still open

- This was an **isolated Python 3.13 standard-library proof** and a real prior Donkey report payload, not a test of the original GPOS Source Ferry implementation. Do not call it Source Ferry v0.2 or create a second archive product.
- No physical glass, optical reader, Dropbox actual cloud-byte retrieval, Doomsday October restore, Grandpa Windows runtime, phone install, Java/Kotlin Android integration, offsite-media separation, signing keys, recovery of original APK Builder, or restoration of live GPOS source data.
- The disposable stage-and-rename model requires platform-specific anti-race, fsync/power-failure, symlink and publication semantics before real-world adoption.
- This test suite's defensive limits are illustrative, not a ZIP bomb hardening/security certification; archive member sizes, future metadata and trust policies need independent review.
- These tests do not authorize access or copying of Owner data, expanding cloud storage, changing a production manifest, or enabling background automation.
- Learning Runtime v0.5 remains package-tested but not field-commissioned in the last verified checkpoint. **No automated learning ingestion or genuinely new-mission holdout trial completed here.**

## Exact next eligible proof

**Do not rebuild Source Ferry or Doomsday.** In an explicitly authorized *read-only, separate environment*, use the original Source Ferry's own verification rules to test one small, known-safe GPOS package through archive creation → independent digest → complete allowlist → out-of-band currentness/inventory → isolated recovery → reread. Then compare actual gaps found here. The October 13 sensitive cloud backup remains on HOLD until a separately qualified secure retrieval and privacy/provenance assessment exists.

## Existing GPOS roles — bounded

- **Gertruda:** preserve scientific source, original Point 2 artifact hash, test case identifiers and failures.
- **Dobby / Source Fairy:** later compare with existing original Source Ferry route; not a new application.
- **Donkey Laboratory:** preserve raw receipts and mutation proof, and state where simulation stops.
- **Shaun:** class error `INTEGRITY≠COMPLETENESS≠RECOVERABILITY`, detect premature GREEN claims.
- **Jerry / Farnsworth:** challenge false green wording and test-the-tester; no independent human test claimed.
- **Marusya:** project CURRENT unchanged; this note is an additive experiment, not a product release.

**🦴 BONE WATCH:** Candidate *Archive integrity is not recovery proof*; owner-led finding, exact local proof preserved; no cross-project prospective proof and no Bone/Core/XP promotion. **Next expedition Point 4: plant electrical signalling / early warnings.**
