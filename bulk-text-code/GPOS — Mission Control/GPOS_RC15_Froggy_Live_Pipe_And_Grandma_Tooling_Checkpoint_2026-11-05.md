# GPOS Froggy v0.2 / RC15 — Live Pipe + Grandma Tooling Readback

**Date:** 2026-11-05, America/Toronto (late evening).  
**Existing home:** `/GPOS/Production Department/APK Builder/v1-intake/RC15_Froggy_v02_Authenticated_Shelf_2026-11-04/`.  
**Authority:** Owner's ongoing Froggy-first GO, continue without unnecessary handoffs; no RDC, manual files on Grandma, installer/key changes, new service or bypass of prior tool-safety refusal.

## Verified evidence in this current turn

1. **Existing authenticated CDU shelf — LIVE CODE READBACK, NOT live device GET:** connected Supabase project `jovkiokgorpwfblcmyce`, function `gpos-s8-cdu-test-bake-v1` ACTIVE **version 8**, one `index.ts`. Source exposes GET `/health`, `/finish-v5.sh`, `/client.sh`, `/bundle`, `/bake.sh` with existing key/device authentication for private materials. **No `/froggy-v02.sh` or any v0.2 source route**; fixed source constants (not dynamic source-hosting API); non-GET methods rejected 405. Do not repurpose old v0.1 endpoints or bypass blocked additive deployment.
2. **Grandma Hands service — LIVE CODE READBACK, NOT live phone:** `gpos-s8-hands-v1` ACTIVE **version 5**. Its existing POST `/poll` accepts only **PING** or **TOOLS** actions; it is **NOT an arbitrary command/source delivery system**. Existing GET client/worker/bootstrap/health routes are narrow. No arbitrary file upload mechanism qualified.
3. **Previously working Grandma tooling — STALE device historical receipt:** read-only DB query to `gpos_s8_hands_v1_jobs` returned one successful **TOOLS** task on **2026-10-23 19:59:01 UTC**, exit_code 0, reporting **OpenJDK 21.0.13; javac 21.0.13; AAPT2 2.20-android-16.0.0_r4; D8 9.2.4-dev**. Evidence they were available *then*, not that they exist or function now. Therefore no blind Termux install/upgrade recommended.
4. **No fresh Hands worker liveness:** only one enabled Hands device record; latest `last_seen` **2026-10-31 03:07:59 UTC** (Oct 30 23:07 EDT). One queued **PING** dating **2026-10-31 03:14:47 UTC** has not completed. This is *not* proof the Samsung S8 itself is offline; only the limited Hands polling worker lacks a fresh receipt. No new job queued.
5. **Existing FIX01 source still pinned:** `GPOS_Froggy_v02_OneStep_Termux_Bake_SDK35_HASH_FIX01_2026-11-05.sh` SHA256 `9e363cfd08cc6f4520262c31ae4d5ca2877c1b8f408fa30637578e8cfc9f0d51`. Exact embedded v0.2 source ZIP extracted from this real recipe: **94634 bytes**, SHA256 **`0101e348024524bc003b225fc035c4072589a629e1cba37d42dc261d73f6ea56`**. This is a direct new local byte-hash inspection, not phone receipt.
6. **Current temporary ChatGPT container native-build qualification:** has Java/Javac but no `aapt2`, `d8` or `apksigner` in PATH; official Google/Maven hosts cannot be DNS-resolved from its network during a bounded read-only HEAD check. Thus **no native APK compiled here**; temporary ChatGPT container does not establish Grandma tool state.
7. **Existing Fairy proof preserved, not rerun:** the prior production-local LAB06 receipt shows Source/Evidence/Delivery workers executed real authenticated local actions (4 accepted + 3 rejected). It is **NOT remote phone delivery**. This turn ran zero new Fairy executable jobs; retrieval and read-only connected Supabase inspection only.
8. **Existing scheduled `GPOS Froggy Workwatch`** is enabled; daily safe read-only continuation already exists; no duplicate schedule added or modified.

## Strict production state / next qualified handoff
- **GREEN:** source-only SDK35 FIX01, original TEST signer and source custody protected; earlier 14/14 local checks and actual LAB06 Fairy source/evidence/local copy proof survive unchanged.
- **ORANGE:** authenticated latest v0.2 source delivery not proven; runtime phone connectivity not proven; native APK not built/installed; prior deployment tool-safety restriction remains binding.
- **PURPLE:** installation/release, key replacement, new host/service or privilege remains Owner-gated; no Owner file courier.
- **NOW:** Mario+Luigi **authorized delivery-owner** must first find an actually supported, independently permitted **existing authenticated v0.2 source route** or gain a legitimate permitted deployment path through the existing service's proper permission process. Do not route around a safety refusal via different tools or unauthorized storage. Only then Lil Baker native TEST build on Grandma and Mayya/Farnsworth APK proof. Do not ask the Owner for an irrelevant Termux tool reinstall while no source exists on phone.

## Crew / continuity / learning
**Actual current-turn methods:** Mario route capability from inspected endpoint source; Luigi identified method and route whitelist as the precise pipe mismatch; Jerry prevented reintroduced manual script courier and unnecessary Termux installs; Marusya saved bounded current readback. **Not independent AI agents / new Fairy execution.**  
**Bone Watch:** likely existing source-delivery-availability-vs-device-connectivity distinction; dedupe with RC15 and prior TOOL006 lessons, no new Bone or XP awarded.
