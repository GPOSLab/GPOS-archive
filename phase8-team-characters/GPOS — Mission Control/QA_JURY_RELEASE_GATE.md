# CDU Media Player / Android Skin RC01 — Mission Control QA and Gate

**Date:** 2026-11-03. **Mode:** recover original → isolate presentation-only slice → modify resource candidate → source QA → HOLD at Android compile/deploy gate. **Not an autonomous character execution report.** The review names below identify the specific analytical methods used by the assistant; no human/fictional agent independently signed this record.

## In My English
We reused the real GPOS Android player's existing view names and did not rebuild its music engine. The new source-only theme uses warm phosphor-green lettering, dark avionics glass, compact recessed keys, a native Android seek/volume palette and the same integrated playlist/collapsible EQ geometry. We did **not** compile or install an APK.

## Proven original/source context
- `com.gpos.mediaplayer` v16 historical Android source and core control IDs recovered via October 4 CURRENT and read-only historical original GPOS_READ layout receipt.
- Historical source root `~/GPOS/Projects/GPOSMediaPlayer`; 52-file archive was reported recovered on October 22 but was not physically available to this runtime.
- Existing libVLC 3.7.6 playback, 52-song playlist and installed user app are **not changed**.
- Android SDK AAPT2/d8/apksigner, exact libVLC AAR, original source tree, original signing key and live phone execution are unavailable locally. New APK compile/signing/install: NOT RUN.

## Executed verification
`python -m unittest -v test_skin` — **10/10 PASS** on synthetic source fixtures mirroring the known manifest/IDs. Tests cover successful isolated copy and layout patch, correct display name, unchanged Java, unchanged original, layout ID/geometry retention, wrong package/version refusal, missing original control or playback class refusal, existing output no-overwrite, symlink refusal and valid XML resource syntax.

**Proof boundary:** Tests are against synthetic fixtures, NOT the exact Oct 2 code16 real XML/tree, live libVLC or Android screen. 10/10 does **not** prove installed functionality.

## Full 13-seat Simpsons Jury — focused audit
| Seat | Lens and actual audit finding | Status |
|---|---|---|
| Fat Tony | No new service, cost, phone subscription or parallel player; source-only scope | 🟢 Scoped |
| Cletus | Existing buttons and playlist maintained; first-user tap readability not device-tested | 🟡 Device test |
| Grandpa Simpson | Original support targets API23+ by historic manifest; Android9 actual install not run | 🟡 |
| Comic Book Guy | No rendered native screenshot; don't claim visual acceptance from CSS/text files | 🟡 |
| Professor Frink | XML parsing/ID/geometry tests pass; Java dynamically drawn spectrum not qualified | 🟡 |
| Chief Wiggum | No new permissions/signature material/cloud exposure; existing manifest untouched | 🟢 Source-only |
| Krusty | Marketing must not call this a released Android app or a complete APK | 🟠 Block false release claim |
| The Bullies | Wrong identity, missing IDs and symlink attacks rejected in fresh tests | 🟢 Synthetic QA |
| Principal Skinner | Retains package id/versionCode16 and original Java, no package replacement | 🟢 Scoped |
| Edna Krabappel | Consistent palette tokens and button states; exact handset polish still unobserved | 🟡 |
| Kent Brockman | Historical receipts distinguished from source tests; no new device PASS claimed | 🟢 Accurate evidence |
| Groundskeeper Willie | Java/manifest/geometry frozen; audio/regression field not run | 🟡 |
| Ralph Wiggum | Can't mistake skin ZIP for APK in README, but touch/error confusion still needs device QA | 🟡 |

## Specialist route / honest qualification
- **Marge / Jenny:** Design brief fixed; source-compatible presentation slice chosen; no mobile architectural rewrite.
- **Dr. Hibbert / Plastic Surgeon:** Isolated resource transplant with no original mutations; 10 bounded tests passed.
- **Kolobok / Jerry:** Original control IDs, layout geometry and naming friction checked. Pixel/device precision still unproven.
- **Moe + Michelin Guest:** Warm-green premium material/typography tokens reviewed conceptually; no phone-render proof or autonomous taste worker.
- **Gertruda / Dobby / Ray:** Original project identity and historical source receipts pinned; actual binary/source 52/52 admission not done in this runtime.
- **Donkey / Mayya:** Negative source-fixture tests 10/10; actual Android audio, folder, playlist persistence, offline, rotation and EQ QA HOLD.
- **Farnsworth:** 10/10 source checks do not satisfy native Android build, signer identity or release gates.
- **Team Karren / Marusya:** Files, hashes and defects captured in one existing project line, no parallel factory.
- **Spike:** 🟣 Release gate HOLD. Owner installed-app replacement not authorized/proven, native signed APK absent.

## Pocket Bakery execution ladder
1. Owner intent and frozen product identity: 🟢
2. Source cellar and named app lineage: 🟡 historical verified; live original source archive unavailable here
3. Marge/Jenny UI slice: 🟢
4. Dr. Hibbert isolated patch and XML resources: 🟢 on synthetic fixtures
5. Donkey negative source tests: 🟢 10/10 synthetic
6. Lil Baker / APK Builder native compilation: 🟠 NOT RUN (missing real deps and qualified phone road)
7. Field test, Mayya, Farnsworth, Spike and release: 🟣 HOLD

## Next exact action
Admit current original code16 source tree + exact libVLC 3.7.6 dependency + qualified Android toolchain and protected original signer; then run this patch in an isolated sibling; independently compare UI and Java diffs, compile, test on Android 9 and actual user's phone; no in-place update until user sees real signed identity/rollback proof.

## Bone Watch / Mining findings
Candidate reusable gear: a source-ID-preserving Android theme overlay that fails closed on wrong project, keeps all Java and the original untouched, and clearly distinguishes a stylesheet/test from a signed installer. Dobby / Gertruda / Bone Smuggler: capture before dedupe/appraisal, **no new Bone or XP awarded**.
