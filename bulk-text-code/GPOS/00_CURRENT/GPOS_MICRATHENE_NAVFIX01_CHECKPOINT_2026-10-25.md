# Micrathene Browser — failed S07R and NAVFIX01 source recovery (2026-10-25)

## Honest device verdict
S07R test APK compiled, signed and delivered to `Internal storage/GPOS/APKs/TEST/Micrathene/`. It opened mobile YouTube but Owner then directly reported: Go/search crashes, unwanted intrusive on-screen controls, no functional YouTube ad removal, screen-off audio nonfunctional, and missing address-bar autocomplete. S07R is FAILED product acceptance, NOT a release, not an S02 replacement. The earlier `72/72 host tests` did not qualify Android 9 runtime compatibility.

## Confirmed causal defect and narrow repair
Decompiled independent of phone log, in S07R `SearchProvider.resolve`: `URLEncoder.encode(s, StandardCharsets.UTF_8)` binds `URLEncoder.encode(String, Charset)`, only in Android API 33+. Galaxy S8 uses Android 9 API 28. Thus query searches can throw `NoSuchMethodError`. A device crash log remains required to attribute all other Go navigation failures. Android's `encode(String, String)` overload exists from API 1. Changed query encoding to `URLEncoder.encode(s,"UTF-8")` with checked `UnsupportedEncodingException` handling. Also recovered proven S02 typed HTTP-to-HTTPS upgrade and improved URL path query/fragment matching.

## Negative and positive quality proof
- Baseline pre-fix `javac --release 8 SearchProvider.java` FAILS on the incompatible Charset overload (`Charset cannot be converted to String`).
- Corrected source compiles with `javac --release 8` and passes **80** pure Java host-policy checks including direct domains, HTTP-upgrade, HTTPS, search phrases, accents and symbols.
- `tests/run-recovery-host-tests.sh` requires `--release 8` and checks for misuse of `URLEncoder.encode(String,StandardCharsets.UTF_8)`.
- This still does NOT simulate WebView, Android 9 media, ad blocking or touch interaction.

## Qualified source bundle
- Candidate `S07R-NAVFIX01` (source-only, no APK yet, not `S08` and not the missing original S07 source).
- 22 exact files, archive SHA-256 `9ae672d9b39851eb5d20e0b1c23200146f7f897e20d10b9568929269ffa90fc8`.
- GPOS Library path `/GPOS/Projects/Micrathene/S07RecoveryIntake/NAVFIX01/Micrathene_S07R_NAVFIX01_Test_Ingredients.zip`.

## Bakery route (NO AUTO INSTALL)
- Existing isolated Supabase relay `gpos-s8-micrathene-s07r-lilbaker-v1`, **v6 ACTIVE**, readback `ezbr_sha256 3bda3d587fba9984f936827286ad77d8249f0c38bd650c6ce2cead880b979ef3`.
- Deployed payload hash matches same new 22-file archive.
- New oven script pinned SHA-256 `7af6560cd247bfb8d30e58a03380225153fef24279f34bdbee075a750a6745b3`.
- Script now runs `tests/run-recovery-host-tests.sh` **before** Android compile and uses `javac --release 8 -cp "$SDK"` for device Java compilation.
- Canonical delivery remains `GPOS/APKs/TEST/Micrathene`; release/archive/cleanup gated; package remains `com.gpos.micrathene.s07test` (S02 original `.local` protected).
- Original S02 relay verified ACTIVE v3, SHA `de88db2cda1c79ce43bb8086db99d19a9237ce4291d63f9c1b19718421a9dfc4`, unchanged.

## Explicit unresolved issues / release HOLD
No Android device/emulator compilation or runtime test has been performed for NAVFIX01. No NAVFIX01 APK is certified or installed. Actual runtime Go behavior remains unproven. Address-bar autocomplete is still missing; YouTube in-player ads are not solved by basic host blocking; screen-off playback is only experimental and not fixed; invasive control overlays and provisional launcher artwork need Art/UI Forge, genuine QA, Marge and Spike decision. Do not mark Blue Dragon, Tom, Farnsworth or Spike approved. Retain S02 as last-known-good until positive Android9 field evidence; no endless retest or cosmetic-first rebuild.
