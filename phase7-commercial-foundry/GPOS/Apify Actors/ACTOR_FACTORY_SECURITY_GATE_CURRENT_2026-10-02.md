# GPOS APIFY ACTOR FACTORY — SECURITY GATE CURRENT

**Date:** 2026-10-02  
**State:** 🟢 PRE-DEPLOYMENT SECURITY GATE GREEN / TWO INTENTIONAL SECRET-AUTH MAILBOX WARNINGS ACCEPTED  
**Scope:** GPOS Grandma Relay Supabase project security findings surfaced before deploying another Apify Actor.

## OWNER RULE
No new Actor deployment proceeds while an unintended Supabase exposure is open.

## REPAIR COMPLETED
### test_finger_config
- Row Level Security enabled on `public.test_finger_config`.
- No RLS policies were added intentionally: direct client table access is not part of the design.
- Direct table privileges revoked from `PUBLIC`, `anon`, and `authenticated`.
- `service_role` access preserved.
- Verification: RLS enabled; anon SELECT=false; authenticated SELECT=false; service_role SELECT=true.
- Config contains one secret; structural check only (secret value was not read/exposed): length 72 characters, >=32 requirement satisfied.

### Unintended externally executable functions closed
EXECUTE revoked from `PUBLIC`, `anon`, and `authenticated` for:
- `public.gpos_capture_backup_receipt()` — internal trigger function.
- `public.gpos_enqueue_backup_bridge(uuid,text,text)` — internal backup/Bridge enqueuer.
- `public.queue_test_finger_smoke()` — internal fixed smoke-test queuer.
- `public.set_grandma_command_priority()` — internal trigger function.

`public.set_grandma_command_priority()` also received fixed `search_path = pg_catalog`; mutable-search-path warning cleared.

### Test Finger mailbox narrowed
- `authenticated` EXECUTE revoked from `gpos_test_finger_claim(text)` and `gpos_test_finger_finish(text,uuid,text)`.
- `anon` EXECUTE remains intentionally because the device mailbox uses shared-secret authentication rather than Supabase user login.
- `service_role` EXECUTE preserved.
- Invalid-secret anon probe returned 0 rows; no command was disclosed.

## ADVISOR READBACK
- Original `rls_disabled` finding for `test_finger_config`: CLEARED.
- Mutable-search-path warning: CLEARED.
- Unintended anon/auth SECURITY DEFINER warnings for backup/smoke/trigger functions: CLEARED.
- Remaining WARNs: exactly two anon-callable SECURITY DEFINER functions, `gpos_test_finger_claim` and `gpos_test_finger_finish`. These are intentional secret-authenticated mailbox endpoints and are not classified as an open deployment blocker under the current design.
- `rls_enabled_no_policy` INFO remains expected for internal tables whose clients have no direct table grants.

## DEPLOYMENT CONSEQUENCE
Security seam that triggered the pre-deployment hold is repaired. Actor Factory may proceed to normal product/release gates; this record does not independently approve or publish a new Actor.

## CREW FIRED
- Jerry: separated actual exposure from generic advisor noise.
- NDT Guy: separated direct-table authority, RPC authority, trigger-only functions, and intended secret-auth mailbox access.
- Dobby: preserved exact privilege/readback evidence.
- Scammer: identified externally executable Bridge/smoke entry points and removed unnecessary public execution.
- Marusya: durable pre-deployment security checkpoint.

## BONE WATCH
Security lint must be interpreted by interface intent: `RLS enabled + no policy` can be the correct fail-closed design when clients have no direct grants, while `SECURITY DEFINER + public EXECUTE` must be justified endpoint-by-endpoint. A warning is not automatically a defect, but every externally callable privileged function needs an explicit reason.
