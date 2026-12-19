# GPOS — Factory F1 privileged RPC static security review | phone-only continuation

**Date:** 2026-11-22 (America/Toronto)  
**Existing receiving home:** `/GPOS/Tool Room/TOOL-006 Mission Control/`  
**Work order:** Owner's “Action” following `GPOS_TOOL006_PHONE_HEALTH_SANITY_2026-11-22.md` and its recommended three-function security review.  
**Action class:** Read-only source/metadata inspection. No RPC invocation, test worker, token lookup, privilege change, SQL mutation, cloud deployment, Grandpa access, expense, installed Skill change or protected-original change.

## My English — actual result

**🟢 INTENTIONAL EXISTING CONTRACT CONFIRMED IN SOURCE:** The October 8 production security repair intentionally left three credential-protected Factory F1 worker RPCs callable by `anon` and `authenticated`, while revoking access for nine other privileged RPCs and restricting service-only tables. The old checkpoint explicitly describes the three worker RPCs as stored-token-hash guarded. This is an existing, Owner-scoped compatibility decision, **not** an accidental novel exposure discovered in November. `GPOS_Supabase_Production_Security_Repair_Receipt_2026-10-08.md` is the original provenance. The October 8 `DRAFT_DO_NOT_RUN` was superseded by its executed migrations, **not** a new change recipe.

**🟢 LIVE STATIC CHECK:** Direct SELECT-only `pg_catalog.pg_proc` / `pg_get_functiondef` inspection in connected GPOS Grandma Relay (`jovkiokgorpwfblcmyce`) confirmed the active definitions for:

- `public.f1_worker_claim(text,text)` — `SECURITY DEFINER`; validates an enabled worker's supplied token SHA-256 against `public.factory_f1_worker_credentials` before queue claim; uses `FOR UPDATE SKIP LOCKED` and checks job/assigned-worker boundaries.
- `public.f1_worker_lifecycle(text,text,uuid,text,text,text,text,text)` — same enabled-worker SHA-256 credential preflight; checks exact job / command correlation through `f1_worker_correlation_ok`, assigned worker and permitted job-state/event transitions before mutation. No function invocation performed in review.
- `public.f1_worker_queue_finish(text,text,uuid,text,text,text)` — same enabled-worker credential preflight; updates queue only for matching worker/job/command with claimed state and an enumerated outcome.

All three are executable by `anon`, `authenticated` and `service_role`, and all explicitly set `search_path` to `public, extensions`. Direct role metadata SELECT also returned:
- `anon` / `authenticated` `CREATE` on `public` and `extensions` = **false** for each tested combination.
- `anon` / `authenticated` direct `SELECT` on `public.factory_f1_worker_credentials` = **false**.
- `anon` / `authenticated` direct `UPDATE` on `public.factory_f1_worker_queue` = **false**.

**🟡 RESIDUAL NOT PROVEN:** Token issuance entropy, storage exposure outside this table, rotation/revocation practice, replay resistance across the broader worker protocol, actual real-client compatibility, all possible authorization bypasses and dynamic negative tests were **not** proven by this static read. Use of bare SHA-256 for high-entropy bearer tokens is an existing design fact; adequacy depends on token strength and handling. Do not call this an independent penetration test, an external auditor or a guarantee of complete security.

**🟠 ADVISOR WARNING INTERPRETATION:** Supabase lints correctly report elevated execution grants; that does not itself prove these functions permit unauthorized work. Original October 8 decision deliberately retained them. Preserve the warning as an *intentional public-callable credential boundary with unqualified token lifecycle*, not “confirmed compromise” or “must revoke immediately.” Do not weaken existing per-request authentication or assume user-facing public RPC is desirable forever.

**🟣 OWNER HOLD:** No blanket revoke/grant; no conversion to `SECURITY INVOKER`; no token change/rotation, Edge Function refactor, host/Grandpa wake, test RPC calls, installations, deployment or extra spending. Any migration requires explicit scoped Owner authorization plus caller compatibility assessment. An arbitrary denial would risk breaking the previously approved worker protocol.

## Reroute / smallest next useful evidence

1. **KEEP** existing October 8 production security repair; this read-only review resolves the immediate three-function identity/intent question without repeating previous repair work.
2. **NEXT PHONE-ONLY (when materially needed):** inspect the *existing exact worker-token issuance/rotation and current external caller route* from approved current source, without inspecting or printing token values; identify concrete lifetime/compatibility risks. Do not start a broad audit or trigger jobs merely to test the warning.
3. **KEEP separate:** Factory F1 RPC access, stale Mission Pulse heartbeats, GPOS native TOOL006 ingress, and Grandpa Qwen runtime are distinct evidence/proof systems; none becomes GREEN because of this database review.

## Actual specialist effect / continuity

**Tom/Border Control:** existing intentional authenticated worker boundary identified; privilege mutation held. **TOOL005/Ray + Jim:** October 8 executed original supersedes earlier draft, avoids treating November advisor as newly discovered flaw. **Mario/Luigi:** direct RPC gateway distinguished from unavailable TOOL006 host ingress. **AntiSKID/Farnsworth method:** compared three live function bodies + read-only privilege metadata to the historical approval; no functional negative test asserted. **Jerry:** avoided unnecessary Owner wake-up, no blanket revocation. **Marusya:** this additive source-pinned same-job return to the existing TOOL006 home only after Library upload/readback confirmation. **Dobby/Gertruda/Bone Smuggler:** reusable finding held as MERGE candidate, no Bone/XP.

**GPOS OPINION:** 🟢 intent and embedded token check confirmed by actual source; 🟡 token lifecycle/complete enforcement assurance remains unqualified; 🟣 live permission changes HOLD.  
**DM OPINION:** AGREE: protect compatibility, preserve warnings without false-RED/fake full-GREEN, and stop before unnecessary scope expansion.

### 🦴 BONE WATCH / MINING FINDINGS

Candidate MERGE in existing Factory F1/Tom/AntiSKID currentness: a privileged-function linter finding must be checked against **prior approved grants + current function-level authentication + actual role permissions** before issuing a security-repair recommendation. No new Bone or XP created.
