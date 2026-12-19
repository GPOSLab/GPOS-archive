# GPOS Froggy RC15 — existing Grandma phone-lane selection: one bounded next automation slice

**Date:** 2026-11-06 America/Toronto. **Original/current home:** GPOS / Production Department / APK Builder / v1-intake / RC15_Froggy_v02_Authenticated_Shelf_2026-11-04. **Scope:** Owner asked for "next little piece automation". Cartridge first, Mission Control inside. Do not create another factory/AI host, bypass a cloud safety refusal, install anything, or request manual ZIP/SH/PY downloads.

## Result in My English
**🟢 A fresh live-device routing discovery and an executable, bounded selection of the only enabled S8 diagnostic channel. 🟠 No recipe delivery or native APK yet.** This improves the handoff from previous TOOL006/Deployment/QA to an actual existing phone channel selection; it is **not a new live connector or a phone control channel**.

## Factual observations from connected Supabase, read-only, same session
- Existing `gpos-s8-cdu-test-bake-v1`: ACTIVE v8, old `/bake.sh` present, current `/froggy-v02.sh` route **absent**; no exact FIX01 recipe pin in active handler.
- Existing `gpos_s8_hands_v1_devices`: 1 registered, **1 enabled**, last_seen **2026-10-31T03:07:59.082Z**. Hands v5's actual code limits job execution to `PING` / `TOOLS`, not Froggy source retrieval or native bake. One old queued job, last created **2026-10-31T03:14:47.263629Z**.
- Legacy `grandma_devices`: 1 registered, **0 enabled**, last_seen **2026-10-11T09:13:21.319Z**. Thus the old relay is not a currently qualified production phone executor.
- `gpos-s8-media-source-v1` existing v4 contains historical stage/icon/first-bun routes, not a verified current v0.2 recipe transport. Active code was inspected read-only; not repurposed to evade the cloud safety block.
- No HTTP GET from actual Grandma, no direct phone filesystem read, no source deployment, no job queued, no credential accessed, no device action.

## One new piece, not a new service
The read-only `rc15_existing_phone_lane.py` consumes (a) the already-produced existing RC15 Deployment/QA receipt with TOOL006 verification and (b) the fresh read-only cloud/device facts. It selects the **enabled S8 Hands diagnostic channel only**, refuses the disabled legacy relay, marks the existing queued PING as a no-duplicate condition, and refuses to promote a cloud-source claim to a real v0.2 bake/delivery. There is no autonomous chat hook; the assistant explicitly invoked this local code. This is job-time, not scheduled.

`python3 rc15_existing_phone_lane.py --previous prior_deployment_qa_receipt.json --facts fresh_live_channel_facts.json --as-of 2026-11-06T15:08:00-05:00 --out actual_live_channel_selection_receipt.json`

**Observed:** local run returns `ORANGE_HOLD_DEVICE_LIVENESS_AND_V02_AUTHENTICATED_DELIVERY`. Blockers are `CURRENT_V02_ENDPOINT_MISSING`, `EXISTING_QUEUED_JOB_DO_NOT_DUPLICATE`, `NO_FRESH_S8_HANDS_CONTACT`, `OLD_CDU_RECIPE_MUST_NOT_SUBSTITUTE_FOR_V02`. All **8/8** focused code tests passed; tests do not prove live on-phone actions.

## Correct specialist work and next station
- **Deployment + Mario/Luigi:** examined current deployed function catalog/source and registered device state, identified existing enabled S8 Hands and disabled legacy channel. This was real connector readback, not autonomous remote character actions.
- **Jenny/TOOL006:** reused an actual prior signed-safety and source-verified local Deployment/QA receipt as input; original existing production source was not modified or re-run.
- **Mayya/Donkey:** eight actual local positive/negative checks, including old PING duplication, forged endpoint readiness and previous cloud-safety restriction. Not a real phone test.
- **Jerry/FLYPAPER:** no wrong-old-recipe execution, no Owner courier route, no redundant remote PING.
- **Marusya:** preserve original service code, v0.1 installed LKG/signing state and earlier FIX01 recipe hash; evidence additive in existing RC15 home. No supersession/promotion.
- **Dobby/Gertruda/Bone Smuggler:** candidate reusable failure: stale device route + already-queued diagnostic job must be checked before trying any device action; dedupe against R-014F. No new Bone or XP.

## Next actionable boundary
1. **Existing deployment authorization/process** must legitimately clear previous cloud deployment-safety restriction, not try another tool or cloud provider to bypass it. Current v0.2 authenticated endpoint requires true deployment/readback and bad-auth negative check.
2. **Existing enabled S8 Hands worker** must report genuinely fresh polling/device evidence; no new PING needed while old one is queued. The `PING`/`TOOLS` contract cannot run bake. Restart, reconnect or expand remote privileges only under proper qualified permission, not assumed.
3. Once current exact v0.2 source is actually on Grandma with a SHA receipt, Lil Baker uses existing Termux oven, v0.1 TEST signing identity and isolated scratch, followed by device QA; installation remains **🟣 Owner gate**.

**STOP:** No actual APK built, no v0.2 installed, no new source network transport, no fake independent AI workers. No owner action is required for this read-only slice; a later genuine connection step may require an explicit authorized action.
