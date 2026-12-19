# GPOS / TOOL006 — V2 Crew Roll-call Read-only Candidate / Owner's “Who Is Here?”

**Date:** 2026-11-11 (Toronto)  
**CURRENT home:** existing `/GPOS/Tool Room/TOOL-006 Mission Control/`  
**Status:** 🟢 exact source-bench test 19/19; 🟢 checker-of-checker mutation proof; 🟡 not on Grandpa, no general roster integration; 🟠 full current Character Barrel source/real live attendance missing; 🟣 release/install/learning permissions unchanged.

## Owner experience and actual problem
Owner opened the previously field-qualified local V2+Ant Farm command desk on Grandpa and typed `who is here`. The program returned `HOLD_UNKNOWN_MISSION`, correctly refusing an unsupported command. Owner response `so` means continue along the correct GPOS path, with clear baby steps and actual engineering progress—not another congratulations for a HOLD. Intended user-facing behaviour: distinguish known roles from historically executed methods and live availability; do not pretend named characters or Fairies are all active.

## Existing machinery used
- Original V2 Ant Farm and exact TOOL006 front-door source are preserved and SHA-pinned; their caller/module contracts were inspected.
- Owner field evidence `GPOS_TOOL006_SHARED_BRIDGE01_UNIVERSE_8c0b7463f1db_Receipt.json` pinned by SHA-256 `ed82cceebe2e0f5c25d703dd0fb08d36051005c9d29e45783f01daa0ae9f7341`.
- Historical report from this receipt: Mario method executed/checked in past mission; Jerry, Marusya, Farnsworth selected but NOT FIRED; zero actual Fairies and autonomous character agents recorded. This is NOT a live-current count or the entire Character Barrel.
- Source records explicitly say the full latest Character Barrel was not independently verified; do not silently substitute the 32 recovered historical slots.

## Actual candidate implementation (UNSHIPPED)
- `gpos_tool006_crew_rollcall_readonly.py`: exact-match natural query for `who is here` and noncolliding aliases; pinned source snapshot read, zero worker/model/Fairy calls, no application output changes. Unknown if no matching receipt.
- `gpos_tool006_owner_crew_readonly_entry.py`: additive, source-pinned TOOL006-local read-only admission. Calls original TOOL006 V2 admission first and requires the original to return `HOLD_UNKNOWN_MISSION`; otherwise refuses to steal an existing route. Original entry untouched.
- `gpos_tool006_local_owner_desk_v2_rollcall_candidate.py`: additive candidate wrapper: crew query calls TOOL006-local entry via isolated Python; other commands delegate unchanged to original V2 Ant Farm desk. No automatically installed live prompt hook; source-only.
- No alternate Character Barrel, command language, Ant Farm, hosted service, database, or automatic agents were created.

## QA and checker-of-checker
- Initial separate Onion suite **17/18**: `crew status` alias collided with original TOOL006 universe preview. Jerry/FLYPAPER repair: remove colliding alias, preserve original route. Retest **18/18**.
- Add independently authored benign-mixed-command negative case: `who is here and check the weather`; full bench suite **19/19**.
- Mutation test (separate disposable copy) broadened exact-intent check to substring, **recomputed and repinned its own source hashes**, and proved the broken candidate would misroute a mixed request. The independent checker failed that mutant on the intended semantic test. Real candidate unchanged, mutation result PASS.
- Tested with preserved original JOIN05 + Bridge + V2 + Ant Farm additive ZIPs in isolated source bench; original NDT two-process Ant Farm request remained operational. This is **NOT Grandpa field proof** of crew status.
- No new live workers, package install, protected source writes, learning DB writes, signing or release.

## Proper next step
**No new download for `who is here` now:** The source-backed roster is partial; keep the small read-only candidate for later integration with correct current Character Barrel/source provenance and existing V2 front door. The NEXT Grandpa field check using files ALREADY staged is the additive NDT Ant Farm mission: type `Assess the readiness of NDT Lesson 1A and next study step` in existing `OWNER >` prompt, approve only the bounded read-only review via `run`, and inspect its one-ID receipt. Stop on any HOLD; do not loop.

**Crew method contributions:** Mario/Jenny traced original entry collision and correct placement; Jerry caught terminology/Owner-burden seam; Farnsworth/Onion checked negatives and checker weakness; Marusya preserved exact evidence and staging state; Dobby/Gertruda/Bone Smuggler candidate mining only. **No real autonomous character agents or Fairies fired.**

## BONE WATCH / MINING FINDINGS
Candidate reusable finding: a new natural-language alias may collide with a preexisting Mission Control route even when each piece works independently. Before adding an alias, compare it against original admission logic, and make independent QA reject mixed requests **after** source-integrity blockers are satisfied. Candidate finding only; no new Bone/XP.
