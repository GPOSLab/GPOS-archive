# GPOS Photo Organizer v0.1 — Continued GUI / Windows-readiness preflight

**Owner intent:** Continue Photo Organizer in this chat while KeyGen remains protected in its separate production lane.  
**Scope executed:** Read-only examination and isolated synthetic-image execution on Linux/Python 3.13.5/Pillow 12.3.0; GUI exercised under Xvfb/Tk 8.6.  
**Not executed:** Grandpa/Windows access, installation, production, CI, real photo scans, network transmissions or version promotion.  
**Outcome:** **PASS for isolated GUI function; FAIL for skipped-link explanation visibility; HOLD for native Windows readiness and real photos.**

## Exact source custody

- Original: `GPOS_Photo_Organizer_Sacrificial_Lamb_v0_1.zip`, SHA256 `8217ebb1a248e2292f1dc30c723cf0e47ce99bc6d9b213ade4e3029e42df0f4d`. Unmodified.
- Disposable repair candidate: `GPOS_Photo_Organizer_v0_1_DISPOSABLE_LABFIX_SOURCE_ONLY.zip`, SHA256 `612a4932ba295056fee2b69ac9a2c8380b750bad8b706458cad19163ed448d78`, ZIP CRC clean; extracted fresh for this check. No source changes.
- All scanning was restricted to generated synthetic files in isolated fixtures.

## Executed tests

| Check | Actual result |
|---|---|
| Original source-provided unittest suite on extracted repair | **4/4 PASS** |
| Prior 13 regression tests against extracted repair | **13/13 PASS** |
| Prior independent 12-test artificial photo corpus | **12/12 PASS** |
| Native Tk GUI instantiated under Linux Xvfb | PASS; **not Windows** |
| GUI scan of 4 artificial images and 3 skipped entries | PASS, 4 indexed, 1 exact duplicate group |
| GUI preview, user review label, duplicate-group inspector | PASS |
| Four exports: JSON inventory, CSV, review plan, organization preview | PASS; no move/delete executed |
| Fixture bytes and modification times | Unchanged, PASS |
| Symbolic-link scope skip in the GUI scan | PASS: external and broken symlinks reported in backend errors; external file not added to records |
| GUI visibility of each skipped-link explanation | **FAIL: interface shows only `Errors: 2`, not the explanations** |
| Independent checker (no app imports) | **7/7 PASS**, including confirmation of UI gap |
| Four receipt mutation checks | **4/4 detected**, including fake move, wrong winner, erased warnings, invented external file |
| Windows `.bat` / junctions / permissions / native display | **NOT RUN / HOLD** |

**Tester integrity:** First independent verifier attempt failed due to a mistaken receipt field (`recommended` instead of actual `recommended_path`). That was corrected in the separate verifier only. This error is NOT an application defect; earlier false start was observed and not counted as PASS.

## Specific findings / crew methods

- **Gertruda / Dobby (source custody):** original and lab-candidate source hashes verified; fresh extracted candidate reused, no source edit.
- **Donkey (execution):** original tests, regressions, corpus replay and actual Tk widget scan/review/export paths exercised on artificial data.
- **Jerry / Marge (user friction):** confirmed backend records `SKIPPED_SYMLINK` but human-facing GUI summary shows only count. Owner cannot readily tell *which* files were skipped from that summary. CLI/JSON report contains details. Recommend displaying explicit warnings or a clear inspection route; do not conceal skips or claim a full scan when some entries were excluded.
- **Tom (boundary):** skips on Linux symlinks confirmed. Windows directory junctions/reparse points are **not equivalent to POSIX symlinks**; code only tests `Path.is_symlink()`. Hostile concurrent file swapping and root ancestors were not certified. HOLD on real-photo scope protection until native checks.
- **Farnsworth (checker of checker):** separate stdlib checker read output reports and fixtures directly and detected four planted corruptions. No independent native Windows QA was performed.
- **Chef (scope):** no separate organizer, installer, external connection, architecture or release layer created.
- **Marusya (continuity):** local report and evidence only; original, KeyGen and GPOS project CURRENT remain unchanged.

## GPOS / DM disposition

**GPOS OPINION:** PASS narrow repaired-source/GUI smoke test; GUI warning transparency requires a small repair; Windows and production remain HOLD.  
**DM OPINION:** Agree. Before running against real photographs, make skipped/failure details obvious, then independently test the exact Windows reparse/junction and GUI behaviour on an authorized Windows machine using synthetic files only.

## Handoff

**NEXT STEP:** Small, separately authorized **GUI warning-visibility repair** in a disposable copy; test that a user can see *which* entries were skipped and why, and that a partial scan does not look fully clean. Follow with a supervised **native Windows artificial-image-only** validation, when authorized.

**GPOS WILL DO:** Reuse original candidate and existing Donkey Lab; no new product or team. Independently retest any actual future modification.  
**OWNER ACTION RIGHT NOW:** **NOTHING** for the completed preflight. Owner explicit authorization is required for a further source change or Grandpa/device work.  
**BLOCKER:** Native Windows acceptance cannot be proven from Linux Xvfb.  
**BONE WATCH:** Candidate lesson: non-destructive scan safety requires **visible partial-result warnings**, not only correct backend exclusion. Existing GUI/QA socket. No new Bone, XP or production approval.
