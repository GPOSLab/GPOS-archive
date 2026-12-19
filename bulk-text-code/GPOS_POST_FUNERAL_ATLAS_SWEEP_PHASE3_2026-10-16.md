# GPOS — Atlas Post-Funeral Road Sweep, Phase 3
Date: 2026-10-16
Scope: surviving Supabase GPOS Grandma Relay cloud; read-only Atlas/Library records; targeted retirement of one obsolete recovery policy.
Owner direction: continue salvage, do NOT develop Cockpit in this chat, and leave old Galaxy S8 / Grandpa completely untouched.

## FIRED — actual cloud change
- Target: `private.gpos_pacemaker_recovery_policies` row `policy_id='relay85-reactivate-on-loss'`.
- Why: the policy was the only enabled legacy Grandma Relay recovery policy. Its `RELAY_ACTIVATE|85` routine calls `private.queue_grandma_supervisor`, whose SQL inserts specifically into the **retired** `grandma-s20fe` command queue. The old S20 FE cannot return.
- Narrow guarded update set **enabled=false** only for exact policy ID, organ `grandma-relay`, action `RELAY_ACTIVATE`, argument `85`, originally enabled=true.
- SQL `UPDATE ... RETURNING` confirmed a single row changed; subsequent independent read confirmed six Relay52/53/55/56/70/85 policies all **enabled=false**.
- Source and historical tables preserved. No queued commands changed or deleted. The independent policy toggle is reversible by Owner-directed change after a new, correctly scoped recovery design and proof.

## CONFIRMED READ-ONLY
- `grandma_devices`: `grandma-s20fe` enabled=false, last_seen 2026-10-11 09:13:21 UTC. Existing later cloud SELECT independently confirmed old identity remains disabled.
- Factory F1 jobs: 18 done, 4 failed, 5 hold. No job started or resumed.
- Worker-status view: Grandpa Worker #001, Action Worker #002, Donkey Lifecycle Worker all *effectively offline* based on heartbeat freshness. No worker reactivated in this phase.
- Old command mailboxes preserved. Relay: 27 claimed, 7 queued, 1 staged. Supervisor: 14 claimed, 1 queued (with historical done/failed records). Retired identity cannot authenticate in `grandma-relay`/`grandma-supervisor` because both check enabled=true.
- Six GPOS Core registrations remain enabled; 2 have approval timestamps and 4 do not. Ownership unverified; not disabled.
- Cloud cron jobs: `f1-lifecycle-watchdog` (jobid 2) and `gpos_pacemaker_tick_v1` (jobid 4), both scheduled every minute, both *active* (job 4 currently calls `private.gpos_pacemaker_tick_v08` despite its older job name). Neither stopped.
- Past-24h cron history at inspection: job 2 (1106 succeeded / 334 failed), job 4 (923 succeeded / 509 failed). Last observed job 4 success 2026-10-16 06:39 UTC; later executions failed or were running at time of query. Recent error classifications are predominantly timeouts; job 4 includes statement timeouts. This is a live investigation item, not proof that schedules are safe to disable.
- Database snapshot showed no blocked sessions in sampled `pg_stat_activity` and zero cumulative deadlocks for database `postgres`; those narrow checks do not explain the timeouts.
- The old `private.gpos_pacemaker_refresh_windows_stack()` reads the latest successful `WINDOWS_STACK_HEALTH` receipt without an explicit time-age predicate in that function. Candidate **false-green/stale-state** seam. Do not rewrite this function casually; trace consumers and QA first.
- `private.gpos_pacemaker_recover_bounded()` includes the exact legacy Relay85 policy gate. Now the policy is disabled, and the attempted old-device auto-recovery path is gated off at the policy layer; generic pacemaker remains active.
- Current written Nervous System map `GPOS_NERVOUS_SYSTEM_CURRENT.md` was dated 2026-09-29 and still describes the S20 FE as a live route. It is historical/stale for today's operational state. Do not use its old green markers to authorize work.

## CLASSIFY FOR ATLAS (proposed delta, not canonical edit)
GREEN KEEP: GPOS core cloud structure, Relay/Supervisor source, F1 receipts, recovered old Grandma modules, Watchdog/Pacemaker functionality, LKGs and existing policy source.
RED RETIRED: physical S20 FE, its enabled authentication identity and its Relay85 self-reactivation policy.
ORANGE DEGRADED: Grandpa, Worker2 and Donkey heartbeat roads; Pacemaker execution reliability; candidate stale-success health extraction.
PURPLE HOLD: S8 pairing/install; old queues deletion/replay; mass credential changes; stopping cron jobs; modifying other Cockpit source/production; source pruning; anything requiring laptop/RDC.

## Next highest-value software-only tasks
1. Diagnose Pacemaker v08 statement timeouts by tracing bounded function hierarchy, database query plans and logs. Avoid unproven schedule changes or extra paid infrastructure.
2. Trace stale receipt age across Pacemaker `refresh_windows_stack` and downstream Atlas/Cockpit/health dashboards; produce isolated proof before editing private SQL functions.
3. Find any other enabled device-specific recovery policies. A name like 'old' or 'temporary' does not qualify as garbage without dependency proof.
4. Reconcile the correct canonical CURRENT owner before writing to it; no competing memory/Atlas.
5. Resume Grandpa-only verification if and when available. No RDC. Protect Galaxy S8/photos before any field deployment.

## Crew QA
Jerry: established organ/road and term usage checked; no extra Cockpit.
Pumpkin: prevented fake GREEN and guarded against restoring retired Relay85.
Gertruda/Dobby: source-versus-historical proof separated.
Marusya: this is a source-grounded local receipt, NOT a canonical-current update.
Bone Smuggler: candidate 'critical-device funeral retirement must also disable automation reanimation policies', not promoted to formal Bone.

## Boundary / provenance
All cloud SQL actions ran through existing connected Supabase project `GPOS Grandma Relay` (`jovkiokgorpwfblcmyce`) on 2026-10-16. No physical device, SDK build, SSH, phone scans, remote desktop, production Cockpit code, GitHub branch mutations, paid runner, file deletion, or user photos were touched. Prior phases had separately corrected stale worker labels, expired Lifeboat queue records, and retired Grandma device auth.

## Subsequent passive performance check — useful diagnosis, NOT an optimization fix
- PostgreSQL `pg_stat_statements` historically aggregates 7,212 invocations of `select private.gpos_pacemaker_tick_v08(...) as result`; **mean time 16,642 ms**, **max time 111,867 ms** (~112 s), total ~120,022,171 ms across the statistics collection interval. This is accumulated statistics, not a last-hour average, and includes historical calls.
- `select private.gpos_pacemaker_tick_v07(...) as tick` has 5,282 aggregated calls, mean time 3,042 ms, max time 67,336 ms.
- These support a **heavy/slow Pacemaker v08** hypothesis consistent with recent statement timeouts. They do not isolate a specific slow statement or prove resource billing.
- No `EXPLAIN ANALYZE`, manual Pacemaker tick, schedule change, function replacement or database migration was executed. Do not execute mutating diagnostics just to get a performance trace.
- Next software-only QA: profile the Pacemaker v08 subcall hierarchy using existing passive execution data; prioritize reducing redundant work rather than buying more infrastructure, subject to isolated regression proof.
