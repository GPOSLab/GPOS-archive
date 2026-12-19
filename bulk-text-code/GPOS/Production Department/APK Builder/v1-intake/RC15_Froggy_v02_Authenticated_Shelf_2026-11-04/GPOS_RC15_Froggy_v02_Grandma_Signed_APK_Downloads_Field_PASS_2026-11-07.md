# GPOS Froggy v0.2 — Grandma native signed APK and dual shelf, real field PASS

**Date:** 2026-11-07 08:06 America/Toronto. **Current project home:** `/GPOS/Production Department/APK Builder/v1-intake/RC15_Froggy_v02_Authenticated_Shelf_2026-11-04/`

## Owner screenshot / real phone evidence
Owner provided `Screenshot_20261107-080649_Termux.jpg` showing real Termux terminal output after direct local inspection of previously built `CDU-Media-Player-v0.2-TEST.apk`, `apksigner verify --verbose`, `aapt2 dump badging` package/version and launch activity, required APK native lib payload check, and `apksigner --print-certs` SHA-256 compared to original `cdu-test-only.jks`/`cdutest` via `keytool`, followed by hash-verified copy into both original GPOS shelves. Script prints:

```
FROGGY_V02_SIGNED_APK=PASS
VERSION_CODE=2
TEST_SIGNER=VERIFIED
GPOS_DOWNLOADS=PASS
TEST_SHELF=PASS
APK_SHA256=7212a4a6b130a6f0aba1c3f3e3578e2dfb29bb46365f9aa7000a0d6e91ab80c4
INSTALL=NOT_RUN
```

Original build APK located in `~/GPOS/LilBaker/CDU_TEST_ONE_BUN_gH2rJeOc/out/CDU-Media-Player-v0.2-TEST.apk` from Owner 07:59 inspection. New staged hash-named APK expected exactly `CDU-Media-Player-v0.2-TEST-7212a4a6b130.apk` under shared `GPOS/Downloads/` and `GPOS/APKs/TEST/CDUMediaPlayer/`, as constructed by Owner-run script.

Earlier 07:56 second launch recipe stopped safely with `BAKE_HOLD=LOCAL_BAKER_ALREADY_PREPARED`, not evidence of native compile failure. First bake had reported exit 69 and Termux stopped, but built APK remained and was verified. No APK install, launch, player functionality test, EQ functional test, multiple-file picker UI, or offline update-install flight has been evidenced yet. Original v0.1 ZIPs/workspaces and signer preserved.

## Current judgment / next action
- 🟢 Signed v0.2 APK creation and verified dual-shelf delivery complete, based on real phone output.
- 🟡 v0.2 app features are source-edited but untested natively at runtime.
- 🟣 Installation and runtime acceptance remain Owner-governed; do not claim install occurred.

**Owner handoff:** The next job is phone installation and concise app feature smoke test when Owner explicitly opts to proceed. Do not repeat giant recipe or baker. No cloud, new factory or downloads needed.

**Jerry:** Old exit 69 does not erase subsequently proven signed artifact; don't demand repeat bake.
**Marusya:** This document supplements and supersedes source-only/not-baked status within this build scope, but does not supersede protected last-known-good v0.1 installation status or gates.
**Dobby / Gertruda / Bone Smuggler:** candidate reusable failure recovery pattern: inspect retained native artifact and independently verify signature/package/hash before rebaking after late-stage failure; dedupe before promotion. No new Bone or XP.
