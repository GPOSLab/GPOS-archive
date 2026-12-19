# GPOS Froggy RC15 — Grandma on-device retained local source field evidence

**Date:** 2026-11-07 America/Toronto; Owner screenshot `Screenshot_20261107-020933_Termux.jpg` in this conversation.
**Home:** Existing `/GPOS/Production Department/APK Builder/v1-intake/RC15_Froggy_v02_Authenticated_Shelf_2026-11-04/`.
**Classification:** New real phone read-only evidence; not an APK compile, not verified source authenticity, not a deployment or install.

## Actual result
User ran `ls "$HOME"/GPOS/LilBaker/CDU_SOURCE_*/CDUMediaPlayerTEST/AndroidManifest.xml 2>/dev/null || echo LOCAL_SOURCE_NOT_FOUND` on Grandma Termux. Output listed **five** AndroidManifest.xml paths under `~/GPOS/LilBaker/CDU_SOURCE_*/CDUMediaPlayerTEST/`; shell returned to `~ $` prompt with no `LOCAL_SOURCE_NOT_FOUND`. This proves five such local source workspaces existed as of that screenshot, **not** which app version or whether their content matches the approved original v0.1 source. The `FROGGY_HOLD=SOURCE_FILE_NOT_FOUND_OR_UNSAFE` line above it is history from a separate failed Owner Downloads-file recipe command; it was not emitted by the current source-discovery command.

## Correct next step and authorities
Check each retained workspace's `android:versionCode` via read-only `grep -H -o 'android:versionCode="[0-9]*"' "$HOME"/GPOS/LilBaker/CDU_SOURCE_*/CDUMediaPlayerTEST/AndroidManifest.xml`. On subsequent evidence, verify the selected source against original source-file manifest/known-good SHA, use a separate exclusive scratch working copy, then determine how the seven approved changed/added v0.2 feature files can reach Grandma without cloud deployment or repeated Owner file courier. Do not assume v0.2 features are already present. Do not delete/overwrite, install, deploy or touch existing signer.

**GPOS verdict:** 🟢 GREEN local source workspace presence, 🟡 YELLOW version and provenance pending. **DM verdict:** agrees and cautions against equating existence with validated v0.1 or v0.2 baseline.
**Jerry:** No return to cloud deployment or manual Downloads troubleshooting. **Marusya:** Preserve screenshot provenance, keep previous deployment HOLD distinct.
**Bone Watch:** plausible reusable finding that v0.1 native bake left persistent source directories; earlier unverified inference now confirmed for presence only; dedupe, no Bone or XP.
