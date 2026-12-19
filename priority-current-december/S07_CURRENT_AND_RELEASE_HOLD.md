# GPOS Micrathene Browser — S07 CURRENT / Marusya factual checkpoint

**Owner-local date:** 2026-10-24 · **Mission:** full Pocket Bakery follow-through from S06, keep installed S02 and KeyGen safe.

## Real implementation (Jenny engineering, not a Marge approval)

- In a new S07 source tree, added `MediaKeepAliveService.java`: explicit Android 9 foreground service with low-importance visible notification, Stop action and no automatic restart. This is not a second media engine, cannot force protected websites to play, and has **not** demonstrated 30 minutes with the screen off.
- Added `BackgroundAudioPolicy.java`: foreground request only after the active tab reports *playing* top-frame HTML5 media; user must affirm in an Android dialog. Stops on explicit action, source-tab closure or Activity destruction.
- Updated manifest with `FOREGROUND_SERVICE` permission and a non-exported service. **Tom's actual permission acceptance is absent: release HOLD.**
- Corrected five control hitboxes to 48dp high, and added a 12dp gap between the expanded media strip and address bar. Did not change the S02 installed APK, protected KeyGen or active S02 Lil Baker endpoint.

## Actual original-tool and independent evidence

- 142/142 host assertions passed (previous 124 + 18 background consent-policy cases).
- Independent Donkey mutation audit rejected 2/2 intentionally compromised consent policies; checks 17 distinct source contracts. Previous S06 source: **25/25** manifest hashes unchanged.
- Original SHA-pinned **UI Forge M7.1** executed: initial expanded layouts went **YELLOW** because touch repair touched address bar and media control; real source spacing corrected; final 3 states **GREEN**, intentionally overlapping variant **RED**. **Geometry benchmark only, not beauty/physical S8 proof.**
- Javac parse-only API parsed **9/9** Android application Java source files without grammar errors. No Android classpath or native compilation is available in this environment.
- Real LAB05 **Source Fairy** escrowed 8 exact inputs, **Evidence Fairy** witnessed 3 hashes, **Barrymore** found **7 absent approvals**, and an incorrect Fairy supervisor was refused. Fairy lab receipts do not authenticate independent character signatures.
- The offline `build-local.sh` returned **exit 20 `HOLD: missing LOCAL tool aapt2`**. This is a local infrastructure boundary, not a proved Android implementation PASS or FAIL.
- Internal deterministic, SHA-pinned ingredient archive built for later Lil Baker handoff (**29 source/build/test files**, **d47bc1a5a7702748c2979c000e83602d3d74ee25d7ee532c846f2b866286b749**); **never instruct Owner to download it manually**. It has not been pushed to the authenticated phone relay.

## Exactly what is still wrong / release HOLD

1. No physical Android 9 compile/launch and screen-off-media endurance; on-device media is not certified.
2. Missing original Blue Dragon executable, rejected S04 MB launcher raster still inherited, and Marge Final Cut missing; no prestige visual signoff.
3. Actual ads/downloads/browser interactions not demonstrated on S07; performance vs official app is Owner-subjective observation only.
4. Added foreground-service permission needs Tom scrutiny; source-only policy is not mobile security approval.
5. No genuine credentials for assigned character signoffs, no completed Stage13 runtime connection to live Lil Baker/Release Pack, no signed APK/update-signer match, no Owner install authorization.
6. No GitHub, no Image Creator, no manually downloaded ZIP; do not alter or uninstall the protected installed S02.

**Spike decision:** HOLD. **R-014F:** OPEN. **Marusya:** this receipt is local, not yet committed to GPOS central CURRENT.

### Exact next qualified operation

Compile this sealed S07 source through the already proven S8 Lil Baker route **only after the needed preflight authorization and appropriate factory handoffs**; do not overwrite the S02 endpoint. Obtain physical S8 playback evidence and real artist/production approvals. No repeat of the same host-only tests without a new failure hypothesis.
