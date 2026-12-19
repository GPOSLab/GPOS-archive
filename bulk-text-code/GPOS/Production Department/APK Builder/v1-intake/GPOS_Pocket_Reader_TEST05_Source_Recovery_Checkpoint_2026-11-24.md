# GPOS Pocket Reader TEST05 — source recovery / continuity correction
2026-11-24 Toronto | Existing APK Builder v1-intake / Pocket Reader FIX01

**Status:** SOURCE RECOVERED AND HASH VERIFIED; previous source-unavailable HOLD superseded for this archived baseline. Owner GO for bounded modular separation and polish remains recorded; no new features or Table Reader implementation; no installation/release permission inferred. Exact installed APK identity and gesture discrepancy remain open.

## Recovery receipt
- Library path `/GPOS/Production Department/APK Builder/v1-intake/GPOS_Pocket_Reader_TEST05_OVEN_SOURCE.zip`.
- Stable Library ID `libfile_c3ff178103288191a1136fed4171063d`; backing file ID `file_00000000d98481f5a018da7607171fa9` (revalidate if version changes).
- Filename/title searches returned no hits; paginated Library metadata inventory located original. Direct listing of the intake folder confirmed it. Raw materialization succeeded (30,725 bytes). SHA-256 `c637b683c4fae04f7e0e9d1e28bca030fc55e239b512ae742dfbfb8e73663e50` matches original TEST05 field checkpoint. ZIP integrity 17/17 members OK; included manifest 14/14 listed file hashes OK. The three other members are the checksum manifest, QA geometry check and reference file; archive-wide hash covers all bytes. Original unchanged.
- Prebuild workcard `/GPOS — Mission Control/GPOS_Pocket_Reader_TEST05_FIX01_Modular_Prebuild_2026-11-24.md` also materialized; SHA256 `78640ee41b179228faa47790cb774090428f956567916ee0872651cd3e271ba4`. Its SOURCE HOLD statements superseded by this receipt; scope and protected functions retained.

## Actual source inspection
- Manifest package `gpos.pocketreader.test05`, versionCode 5, versionName `0.5-test05`, min/target API 29. MainActivity.java, ReaderGeometry.java, artwork, phone bake script and font admission helper present. No Android compile or install executed.
- `PageViewport.onTouchEvent` in MainActivity.java line 164 handles single-pointer coordinate panning and click/cancel; no scale gesture detector or two-pointer pinch scaling in this archive. Owner reports pinch works above 100% but not at/below 100%; this remains genuine reported field evidence, not a confirmed mechanism in the archived source. Reconcile actual installed version/source and gesture behavior before changing zoom logic. Do not pretend the proposed fix is a verified existing-source bug or introduce new features silently.
- Bookmark storage, thumbnail browser and temporary Anchor have separate behaviors in recovered source; group their presentation rather than deleting functionality. Find remains parked. Preserve prior print, button zoom, file opening, navigation and recovery behavior.

## Return to same workcard
Next: protected source copy, call-graph and actual module boundary inventory, extraction-only regression, then authorized polish; verify source/device identity before pinch-specific mutation and candidate baking. No need for Owner to upload this archived ZIP again or repeat GO. Native toolchain/signing/installation gates remain separate. No code refactor, APK build or tests other than source integrity performed in this recovery step.

## Jerry / Shaun / Bone Watch
Observed retrieval seam: text/title search zero results did not establish file absence. Exact parent folder metadata listing or paginated Library inventory, then raw materialization and checksum, recovered the artifact. Earlier repeated source requests imposed avoidable Owner burden. R-014F remains open; do not claim global reliability fixed. Candidate retrieval fallback for existing Cellar Before Build procedure: use metadata inventory for binary/ZIP assets when text search misses; verify actual raw bytes before declaring unavailable. Pending appraisal, no Bone or XP.
