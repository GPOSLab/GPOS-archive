# GPOS Photo Organizer — Android Lineage / GUI Warning Reuse Audit
**Date:** 2026-10-21 Owner local (session may have crossed midnight).  
**Authority:** Owner `GO` for read-only APK/source provenance inspection and relevance appraisal.  
**Scope:** existing ChatGPT Library and connected GPOSLab GitHub search, static examination of four archived packages, source/hashes; no device, Grandpa, production, CI, backup extraction, app installation, signing, source or canon mutation.

## 1. Correct historical identity
The Owner explicitly corrects prior mistaken Windows assumptions: the **original Photo Organizer was Android-only**, located on the previous Grandma phone, and its phone-local installation/source was lost or has not independently been recovered. The Owner remembers designing the first icon. We have **not verified the exact original APK filename, package ID, source tree, signing identity, installed binary, version, first icon, or original feature set**. Historical existence attested by Owner is distinct from present recovered bits. Do not substitute a Python scanner, HTML prototype, or later logo for that original.

## 2. Exact evidence inspected
| Artifact | Actually verified | What it does not prove |
|---|---|---|
| `gpos_photo_organizer_android_gpos_pro_v12.zip` SHA-256 `00257dd759250962fa3ada2e9be61d360e695dc98fb53b8e3811bda759b7a6e6` | 3 ZIP members: HTML, JSON validation, PNG preview. Full CRC checks pass; JSON's claimed HTML SHA-256 matches actual HTML. Contains navigation between Home/Scan/Review/Compare/Evidence/Organize and User/Pro modes, with hardcoded synthetic counts. | No APK, AndroidManifest, classes.dex, Gradle project, Java/Kotlin, Android MediaStore/SAF scanner, real installed app or original-version provenance. `PASS_STATIC_AND_RENDER` is not app execution. |
| `gpos_photo_organizer_ui_forge_v1.zip` SHA-256 `5fc3e736f90eaf2881bb3716ad409d3d8a8855a59afa567ee59641fb097016c2` | 13 members: layout screenshots, read-only HTML prototype, route contract, responsive validation, README. CRC pass. | Not an APK or an Android scanning engine. README explicitly says no engine wiring and no file mutations. |
| `GPOS_Photo_Organizer_Sacrificial_Lamb_v0_1.zip` SHA-256 `8217ebb1a248e2292f1dc30c723cf0e47ce99bc6d9b213ade4e3029e42df0f4d` | 19 members, actual Python/Tk scanner/hash/planner source and tests; CRC pass. Prior original 3/4 retest, and later disposable fixes, separately evidenced. | Not the lost Android app, not Windows production history, no Android source or APK. |
| `GPOS_Photo_Organizer_v0_1_LABFIX_GUIWARN_SOURCE_ONLY.zip` SHA-256 `b3e73580a7e7e6c724469f6610b3ac5020a2d0298c41ab1e7ea799ba4a493e50` | 18 members, repaired disposable Python test source; GUI contains `PARTIAL SCAN`, `Warnings and skipped entries`, scrollable text, linked to prior bounded lab tests. CRC pass. | Not a change to original Android app, not an Android UI build. |

Read-only scope search: 5 `.apk` files found under recursively browsed `/GPOS` Library, none named Photo Organizer; root Library APK-name listing likewise found no Photo Organizer match. Connected GitHub `GPOSLab` default-branch code searches for `PhotoOrganizer` and `photo_organizer`, installed-repository name search `photo organizer`, and Photo-related branches in `GPOSLab/GPOS-Reminder-Dispatch` returned no matching results. **Search limitations:** GitHub code search default-branch/index coverage only, old private/retired branches and binaries may be absent; protected Grandpa rollback/large old cloud backup and lost phone not examined. No conclusion of universal absence.

## 3. Critical freshness / false-proof hazard
The v1.2 Android-styled HTML carries **hardcoded** `131 files seen / 5 exact groups / 8 near groups / ~1.9s` demo numbers and an older displayed `4/4 automated unit tests` / `ENGINE GREEN` message. It contains neither a real filesystem scanner nor a dynamic result-integration mechanism. In later real testing, the **unmodified Python original actually scored 3/4**, then **4/4 only after a disposable repair**. Therefore these rendered numbers are *historical/mockup content* and must not be surfaced as live Android telemetry, original-APK proof, or a present product acceptance result. The PNG/HTML title includes `Android`, but the package file type does not.

## 4. Applicability of the repaired warning visibility
**Reuse the user-facing principle, not the Python implementation.** For a future authorized native Android scanner design:
- Show full scan outcome (`COMPLETE` vs `PARTIAL` vs `FAILED` vs `UNKNOWN`, matching actual Android engine evidence), number of items inspected and number of skipped/failed items.
- Offer accessible 'Why were some photos skipped?' detail showing per-item reason when available; handle no-permission, unsupported format, inaccessible URI, provider error, cancellation or ambiguous unknown honestly.
- For ordinary users, keep a simple summary and detail-on-demand; for GPOS Pro, include source scope and evidence references. Do not spill private photo paths into ordinary/shared reports.
- Never mistake a successful UI action/toast or fixed fake counter for completed scan; require real Android scan result plus read-only confirmation and independent tests before app milestones move.
- Preserve owner approval before move/rename/delete; no auto-delete from duplicate ranking. Preserve first-use accessibility and small-screen scrolling.
- Python's `SKIPPED_SYMLINK` message reflects Unix/host filesystem test logic and **is not automatically an Android MediaStore/SAF warning**. Actual Android file-provider behavior must be implemented and tested separately.

**Current interface comparison:** Android-looking HTML v1.2 currently has *no* `PARTIAL SCAN` warning state or expandable skipped-entry details. The later Python `gui.py` does. This is a valid **design candidate** for Android, not yet an Android implementation.

## 5. Specialist method effects / truth states
- **Gertruda + Dobby:** recovered four distinguishable packages, independently checked actual ZIP member identities, CRC and SHA-256, disproving UI ZIP = APK equivalence.
- **Jerry / Souffleur:** caught the vocabulary/inheritance trap: `Android` on a preview and a screenshot of a fixed warning is not native Android behaviour. Proposed plain-language PARTIAL indicator.
- **Marge:** preserve normal-user summary and optional GPOS Pro evidence, rather than dumping full technical paths by default.
- **Ray + Homer:** marked old synthetic `4/4`/131-file HTML counters as display-time stale or illustrative; do not convert into fresh actual evidence.
- **Chef:** stop a duplicate Windows application lane or porting Python blindly; archive classification instead.
- **Farnsworth:** audit limitation: no original Android binary/source, no real native feature tests; artifact CRC/hash prove custody of these mockups only.
- **Marusya:** this local supplementary audit preserves the Owner's correction and exact no-mutation state, not a canonical CURRENT change or an auto cross-chat memory proof.

## 6. GPOS, DM and next handoff
**GPOS opinion:** `HOLD` for original Android APK recovery and real-phone readiness. `PASS` for bounded static archive/provenance checks. `YELLOW` for reusing a plain-language partial-scan warning pattern after native Android design review.

**DM opinion:** Agree. Prioritize recovering the original app identity/artifact from a permitted, narrow metadata search before rebuilding anything. If no Android source becomes available, a new Android implementation would be a **reconstruction project**, not a version upgrade or port of the purported original. KeyGen remains separate and untouched.

**NEXT STEP:** With a separately approved and safely scoped source-recovery search, seek original Photo Organizer APK/project *identity* (filename, package ID, artifact hash, icon lineage, code location) from existing low-risk archival indexes first; do not extract/download sensitive large backup or operate Grandpa/device without Owner permission. If not recovered, present an honest Android-only requirements/reconstruction brief based on Owner intent plus independently labelled later prototype evidence.

**GPOS WILL DO:** preserve this scoped comparison and identify exact additional authority for any remote/backup/physical-source access.

**YOUR ACTION RIGHT NOW:** NOTHING. No download/installation/device task follows from this read-only audit.

**BONE WATCH:** Candidate: immutable evidence identity vs visually convincing UI mockups, and partial-scan transparency. Both have existing freshness/QA/usability sockets; no new Bone, no XP, no new source-release authorization.
