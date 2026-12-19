# GPOS Froggy RC15 — Grandma field evidence: 5/5 v0.1 MainActivity SHA matches

**Date:** 2026-11-07 America/Toronto, screenshot ~02:15. Existing home: GPOS Production Department / APK Builder / v1-intake / RC15. Field screenshot `Screenshot_20261107-021529_Termux.jpg`.

Owner executed SHA-256 per workspace for `CDUMediaPlayerTEST/src/com/gpos/mediaplayer/cdu/MainActivity.java` using the original approved reference digest `e9bd909568012cc39b944d738c38d608e548126dbf2938c90ce4c935274c5b3b`.

Actual phone output:
- `CDU_SOURCE_2NNTp6mM: ORIGINAL_MATCH`
- `CDU_SOURCE_9JDfVJ63: ORIGINAL_MATCH`
- `CDU_SOURCE_KCXPGVPh: ORIGINAL_MATCH`
- `CDU_SOURCE_PIVdjsXo: ORIGINAL_MATCH`
- `CDU_SOURCE_RLzEZSk1: ORIGINAL_MATCH`

**Scoped proof:** five manifests previously report `android:versionCode="1"`; five main activity files now match original SHA. Does NOT qualify the entire extracted tree or v0.2. No device changes.

**Next smallest read-only proof:** verify retained original `CDU_SOURCE_*/source.zip` archive SHA-256 against known first bake `f03beeb0ae1b5b66bcfbd71753bf5ca66df12e27f54e3e9c1eebe64af9e91505` (originally pinned in first authenticated client). If matches, can use verified local archive as a clean untouched v0.1 source for a separate v0.2 build scratch; still need approved 7-file feature delta delivered locally. Avoid new cloud deploy, Owner file downloads, original edits, signer replacement, or pretending source hash equals an Android APK proof.

**GPOS:** 🟢 five exact MainActivity matches; 🟡 whole tree/local archive not yet proven. **DM:** agree; stop repeated test loops after checking original archive then advance to safe local source staging. **Jerry:** avoid large commands/unnecessary repeat checks. **Marusya:** preserve exact evidence. **Bone Watch:** local original preserved 5 times, candidate not awarded/dedupe with LKG preservation.
