# GPOS Froggy v0.2 — RC15 deployment + QA small job-time handoff

**Date:** 2026-11-06 America/Toronto. **Source-of-truth home:** existing `/GPOS/Production Department/APK Builder/v1-intake/RC15_Froggy_v02_Authenticated_Shelf_2026-11-04/`. **Class:** additive execution receipt and code; does not supersede CURRENT, deploy a function, or authorize phone installation.

## Owner GO / scope
Owner said GO to one bounded operational integration of existing Deployment Department, Mario/Luigi plumbing, and QA for Froggy v0.2. Cartridge comes before the Mission Control contained inside it. Reuse TOOL006 route-guard RC1 and existing RC15 `rc15_delivery_nerve.py`, original pinned Android v0.2 FIX01 recipe and original GPOS producer/QA departments. No GitHub, manual Owner ZIP/PY/SH courier, blocked-cloud-deploy retry, arbitrary phone command, new factory, or scheduled automation.

## What ACTUALLY ran
1. Live read-only Supabase `get_edge_function` inspected `gpos-s8-cdu-test-bake-v1` **ACTIVE v8** and `gpos-s8-hands-v1` **ACTIVE v5**. The CDU handler has a public `/health` and `/client.sh`; protected `/bake.sh`, `/bundle`, `/finish-v5.sh` routes check the existing S8 Hands device credential. **It has no `/froggy-v02.sh` or `/froggy-v02-client.sh` route.** No cloud handler changes.
2. Public read-only URL checks were attempted from available network tools but **inaccessible** (web tool) and DNS resolution failed (container). This is neither a successful GET nor a negative auth receipt. No credential/secret fetched or displayed.
3. Reused source bytes of existing RC15 `rc15_delivery_nerve.py` and exact November 6 TOOL006 RC1 front door. Original front door initially did not start in isolated copy because its original `gpos_chat_catcher` and Slice02 dependencies were absent. Restored the required original components from preserved `GPOS_AntFarm_Cartridge_Real_Communication_2026-11-05.zip`, without editing or re-implementing their functions. No factory replacement.
4. Added one narrow `rc15_deployment_qa_handoff.py` that calls the existing nerve/front door, verifies original FIX01 recipe SHA-256 `9e363cfd08cc6f4520262c31ae4d5ca2877c1b8f408fa30637578e8cfc9f0d51`, package/versionCode 2 guard, exact previous signed v0.1 APK pin, original TEST signer path and explicit NOT_INSTALLED markers. It evaluates current cloud function facts and stops if delivery and phone receipts are absent.
5. **Six focused negative/positive unit tests PASS** after restoring original front-door dependencies. They check: observed old route refused, forged ready/phone claims refused, Owner manual paste road refused, tampered recipe/signer context refused, previous blocked-deploy safety HOLD retained, and installation/Owner gate retained.
6. Actual CLI execution wrote `GPOS_RC15_Deployment_QA_Actual_Handoff_Receipt_2026-11-06.json` with TOOL006 decision `ROUTE_MATCHES_EXISTING_POLICY`, local source and signer-guard checks TRUE, overall disposition `ORANGE_HOLD_EXISTING_AUTHENTICATED_DELIVERY`. Exact blockers `DEPLOYMENT_V02_ROUTE_ABSENT`, `NO_INDEPENDENT_GRANDMA_V02_RECEIPT`.

## Meaning / limits
- **GREEN (local):** deployment + QA + existing TOOL006 decision sequence automatically executed inside one bounded invocation; no manual Owner file transfer. Original recipe, signer and v0.1 untouched. This is manual invocation by ChatGPT into a local runtime, NOT an always-on ChatGPT-to-cartridge trigger.
- **ORANGE (real production):** no authenticated Froggy v0.2 HTTP fetch or content SHA readback; no current Grandma receipt; prior cloud tool-safety deployment block binding. Previous deployed v8 only supports older recipe.
- **NOT RUN:** cloud deployment, signed v0.2 native bake, phone/Termux action, installation, real audio or update tests, independent AI character workers, remote Fairy. No general runtime connected or deployed.
- **PURPLE:** Owner controls installation/release and any new privilege. User does not need to download or paste files for this local slice.

## Department ownership / no fictional crew
**Deployment Department**: original authenticated delivery contract, v8 route check and forbidden old-payload promotion. **Mario + Luigi**: read-only delivery plumbing inspection via connected Supabase and remaining exact route blocker. **Jenny**: existing pinned local native recipe and TOOL006 interface. **Mayya / Donkey QA**: six actual focused cases, including tamper and false-readiness tests. **Farnsworth**: final release assurance still NOT FIRED because no APK. **Jerry / FLYPAPER**: verifies no manual courier/false-positive advancement; observed missing-dependency copy defect. **Marusya**: same RC15 source home, provenance and next action. **Ant Farm**: existing front door invoked; no independent AI specialist invocation this turn.

## Next qualified step, not another local test
**Mario/Luigi + Deployment:** Legitimately resolve the earlier deployment-safety restriction through its approved process. Only then qualify the *existing* authenticated CDU shelf's exact v0.2 route with real authorized GET/content SHA and negative unauthorized-access response. No alternate tool/provider/hosting workaround. Once **real authenticated on-phone delivery receipt** exists, **Lil Baker** may run existing native TEST bake with original signing identity. If this route is unavailable, report the one external gate; don't recycle the old recipe or give Owner a file-transfer chore.

## 🦴 BONE WATCH / MINING FINDINGS
Actual local dependency defect in a small copied TOOL006 harness was repaired by restoring protected original modules, rather than rebuilding them. Dedupe against R-014F/recovery lessons. No new Bone ID or XP.
