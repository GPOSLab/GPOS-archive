# GPOS — Donkey Laboratory Test #2: Original Photo Organizer v0.1

**Date:** 2026-10-21 (Owner-local America/Toronto)  
**Authorization:** Owner GO — isolated original-source test with artificial images and independent verification.  
**Overall verdict:** **ORANGE / HOLD for real-photo use or promotion.** Isolated safe behaviours passed; one original unit test failed, and one file-scope boundary weakness was observed. **Not a production qualification or repair.**

## 1. Source identity, authenticity and custody

- Library original: `/GPOS_Photo_Organizer_Sacrificial_Lamb_v0_1.zip`, 21,330 bytes.
- SHA-256: `8217ebb1a248e2292f1dc30c723cf0e47ce99bc6d9b213ade4e3029e42df0f4d` — MATCH with October 20 salvage record.
- 19 ZIP entries, CRC PASS; extracted, byte-for-byte compared every source member back to original ZIP **after** testing: PASS.
- Original source never edited. Test harnesses, fixtures and log outputs live in isolated `/mnt/data/donkey_photo_test2_20261021` only. No Grandpa, old Grandma, Galaxy S8, personal photo library, key material, GitHub, Dropbox, installer, signing, deployment or production state accessed/changed.
- Runtime: Python 3.13.5; Pillow 12.3.0; Linux container, **not native Windows GUI**.

## 2. Executed tests and results

| Evidence | Actual verdict |
|---|---|
| Original unchanged `unittest` suite | **3/4 PASS, 1 FAIL** (`test_planner_holds_duplicate_risk`) |
| Independent, new fixture suite against unchanged original modules | **12/12 PASS** after correcting two mistakes in the *independent test harness*; no original-source repairs |
| Actual original CLI `app.py --scan ... --json ...` | **Exit 0 / produced JSON**; independently compared with expected synthetic image classes and byte hashes |
| 12 artificial fixture files: 10 legitimate images, 1 non-image, 1 deliberately malformed JPEG | **10 images classified, 1 skipped, 1 error reported** |
| Exact duplicates, independently recomputed from SHA-256 | **3 groups**, including two copied-image pairs and an identical image across Camera/Downloads |
| Near-similar grouping | **2 groups**; normal camera variations grouped; screenshot near-duplicates deliberately excluded |
| Review-only actions | Exact duplicate non-winners held; near-group items held; non-risk files show only `PROPOSE_MOVE` metadata |
| All scanned synthetic file content / size / modification times | **UNCHANGED** during scan and exported-report checks |
| Independent external witness (`receipt_auditor.py`) | **PASS** — no application-module import; checks original ZIP members, exact SHA groups, hold actions, file immutability, CLI output |
| Negative mutation of stored result (`PROPOSE_MOVE` substituted for duplicate HOLD) | **Detected** by separate witness: wrong held count and near risk |

**Harness transparency:** First draft harness had a Python dict-comprehension coding mistake; fixed. Second run expected only two exact groups, although the fixture deliberately used identical pixels/bytes across Camera and Downloads; independent hash audit proved three were correct. The harness expectation was corrected, **not** the original photo scanner. Final run 12/12, including preserved test-source files.

## 3. Real failures and risk findings

### FAIL 01 — Original test contract / order-dependent duplicate winner

The original `test_planner_holds_duplicate_risk` demands that the specifically named `_copy` image must **never** be labelled `PROPOSE_MOVE`. It failed because `_pick_recommended` compares technical score, pixels and byte size, but **does not implement an explicit deterministic tie-break** for byte-identical candidates. In a separate input-order probe, reversing the two equal-quality records switched which path was recommended. Important distinction: the original planner *does* hold the other duplicate, and it **does not move either file**. The filename-specific claim is currently unsupported; a product contract and deterministic/owner-driven choice need definition before repair.

### HOLD 02 — Source-folder containment: symbolic link follows external target

A disposable symlink placed *inside* the test folder pointed at another **synthetic** JPEG outside the selected folder. `scan_folder()` read it as an image because `path.is_file()` follows the link, and the image loader follows the path. No real data was accessed. This demonstrates a possible **scope-surprise risk** for real user folders with symlinked images, even if scanning remains read-only. Require explicit boundary policy and a test that verifies chosen behaviour (exclude outside-root symlink or clearly warn/ask) before permission for real-image field testing.

### HOLD 03 — Unproven real-world functionality

No test on Grandpa Windows GUI; no HEIC decoder check; no real photo corpus, semantic duplicate QA, performance load, modification journaling, reversible move/rename, undo, installation or live release. CLI success with one broken image still exits 0 but prints and exports the error count; usability acceptance not yet established.

## 4. Crew / GPOS role-method outcome (no independent agents or ceremonial FIRED)

- **Gertruda / Dobby:** retrieved the **exact original** 19-member source and verified full hash/CRC/member consistency. Also distinguished original modules from newly written disposable oracle.
- **Jerry (Mouse Hole):** uncovered true input-order tie and outside-root symlink read risk in targeted adversarial cases; no invented data-loss claim.
- **Donkey / Test Lab:** ran original 4 tests unchanged, constructed 12-file artificial corpus, executed 12 independent assertions and the actual CLI, with no production/Owner files.
- **Professor Farnsworth:** used a separate audit program which imports no application/test-harness code to recheck byte hashes, group/plan results and a deliberately corrupted test receipt. Audit PASS; confirms bounded proof, not real-world accuracy.
- **Chef:** rejects duplicate tool/system creation; original planner is review-only. No executor, extra installer, new gate or duplicate Photo Organizer project.
- **Shaun:** current cross-chat automatic crew invocation (R-014F) remains OPEN; this prompted Lab execution does not prove automatic dispatch.
- **Marusya:** actual FAIL/HOLD findings and next gate preserved in this isolated evidence report. No canonical Library or CURRENT edits claimed.

## 5. Disposition and exact next step

**PASS (bounded):** source recovery/integrity; repeated original and independent runs; classification, grouped duplicates, review-only plans, JSON/CSV/CLI reporting, image immutability and external audit.  
**FAIL:** original filename-specific duplicate test (3/4); lacks an order-invariant winner.  
**HOLD:** unsupervised real-photo scan/Windows release/automatic organisation or any source change. Symlink-scope boundary needs a policy; no destructive commands existed or ran.

**Next possible Owner-authorized source-only exercise:** propose a deterministic, documented duplicate winner/hold policy and an explicit selected-root symlink policy; write disposable regression tests *before* modifying a cloned source candidate. Keep original v0.1 immutable and preserve independent approval before any actual user-photo field trial. No automatic new task or promotion authorized.

## 🦴 Bone Watch / Mining Findings

1. **Finding:** Duplicate-safety means both the *group membership* and the *winner-selection contract* must be tested; test failures may be a broken test oracle rather than data mutation. **Socket:** existing QA / duplicate review / test-the-tester; **maturity:** bounded regression evidence, not Bone promotion.
2. **Finding:** Read-only does not imply input-scope confinement when symlinks can lead to outside data. **Socket:** existing Tool/Source admission and scanner input-policy QA; **maturity:** demonstrated lab edge-case, no new gate.

**New Bone:** 0. **XP:** 0. **Production mutations:** 0. **Owner gates:** unchanged.
