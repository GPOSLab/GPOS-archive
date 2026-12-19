# GPOS Universal APK Builder 1.0 — RC7 cellar reconciliation: EXISTING R&R APK proof

Date: 2026-10-21. Existing GPOS Production Department, original Universal APK Builder 1.0 branch `gpos-universal-apk-builder-v1-intake-lab`. This is a bounded source/readback investigation and continuity correction, **not RC8 compilation**, a new factory, or a reopened approval gate.

## Why this matters

RC7 correctly recorded that **no APK was compiled in the RC2–RC7 Universal APK Builder intake branch** and that its disposable container had no installed Gradle/Android SDK. Those statements do **not** mean GPOS has never compiled R&R. An existing GPOS PPF laboratory already succeeded on 2026-10-01. Do not repeat a build just to recreate proven evidence or claim that RC7 compiled an APK.

## Independently verified older working route

- Private repository: `GPOSLab/GPOS-Reminder-Dispatch`, original branch `ppf-lab-v0.1`, successful run [`36932206826`](https://github.com/GPOSLab/GPOS-Reminder-Dispatch/actions/runs/36932206826), commit `caeea99373c84126ec1c2127c7008dd124566c14` (2026-10-01). GitHub API shows run status `completed`, conclusion `success`; job `rr-apk` and all steps success.
- Actual job logs show Android SDK platform `android-34`, Build Tools `34.0.0`, Java 17 setup, official Gradle 8.9 setup, original `ppf-lab/ppf.py --project rr-file-rescuers --action build`, `BUILD SUCCESSFUL in 1m`, `32 actionable tasks: 32 executed`.
- GitHub archived artifact `rr-file-rescuers-sacrificial-apk`, artifact ID `11196366967`, **not expired** at inspection; expiration metadata `2026-12-30T21:58:59Z`. Artifact ZIP was downloaded in this independent session and SHA-256 verified against historical GitHub job log: `05c3751260493a3500a87f0e6d5ae2ae2d0f25432bc45fd4bf36140977068cf2`, 6,512 bytes; ZIP CRC PASS.
- Archived ZIP entries: `app/build/outputs/apk/debug/app-debug.apk` (8,381 bytes, SHA-256 `8a2cadac661b0e7925db787adc661b5679af8b9f314dea55a2b93ead86163f31`) and `ppf-receipt.json` (2,719 bytes, SHA-256 `a830345743749e26e110edcd7844d7ee8afe0e8852ce8f6b2a5b5af4ff1a2816`). Receipt contains PPF version `0.1.0`, action `build`, exit code `0`, exact APK byte/hash match.
- Existing GPOS Library files (not newly created): `/GPOS/R&R File Rescuers/Builds/RR-File-Rescuers-v0.1-sacrificial-debug.apk` and `/GPOS/R&R File Rescuers/Builds/PPF_RECEIPT_FIRST_APK_2026-10-01.json`. Both independently materialized and compared in this session; **GitHub artifact APK equals Library APK byte-for-byte**; GitHub receipt equals Library receipt byte-for-byte. APK ZIP CRC PASS; `classes.dex`, `classes2.dex`, `AndroidManifest.xml`, `resources.arsc` present. This is *structural* proof only, not on-device functionality.
- GitHub tree at actual 2026-10-01 successful run commit contains exactly six `rr-file-rescuers/` source files. Their six exact Git blob SHAs match the six in RC3 `qa/RC3_RR_FULL_GITHUB_TREE_PARITY.json` and RC7 `qa/RC7_REAL_RR_6_FILE_PARITY.json`: **6/6 exact**. Thus the RC7 six-file R&R specimen is identical at the source-file level to the historically compiled specimen.

## Reuse and explicit safety hazards

- Existing historical `.github/workflows/ppf-rr-apk.yml` on `ppf-lab-v0.1` already defines the native Gradle 8.9 / Android SDK 34 build route. Its `push` trigger has a `rr-file-rescuers/**` path filter **and** it exposes `workflow_dispatch`, **without a dedicated Owner-approval condition**. **DO NOT copy or dispatch it unchanged**. Any later build should be isolated, no-cost, explicitly Owner-gated, with source/hash checks, bounded permissions, approved debug signing and evidence custody.
- Material Factory's October 14 API36 workflow is an additional proven runner recipe but **not needed to establish R&R's API34 capability**. Do not conflate this historical R&R build with the Universal APK Builder's RC7 offline verifier.
- **No new GitHub Actions run, no compilation, no SDK/Gradle installation, no new source/version, no paid CI, no install, no release signing, and no device/laptop or Remote Desktop Commander contact occurred during this reconciliation.** The existing RC7 source and Gradle Station stay unchanged; existing Grandma APK Builder v0.99 remains protected.

## Exact safe next gate

Current GPOS Universal APK Builder remains `RC7_OFFLINE_GRADLE_STATION_CODE_PROVEN` with a **historically proven R&R APK route and an independently recovered matching artifact**. This closes the *is there a real pre-existing R&R APK?* investigation, **not** the newer Universal Builder executable-host integration gate, real phone install/runtime, product completeness, or release qualification. Next potential milestone: a read-only design review of how to bridge the verified R&R workflow to the existing Universal Builder with an explicit Owner condition, no automatic push-run, and separate debug-key safety acceptance. Do not run that build absent specific approval.

## Independent teams / Bone Watch

Jerry: original build already exists; do not order another Gradle/SDK before checking the cellar. Marusya: store this as an additive reconciliation, preserve RC2–RC7 factual record. Dobby/Gertruda: exact historical GitHub/Library APK and PPF receipt SHA and bytes, no substitution. DM: historical successful build does not prove current host, installation, real recovery feature, or authorization to trigger CI. Bone Smuggler: candidate reuse of archive-vs-Library byte-equivalence check and workflow trigger-gate audit; no fictional XP or Bone awarded.
