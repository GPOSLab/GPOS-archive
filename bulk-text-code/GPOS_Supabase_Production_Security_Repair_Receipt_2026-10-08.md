# GPOS Supabase Production Security Repair — Execution Receipt

**Local date:** 2026-10-08 (America/Toronto), approximately 23:31–23:34 EDT  
**Supabase project:** GPOS Grandma Relay (`jovkiokgorpwfblcmyce`)  
**Authorization:** Owner explicitly approved controlled production security repair, prerequisites, staged implementation, tests, and a safety stop.  
**Scope:** Public data-table access and closely related Factory F1 privileged database RPC/view access.  
**Status:** TWO PRODUCTION MIGRATIONS APPLIED; target security assertions PASS; residual review items remain.

## Production migrations recorded by Supabase

1. `20261009033129` — `gpos_f1_cha_rls_service_only_20261008`
2. `20261009033213` — `gpos_f1_privileged_rpc_access_service_only_20261008`

## Stage 1 — Nine exposed tables and one view

The migration revoked privileges from `PUBLIC`, `anon`, and `authenticated` on each table below, enabled Row Level Security, and preserved pre-existing `service_role` privileges:

- `public.factory_f1_artifacts`
- `public.factory_f1_job_specs`
- `public.factory_f1_job_templates`
- `public.factory_f1_jobs`
- `public.factory_f1_payloads`
- `public.factory_f1_pickup_tokens`
- `public.factory_f1_receipts`
- `public.factory_f1_workers`
- `public.gpos_cha_mobile_release`

It also set `public.factory_f1_worker_status` to `security_invoker=true` and revoked table privileges on that view from `PUBLIC`, `anon`, and `authenticated`.

**Validation:** 9/9 target tables RLS enabled with no effective public/signed-in role access; 9/9 still accessible with the necessary `service_role` privileges; status view correctly configured and accessible by `service_role` only among tested client roles. Supabase security advisor no longer lists missing RLS on those tables or the `security_definer_view` warning.

## Stage 2 — Nine privileged RPCs

Revoked `EXECUTE` from `PUBLIC`, `anon`, and `authenticated` on these existing functions, preserving `service_role` execution:

- `public.f1_v06_claim_packet(uuid,text)`
- `public.f1_v06_fail_closed_selftest()`
- `public.f1_v06_record_result(uuid,text,integer,text)`
- `public.f1_v06_seed_current()`
- `public.f1_watchdog(interval,interval,interval)`
- `public.f1_worker_correlation_ok(text,uuid,text)`
- `public.factory_f1_dispatch(uuid)`
- `public.factory_f1_heartbeat_tick()`
- `public.factory_f1_issue_pickup(uuid)`

**Validation:** 9/9 RPCs denied `anon` and `authenticated`; 9/9 still executable by `service_role`. Advisor warning count for anonymous-callable privileged functions fell **14 to 5**, and authenticated-callable count **12 to 3**.

## Operational checks

- Supabase project status: `ACTIVE_HEALTHY` after both migrations.
- Worker2 heartbeat recorded 20 seconds old at final SQL assertion checkpoint.
- Grandma device seen 152 seconds prior to that checkpoint.
- 9/9 table, 9/9 RPC, and 1/1 view security assertions passed.
- In a recent 5-minute API log sample, REST success responses included 1,017 HTTP 200, 91 HTTP 204, and 5 HTTP 201; function responses included 103 HTTP 200 and 138 HTTP 204. No HTTP 401/403 or 5xx in that sample.
- `factory-f1-worker2/publish-preview` returned many HTTP 409s in the sample. HTTP 409 was observed before and after migration. The reason is **not proven**; investigate separately, do not conflate with permission rollback.
- No synthetic job, new worker, device configuration, deployment, or credential changes were made.

## Residual items — NOT FULL GREEN

1. **Five anonymous-callable security-definer functions** remain: `f1_worker_claim`, `f1_worker_lifecycle`, `f1_worker_queue_finish`, `gpos_test_finger_claim`, and `gpos_test_finger_finish`. The three worker RPCs check stored token hashes. The Test Finger RPCs accept a secret parameter, but its strength and full validation were not tested. These remain under a separate bounded review, not an automatic change.
2. **Three mutable function search-path warnings** remain for `f1_lifecycle_guard`, `factory_f1_grandpa_receipt_sync`, and `gpos_throttle_grandma_last_seen`.
3. **45 RLS-enabled/no-policy INFO notices** remain, including the nine intentionally service-only tables. These do not prove an exposure; access models must be assessed individually.
4. External secondary Grandpa direct-client behavior has not been physically smoke-tested. Grandpa is no longer the primary machine, but optional compatibility should be tested before declaring a full fleet GREEN.
5. The existing deployment HOLD must be reviewed independently after complete end-to-end checks; this repair does not automatically clear it.

## Recovery and further changes

The two migrations were atomic per-stage and recorded in Supabase migration history. **Do not automatically reverse them:** disabling RLS or restoring previous broad public grants would recreate confirmed security exposures. If a legitimate client fails, first diagnose caller role and route it through an authenticated Edge Function or another least-privilege path. Any rollback that reopens public access requires a new explicit Owner security decision.

**Earlier draft file:** `GPOS_Supabase_Security_Repair_DRAFT_DO_NOT_RUN.sql` is superseded by the above live migrations; do not execute the old draft. No recurring paid services or cloud resources were created.

## GPOS Owner-facing verdict

**GREEN:** Targeted exposed-table and nine-RPC permission repair applied and verified.
**YELLOW:** Credential-protected remaining RPCs, mutable search-path functions, HTTP 409 publish-preview behavior, and direct secondary-worker compatibility require further proof.
**PURPLE:** Existing production expansion HOLD is not automatically released.

**Bone Watch:** Strengthened known cross-layer security procedure (table grants + RLS + view invoker + function EXECUTE + live smoke evidence); no permanent Bone, new authority, or statistic awarded.

## Additional explicitly post-migration live API evidence

An API log query restricted to events **after 2026-10-09 03:32:20 UTC** (after Stage 2 migration) found successful HTTP 200 requests on these existing paths:

- `factory_f1_jobs`: 3
- `factory_f1_receipts`: 3
- `factory_f1_workers`: 3
- `gpos_cha_mobile_release`: 3
- `factory_f1_worker_credentials`: 126
- `rpc/f1_worker2_internal_claim`: 46

This independently corroborates that critical service-mediated reads and internal RPC polling still worked after the access-control change. It does not prove every external client or full device workflow was exercised.
