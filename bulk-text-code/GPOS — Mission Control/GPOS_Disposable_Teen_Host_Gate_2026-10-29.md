# GPOS — Disposable Teen plugin: native host connection gate

**Date:** 2026-10-29, America/Toronto. **Scope:** Existing GPOS plugin + Supabase + GPOS Own Linux Bench LAB01. Owner said GO for the actual connection. Owner explicitly forbade RDC, and previously ruled out GitHub Actions and Netlify for this work. No KeyGen work authorized here.

## Verified now

- ChatGPT's installed `Disposable Teen` MCP tool answered `get_bench_status` and `get_last_local_bench_receipt` directly. Both are read-only, historical-data queries. Status returned `native_execution_host=OFFLINE_NOT_CONNECTED`, `command_dispatch=NOT_AVAILABLE`, `execution_status=NOT_RUNNING`. The historical local result is 12/12 application tests and 12/12 bench checks, Linux x86-64.
- Existing LAB01 native Go bench executable and pinned test fixture exist at `/mnt/data/GPOS_Disposable_Teen_Own_Bench_LAB01_2026-10-29/`. Prior receipt records an actual local child-process test. The bench only binds to loopback and is **not** a remote service.
- Current read-only Supabase `public.factory_f1_workers` inspection found: `worker-002-action-v06` label `online`, last heartbeat `2026-10-27 23:21:42.829762+00`; `worker-001-grandpa` offline, last heartbeat `2026-10-04 20:30:02.601+00`; `worker-donkey-lifecycle-v01` offline, last heartbeat `2026-10-04 19:59:11.46509+00`. None proves a currently running Linux bench. A stale status label cannot be treated as host liveness.
- This session's local container cannot resolve `jovkiokgorpwfblcmyce.supabase.co`; a direct HTTPS POST to the plugin endpoint failed at DNS, without reaching the service. This is a **session container limitation**, not proof the externally callable ChatGPT plugin is down.
- Current Supabase Edge Functions limits (documented) include approximately 2 seconds CPU per request and finite worker wall-clock duration; these are unsuitable as an unrestricted native Go/Python subprocess host.

## Result

**NO NEW LIVE NATIVE CONNECTION.** Plugin metadata read path WORKS, executing Linux worker OFFLINE. No GitHub job, remote desktop, Netlify site, production Supabase mutation, new credential, device install, new autonomous worker, job dispatch, KeyGen test, or spend occurred during this host-gate inspection.

## Smallest next stage

An actual qualified and authorized Linux x86-64 host with Python 3 and durable running processes, network egress to Supabase, and a supported secret store must be provided or made accessible. The native bench must stay bound to loopback; connect with an authenticated, allowlisted outward-polling worker, not public unauthenticated command execution. Reuse GPOS's existing Donkey Lab/worker credentials and job/receipt patterns only after verifying applicability and current authority. One exact pinned test and receipt handoff can then prove ChatGPT tool → authenticated cloud → worker → actual job → receipt. Current `get_bench_status` is a historical/public reporting tool, not authorization to dispatch.

**Owner gate:** no host selected; do not assume free, permanent infrastructure exists or silently activate forbidden routes. If a host is offered later, qualify its actual isolation, uptime and egress before connecting it.

**GPOS:** YELLOW plugin live; ORANGE native-host seam. **DM:** Stop repeated synthetic testing; need host availability, not another tool wrapper. **BONE WATCH:** stale `online` worker labels are not liveness receipts. Candidate only; no XP/Bone awarded.
