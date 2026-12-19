# GPOS / Froggy v0.2 / existing Production RC15 — SDK35 SHA256 FIX01

**Date:** 2026-11-05 (America/Toronto); continued read-only/source-only production work.  
**Existing home:** `/GPOS/Production Department/APK Builder/v1-intake/RC15_Froggy_v02_Authenticated_Shelf_2026-11-04/`.  
**Owner scope:** “GO” after Froggy-first production priority, no repeated interruptions, and prohibition on manually downloaded ZIP, Python or shell-script files on Grandma. Protected v0.1 installation and TEST signing lineage unchanged. No RDC, phone operation, prohibited cloud deployment retry, new host or additional Termux installation.

## My English — exact result
**🟢 A reproducible pre-build defect was repaired in a separate candidate. 🟠 Android build and delivery are still HOLD.** The Nov 5 current one-step recipe's fallback Android35 SDK download has a **64-character SHA-256 expected hash** but uses `hashlib.sha1()` (40-character result). Its fallback always rejects the correct archive; this is a genuine failure independent of network or APK. The candidate switches to `hashlib.sha256()` and updates the matching comment and receipt label. The exact embedded Froggy v0.2 ZIP and everything else in the recipe are preserved unchanged.

## Exact source custody and candidate identity
- Original protected source: `GPOS_Froggy_v02_CURRENT_OneStep_Termux_Bake_CANDIDATE_2026-11-05.sh`, **153,283 bytes**, SHA256 **`a9226e8c49e1a420b6a9be4dc0fae9c32b113e32e5f90bd9f54a48899be95e97`**, reconstructed via authorized Library text read in five sequential slices, verified against exact original SHA256 before any change. Library original untouched.
- New additive candidate: `GPOS_Froggy_v02_OneStep_Termux_Bake_SDK35_HASH_FIX01_2026-11-05.sh`, **153,279 bytes**, SHA256 **`9e363cfd08cc6f4520262c31ae4d5ca2877c1b8f408fa30637578e8cfc9f0d51`**. **No automatic promotion to CURRENT.** Do not deliver/execute an older recipe with the superseded hash unknowingly.
- Original embedded v0.2 source hash (still exact): **`0101e348024524bc003b225fc035c4072589a629e1cba37d42dc261d73f6ea56`**; receipt file manifest all **78 members** checked, CRC PASS. Package `com.gpos.mediaplayer.cdu`, `versionCode=2`, original previous installed v0.1 TEST certificate lineage preserved by guarded script.
- Google Perfetto official-source dependency record confirms SHA-256 `0988cacad01b38a18a47bac14a0695f246bc76c1b06c0eeb8eb0dc825ab0c8e0` for `https://dl.google.com/android/repository/platform-35_r02.zip` (public source https://android.googlesource.com/platform/external/perfetto/+/refs/heads/main/tools/install-build-deps). This is a *published reference*, not a live download on Grandma.

## Real test receipt — 14/14 local focused QA
- `GPOS_Froggy_v02_SDK35_FIX01_Focused_QA_2026-11-05.json`, 14 checks PASS.
- Verified original byte SHA, exact three limited changes, retained SDK pin, byte-identical embedded payload, 78-member source ZIP CRC/manifest, package/version, unchanged TEST signer, no installation or package updates, Bash parser, isolated heredoc change.
- Independent offline synthetic SDK archive test reproduced original **SHA1 mismatch HOLD**, exercised corrected extraction with **SHA256 positive PASS**, and exercised a **tampered archive negative HOLD**. These are synthetic unit-level tests, not a network download, full Android build or on-device QA.
- No remote endpoint, credentials, app files, installed package, cloud services or device touched.

## Exact next job / STOP conditions
1. **Jenny/Lil Baker:** retain this FIX01 candidate as the next safe production recipe candidate, pending qualified authenticated delivery. The original is preserved and must not be overwritten.
2. **Mario/Luigi:** the existing Supabase `gpos-s8-cdu-test-bake-v1` v8 serves the prior recipe, without `/froggy-v02.sh`; earlier v0.2 deployment was prevented by a tool safety restriction. **Do not retry or reroute deployment to evade this block**, disable the auth/safety checks, or request Owner courier handling. Need a *legitimately permitted deployment mechanism*, with readback GET/authentication/negative receipt and current SHA. No authenticated delivery tested in this job.
3. **Lil Baker:** only after the above real qualified transport, run on Grandma using its original tools/key, isolated scratch, and `TEST` APK staging. No SDK or APK install by this job; don't claim `FROGGY_V02_NATIVE_APK=PASS` without actual device execution and artifact hashes.
4. **Mayya/Farnsworth:** subsequent APK identity/signing/native features/audio/update and negative tests are still pending. **Owner PURPLE** for install/release; preserve last known good Froggy v0.1.
5. **Moe/Barrymore/Jerry:** keep live-production discussion, monitor real stuck points, and avoid repeated identical fetch/build/progress speeches; no independent AI workers claimed. **Marusya:** keep checkpoint in existing RC15 home. **Bone team:** SDK hash-algorithm mismatch is a candidate reusable static preflight check; dedupe before Bone promotion; zero XP invented.

**Current:** 🟢 FIX01 local source repair and 14/14 focused checks. 🟠 authenticated v0.2 delivery not qualified; native APK not built. 🟣 Owner gate remains for phone installation and release.
