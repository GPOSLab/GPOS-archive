# GPOS / Froggy RC15 — Owner-commanded REAL reset to the first proven v0.1 bake
**Date:** 2026-11-07 America/Toronto
**Existing CURRENT home:** `/GPOS/Production Department/APK Builder/v1-intake/RC15_Froggy_v02_Authenticated_Shelf_2026-11-04/`
**Classification:** source-side genuine rebuilt v0.2 candidate, NO live deployment, no phone run, no signer mutation, no installation. Additive checkpoint, does not overwrite canonical CURRENT or historical receipts.

## Owner instruction: clear route/recipe drift
Owner explicitly rejected recurring v0.2 source-delivery workarounds, new delivery-controller paths, and repeated manual SH/ZIP/PY downloads. Instruction is not to debug the previous second-version recipe but to **return to exact v0.1 source and its first real Grandma bake** and derive the second player version from that clean, proven basis.

## Recovered actual original, not a simulation
Existing ACTIVE Supabase `gpos-s8-cdu-test-bake-v1` v8 served an embedded immutable source ZIP and `bake.sh` used for the signed TEST v0.1 bake on Grandma. Exact originals extracted locally from the archived v8 source that matches the live function content apart from presentation trailing newline:
- v0.1 source ZIP: 68,560 bytes SHA256 `f03beeb0ae1b5b66bcfbd71753bf5ca66df12e27f54e3e9c1eebe64af9e91505`, ZIP CRC PASS, 74 source members;
- v0.1 bake script: 23,597 bytes SHA256 `1d506d9b03dab43774dc2b691f11ebd4297957f4f539f77e7e71395a0a3160aa`;
- v0.1 cloud client: 2,768 bytes SHA256 `ff465e21a7a95e877035e3404080f33ac06089f9e2b1156af5e5e92860353750`.
Known old real Grandma v0.1 staged APK SHA256 `7ec5c0bf238bb4fffdf89eb3bba9cf07b1ad94d4384c98e30333150cd2b92a04` (historical user screenshot). Never assert that v0.2 has this hash.

## REAL local source-side work this invocation
1. Built NEW v0.2 source ZIP starting with the authentic 74 original v0.1 files, not the later v0.2 bake client/recipe.
2. Reapplied only approved feature delta from previously approved v0.2 app SOURCE (4 modified files: AndroidManifest, activity_main, EqualizerPanelController, MainActivity; plus 3 added updater classes); no QueueAdapter optional cleanup or alternate fixture/staging scripts. Two historical receipts preserved with historical names, new current source-admission receipt recalculated.
3. Cloned the real v0.1 native bake shell script and modified ONLY version2 admission, Java count 19, v0.2 output names/receipts, and an explicit no-new-key gate when the original `~/GPOS/LilBaker/CDU_Test_Signer/cdu-test-only.jks` is missing. Original exact `aapt2`/`javac`/`d8`/`zipalign`/`apksigner` and libVLC/SDK35 source/caching logic retained; exclusive TEST stage, no install.
4. Cloned the v0.1 authenticated cloud client, retaining host, device credential and `/bundle`, `/bake.sh` endpoints, re-pinned hashes, bounded archive size 78, and added only `?version=2` selection to those same endpoint paths. NOT LIVE while deployed v8 continues to serve v0.1.
5. Fresh v0.2 source ZIP SHA256 `69de0f9bdc63947a25357622df93f67b95d4f068168ed016f892e8d5713f1a1d`, bake script `8b03665396c1eb1ca9c976e888f9f1dd1668ab2430e5db010ee8cc2da94fa4e0`, same-path client `536faa42ac861ee50aa174226e367b3e86872c0b2b9affa2e2072cc2edfad9c2`.
6. Native v0.1 admission Python extracted from the actual v0.1 baker executed on rebuilt extracted v0.2 source: positive PASS, file tamper/missing/version tamper appropriately refused, clean reentry PASS. Java8 compiler compiled exact approved update policy; executed 6 distinct PASS cases. Total focused 14/14 PASS. `bash -n` on rebuilt bake/client PASS. No Android compiler (aapt2, d8) available here; Android-native compilation NOT RUN.
7. Consolidated packet `GPOS_Froggy_v02_Clean_Rebase_From_Proven_v01_SOURCE_ONLY_2026-11-07.zip` 88,130 bytes SHA256 `e8e3f047def7024fdb995035808c7edfb1928783029a1944d3be1bbf6a50b6f8`; archive CRC PASS. Contains source ZIP, rebased bake and client, receipts, and reproduction/test scripts. SOURCE ONLY: NOT an APK, no instruction to the Owner to download it to Grandma.

## CURRENT status/authority: keep, supersede, park, hold, next
- **KEEP:** proven v0.1 original, stage, signer and installed/original player unchanged; approved EQ/update scope; existing Supabase host/auth and Grandma Lil Baker road.
- **SUPERSEDE for SOURCE-ONLY v0.2 candidate:** older independent all-in-one 153KB Termux v0.2 recipe, `/v02/...` experiments, and previous same-endpoint candidate that pinned the previous 94,634-byte v0.2 ZIP. Historical archives remain as provenance, not deleted.
- **PARK:** more synthetic source-only iteration without a newly diagnosed defect. No additional worker, no new controller or hosted compiler.
- **🟢:** authentic v0.1 base and v0.2 rebase 14/14 focused tests; only approved deltas.
- **🟠:** live service ACTIVE v8 is version-locked to v0.1; previously blocked deployment action remains a safety HOLD, cannot retry or evade. No authenticated v0.2 phone fetch or native v0.2 APK. Do not run v0.2 client against current v8 and call mismatch a compiler failure.
- **🟣:** Owner explicitly controls deployment/privilege changes and app installation/release.
- **NEXT qualified external action:** only legitimately approved clearance of existing cloud-deployment hold allows updating existing service to serve *this fresh rebase*, then a real authorized content SHA readback and Grandma Lil Baker native bake/TEST stage; no Owner source courier. No auto-background task is claimed.

## Specialist real effects
Jenny: diff/recipe rebuild from exact LKG; Mario/Luigi: keep original host/endpoints/auth, no live service touch; Marge: scope bound to approved EQ/update changes; Maya/Farnsworth/Donkey: 14 actual unit/admission tests and no false native PASS; Jerry/FLYPAPER: caught prior courier/misroute as Owner-raised incident (not autonomous watcher); Marusya: this record; Dobby/Gertruda/Bone Smuggler: reusable candidate only, no Bone/XP.

## BONE WATCH candidate
`SECOND_VERSION_REBASE_TO_FIRST_FIELD_PROVEN_RECIPE`: after recurring route drift, recover verified literal first-version recipe, rebase minimally with exact source digests and preserve signing/output identity instead of inventing new adapters. Dedupe with R-014F and LKG-first-build lesson before any award. No new Bone or XP.
