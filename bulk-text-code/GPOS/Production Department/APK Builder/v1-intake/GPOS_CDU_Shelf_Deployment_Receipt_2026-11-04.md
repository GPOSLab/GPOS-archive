# GPOS — CDU Media Player TEST shelf deployment receipt — 4 November 2026

**CURRENT parent:** existing GPOS Mission Control → Production Department / APK Builder v1-intake → original code-16 CDU Media Player protected TEST bake. **Authority:** Owner explicitly authorized only additive deployment of `gpos-s8-cdu-test-bake-v1` to existing GPOS Grandma Relay project; no original signer/app edit, no phone installation or production release.

## What actually happened

- 🟢 NEW Supabase edge function `gpos-s8-cdu-test-bake-v1` deployed to existing project `jovkiokgorpwfblcmyce` with `verify_jwt=false` **and existing S8 Hands per-device secret verification inside the function** for `/bundle` and `/bake.sh`. Existing `/health` and `/client.sh` are public fixed resources; public `/client.sh` has no secret. No arbitrary execution API, worker-command queue or automatic phone operation.
- Deployment result: `ACTIVE`, version `1`, ID `8d806a24-8e13-443c-ba03-99cfed7d073d`. Supabase returned deployment source hash `cd7f572c44e8321188efc5cf28c7c284e6fc136fd4913a9f832b545e33871b8a` (server-defined hash, not interchangeable with local file SHA-256).
- **Actual cloud source readback:** fetched deployed function through the connected Supabase management tool; compared full content with the saved local Library source, including final newline. **Exact match, 107,332 characters**; local SHA-256 `976f8ca318640e0e2229a641501e4d6f6bedc7fbedc796279a2f4284a7e5f2eb`.
- Immediately reread function list: existing `gpos-s8-hands-v1` ACTIVE v5, `gpos-s8-media-source-v1` ACTIVE v4, `gpos-s8-keygen-lilbaker-v1` ACTIVE v16, `gpos-s8-micrathene-lilbaker-v1` ACTIVE v3, unchanged from pre-deployment inventory. No other known function replaced by this command.
- Candidate's previous local mock route/auth test 10/10 PASS, **not live service endpoint test**. From this sandbox public HTTPS `curl` could not resolve DNS for Supabase; web fetch likewise inaccessible. Therefore **public health/auth response LIVE_UNVERIFIED** until Grandma's network request. Do not elevate deployed ACTIVE or source readback into a real HTTP/phone PASS.

## Pinned build inputs

- `client.sh` SHA-256: `21fbba595812e78630aba7cbda9efb43295b9398fd1f89a6ce58d50431b20251` (2,768 bytes)
- Parallel TEST source carrier SHA-256: `f03beeb0ae1b5b66bcfbd71753bf5ca66df12e27f54e3e9c1eebe64af9e91505` (68,560 bytes, 74 ZIP members)
- TEST bake recipe SHA-256: `62fe64b0f782f46411b8bf0301d069fa8b82614784d6059b7010f220c001ef2f` (9,444 bytes)
- Source original `com.gpos.mediaplayer` version code 16 stays frozen; TEST separate `com.gpos.mediaplayer.cdu` code 1; new TEST-only signer only if native bake reaches signing; never original signer. No Android compiler run, new APK, phone install or launcher field test yet.

## Exact next human/technical action

Owner has already given one-test-bake GO. The supported authenticated Hands worker cannot itself build. **One Termux action**: run a pinned short bootstrap fetching fixed public `/client.sh`, hash-check SHA locally, then run the client; the client obtains ZIP and script internally with existing S8 device credentials, SHA-verifies both, and executes a guarded native TEST bake. This is NOT a manual ZIP/Python transfer. The original app is not updated/installed. If it fails, capture just the error/status output; do not ask Owner to guess or retry. No background connection claim.

On successful native completion, exact APK will be copied, with content SHA verification and no overwrite, to visible `Internal storage/GPOS/APKs/TEST/CDUMediaPlayer/` and `Internal storage/GPOS/Downloads/`. An Android app icon is only verified after a separately approved installation; a stored APK does not open the installed app.

## Crew / accountability

Jenny/Mario: real function deployment, source readback and existing-function version inventory; Jerry: distinguish deploy/HTTP/Android APK/installed app, one phone action; Marusya: source pins and current checkpoint; Dobby/Gertruda/Bone Smuggler: learn from recoverable Library source and live-vs-static gate; no fictional autonomous specialist tests, Bone IDs, XP or license.

**GPOS OPINION:** 🟢 deployed source, exact management readback and intact existing functions; 🟡 live HTTP/phone unverified; 🟣 installation/signing originality and release authority remain protected. **DM OPINION:** agree; next discriminating proof is one local phone invocation with visible result, not more simulated tests. **BONE WATCH / MINING FINDINGS:** reconnect original handoff with actual deployment and qualify response separately; candidate for existing learning appraisal only, no Bone/XP.
