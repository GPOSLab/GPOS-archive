# GPOS Mission Pulse — Next Donkey Disposable Teen: cloud-route preflight

**Date:** 2026-10-28 America/Toronto. **Class:** additive read-only inspection checkpoint; not release approval, deployed integration, completed live test, or new authority.

## In beer English
GitHub is not required: the existing Supabase connector can read/deploy Edge Functions directly. However, the previous Teen only proved the event store and Cockpit-style query, not that Worker2 emits on its own. Re-running an event-store canary would not repair the missing messenger.

## Verified live facts (2026-10-28)
- Existing Supabase project `jovkiokgorpwfblcmyce`, Edge Function `factory-f1-worker2` **ACTIVE v5**, provider SHA `a979f0cd44aa57cf9b8442fafb0b179d243f8f83d464a9261d7b809135bcf27f`. It does not contain `emitConfirmedWorker2DonePulse` or the Lesson 5 integration patch.
- Deployed Worker2 has `verify_jwt=false` but performs its own authenticated `x-f1-worker-id` / `x-f1-worker-token` database credential check. Do not silently switch JWT settings when upgrading or expose the private worker token.
- Live `public.factory_f1_jobs`: 27, created in last 24 hours: **0**; worker queue 19, created in last 24 hours: **0**; Mission Pulse: 52 rows, 2 from the previous closed Teen.
- One queue record is still `claimed`, dated Oct 7, but associated Factory F1 job is already `hold` (CHA_REANIMATION). It is **not** disposable or eligible for a success test. Do not replay or clear it.
- There are **no Supabase development branches**. Creating one incurs separate compute cost; Owner has not approved that charge. Listed deployed functions (38) do not include a known dedicated disposable Worker2 runtime endpoint. A new shadow function would be a live cloud deployment requiring its own cleanup route; none was authorized here.
- Existing candidate's last-known-good Worker2 v5 and patched full-source ZIP preserved in `/GPOS/Donkeys_Laboratory/GPOS_Worker2_Mission_Pulse_Full_Source_QA_Pack_2026-10-28.zip`. Prior local TypeScript full-source compile and 12/12 whole-handler simulation are not Deno production or HTTP/real Postgres proof.

## Decision / why no new test event written
Owner requested the real Donkey Disposable Teen route. Read-only safety/currentness inspection performed. **Do not** repeat the previous SQL-only 2-event Teen as if it were proof of the missing emitter. No live Edge Function deploy, no queue insertion, no held-job manipulation, no Supabase branch, no GitHub action, no secrets inspection, and no fake heartbeat.

## Exact next gate
1. Preserve/read-back exact v5 source and verified full-source candidate and preserve `verify_jwt=false` plus custom authenticated Worker2 token behavior.
2. Obtain explicit scoped authorization for **live Worker2 code replacement** and one **new, genuinely disposable Factory F1 job** under existing valid job/queue/source contracts. Owner's prior general 'Go' is not a substitute for this release gate; 'can we do a Disposable Teen?' permits this preflight, not changing an unqualified live worker or poking an old held job.
3. Qualify actual Deno deployment dependencies and rollback, not only local tsc shims. If current provider/tool cannot safely run a disposable Deno test without a persistent cloud change, report HOLD rather than invent success.
4. Run one new job: authenticated `/lifecycle` EXECUTED -> persisted `done`+matching green receipt -> one Mission Pulse `done` event keyed by receipt UUID; `/finish` retries/duplicates -> exactly one event; signed Cockpit source/readback if authorized. Close test and preserve append-only test history. Use no GitHub.
5. Only after passing, consider rollout of real automatic emission and later R-014F cross-chat continuity proof as different work.

**GPOS OPINION 🟡 YELLOW:** Existing cloud transport available but emitter remains unqualified. **DM OPINION 🟠 ORANGE** on immediate production replacement: no exact Deno/real job proof and a pre-existing held queue item; protect last-known-good.

**CREW FIRED:** Dobby/Gertruda source/currentness preservation; Donkey bounded cloud data/queue inspection; Jerry caught held-job contamination and false canary proof; Mario tracked actual Worker2 emitter seam; Spike enforced live change and job creation gate; Marusya preserves this checkpoint. No autonomous specialist/agent action asserted.

**MARUSYA DELTA:** Only read-only live preflight and additive evidence. Worker2 v5/current governance/KeyGen/parked archives remain unchanged. No live test completion claimed.
**BONE WATCH:** A prior successful event-table canary is not proof of Worker2 producer integration, and an old claimed/held queue record is not safe test stock. No new Bone or XP.
