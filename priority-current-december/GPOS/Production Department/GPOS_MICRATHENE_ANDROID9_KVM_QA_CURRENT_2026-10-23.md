# GPOS Micrathene — Android 9 KVM real-runtime QA / CURRENT

Date: 2026-10-23 America/Toronto
Project: Micrathene Browser, private GPOSLab/GPOS-Reminder-Dispatch
Branch: `micrathene-browser-v01-isolated-lab`
APK-source baseline: `6ee6c5b45bd6148fd265d4d21d31a1fce86a8e4d` (unchanged during these tests)
APK SHA-256: `3d4a8d0c2addcc283097b1b6479206af8aa73806475189f5cfab074587c1fce3`
Current QA harness commit: `4104c5b5d5ec31dd73addac8441e80fb877e00fd`

## Why this separate route
Prior Ubuntu 22.04/24.04 API28 emulator tests repeatedly encountered Android SystemUI ANR, including with native Settings before installing Micrathene. NDT two-strike closed those failed configurations. DO NOT treat them as application failures, rerun by default, or use them as an excuse to skip real acceptance.

Different tested route: GitHub Actions hosted `ubuntu-26.04`, verified `/dev/kvm` hardware access, API28 x86_64 `google_apis` emulator with explicit `-accel on`, `swiftshader` rendering, reuse of an EXACT already-built debug APK. No credential, KeyGen signer, production install, public deployment, Grandpa or RDC used. These Linux jobs use ordinary GitHub Actions minutes; do not infer account billing from repository usage.

## Actual sequence and retained evidence

1. `15de7c96bc56259a4a93ad81de87127f0cdd139b` added independent KVM/Android native-first trial. Run **39899192934 PASS**: KVM device; APK retrieval/hash; Android9 native Settings visible before APK install; original APK installed; GeckoView app launched with observable five-button browser and rendered live `example.org` page. Artifact ID 12477944152. Screenshot independently inspected.
2. First migrated Test Fairy interaction on `932a714a581683f8e34468efc9e7ceb80b28add1`, run **39899973179 FAIL/HARNESS**: native Settings PASS, but emulator-runner executed each `script` line in a separate shell, losing exported APK-path variable. `HARNESS_FAIL: no prior APK`. No browser inference.
3. Repaired single-shell command in `427d75ebd7b77d1a9aa4c7b50da74d13c3f64e84`, run **39900393705 FAIL/HARNESS AFTER PARTIAL APP PASSES**: native Settings PASS; original APK installed; real example.org rendered, Back/Reload/Tabs/Media/Menu/Shield visible; New Tab created and two tab rows shown. Test Fairy then falsely failed `Disable for this site` because Android accessibility text was uppercase `DISABLE FOR THIS SITE`. Independently checked dialog PNG and accessibility XML: real control existed. Artifact ID 12479046166.
4. Repaired case-insensitive **exact** Android AlertDialog matching and negative tap-control unit tests in `4104c5b5d5ec31dd73addac8441e80fb877e00fd`; run **39900955969 PASS, exact scope UI_INTERACTION_SMOKE_ONLY**. Native Settings, original APK hash, install, live webpage, five controls, opening two tabs, shield disable/re-enable UI state, and bookmark list entry observed. 18/18 scoped Test Fairy receipt step entries PASS. Independent reviewer extracted and inspected `two-tabs.png` (shows 2/6) and `saved-bookmark-list.png` (shows `https://example.org/`), plus prior shield dialog screenshot.

### Final QA artifact
- GitHub Actions UI run: `https://github.com/GPOSLab/GPOS-Reminder-Dispatch/actions/runs/39900955969`
- Evidence artifact: `micrathene-test-fairy-kvm-android9-interaction`, ID `12479002424`, GitHub upload expires 2026-10-30.
- Artifact ZIP SHA-256 `01932e36e02562311820ce8ae86fdc71834bbc078555740e4e5f68d588c96a92`. Exact ZIP preserved in GPOS Library Donkeys_Laboratory as adjacent evidence file.
- Receipt inside `result.json`: `result=PASS`, `classification=UI_INTERACTION_SMOKE_ONLY`, `source_apk_run=39896171607`, `independent_qa=NOT_RUN`, `full_ads_blocked=NOT_TESTED`, `screen_off_audio=NOT_TESTED`, `galaxy_s8=NOT_TESTED`, `production_release=OWNER_HOLD`.
- Grandma Pacemaker GitHub checks all PASS *only for this bounded technical job*. Release HOLD remains.

## GPOS full production cycle and QA status
- Full cycle: Producer execution Stage 9/15 ACTIVE, Character QA Stage 10 EARLY/PARTIAL; Team Karren/Farnsworth/Spike not passed for release.
- Grandma project Pacemaker: Stage **5/10 ACTIVE**, verified **4/10** milestones, **40% milestone units**, NOT percent finished app. Milestone 5 covers everyday browser URL/search/back/reload/tab/bookmark/**downloads/forms/login** end-to-end; screenshots for some subsets DO NOT complete it.
- Donkey Test #1 instrument preflight: hardware virtualization, actual Android native Settings and user interaction passed. Test Fairy negative tester controls verified.
- Reanimator/Plastic Surgeon not required; no installed original changed.
- Deployment Department / Release Pack: exact debug APK already checked; **production signer/KeyGen, physical Galaxy S8 install, publication and post-release testing remain HOLD**. No claimed API key required or used in these tests.
- Scope truth: network ad cancellation, maintained comprehensive ad blocking, site-exception network enforcement, login/forms, download-save/export, bookmarks across process restart, tab session persistence, screen-off website media 30 min, battery/RAM vs Brave, original owl art and UI Forge on physical S8 remain UNVERIFIED.

## Precise next authorized engineering slice
1. **Tester-first plan** for APK's actual `AppDownloads` original GeckoView WebResponse handler; reuse the proven Ubuntu26 KVM native-first environment and exact baseline APK. Define controlled HTTPS original-response fixture or a trusted reproducible server; do not pretend a local untrusted HTTP endpoint meets HTTPS requirements.
2. Test an HTTP200 small file with Save confirmation. Confirm the app-specific file really appears, size/bytes/hash and Menu -> Downloads list.
3. Test `ACTION_CREATE_DOCUMENT` system picker on API28 for `Save a permanent copy`; after picker returns, use separate read-back through Android's content resolver or verified document read to establish complete bytes, not just activity result.
4. Negative tests: Cancel closes stream, HTTP206 is refused, oversized payload is refused, protected existing saved file is not overwritten, stale `.micrathene-*.part` is only *reported*, not deleted, and source page/session is not displaced.
5. Issue evidence verdict `PASS/FAIL/HOLD` with screenshots/logs and Grandma pulse after every check. Repair any confirmed defect only after classification and retest targeted area. Do NOT promote milestone 5 until all its acceptance clauses (including forms/login) are demonstrated.
6. Once step 5 fully qualifies, proceed to comprehensive ad filtering and original-source screen-off media. Full Product/Art/UI and independent quality stages remain active, not skipped. KeyGen signing and Owner gates stop production release.

Marusya provenance: data independently inspected from actual GitHub job logs and downloaded artifact ZIP (matching GitHub digest). This is a durable checkpoint, not a release certificate or a claim of simulated autonomous characters.
