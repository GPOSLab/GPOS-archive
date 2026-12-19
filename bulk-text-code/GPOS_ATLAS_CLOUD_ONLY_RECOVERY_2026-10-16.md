# GPOS Post-Funeral Atlas — Cloud-Only Sweep and Executed Repair

**Date:** 2026-10-16 (Toronto, EDT). **Scope:** surviving cloud/connector resources, affected Grandma/Grandpa roads. **Authority:** Owner: “Do all these sweeps and checks and fix that doesn't require a computer laptop.” No computer, telephone, RDC, SSH, shell command to machines, firmware, installation or cloud service activation used.

## Executed change (one narrow reversible cloud-state correction)

Supabase GPOS Grandma Relay project, `public.factory_f1_workers`, guarded update of precisely two rows whose `status` was `online` although their heartbeat exceeded their own 180-second timeout:

- `worker-002-action-v06`: stored `online` -> `offline`.
- `worker-donkey-lifecycle-v01`: stored `online` -> `offline`.

Condition required stale heartbeat and exact worker IDs; credentials, queues, capabilities, timeout settings, job assignments and devices were unchanged. SQL readback of `public.factory_f1_worker_status` showed the two recorded/effective states `offline/offline`, as well as Grandpa Worker #001 `offline/offline`. A fresh `f1_worker2_internal_hello` is designed to mark Worker #002 online again when it really checks in. No automated worker start/stop took place.

## Executed change 2 (expired Lifeboat command reconciliation)

Six rows in `public.lifeboat_commands` for `grandpa-desktop-erc405g` had `state='queued'` despite their `expires_at` times being in the past. Read-only source inspection confirmed the existing Lifeboat `/poll` handler itself changes precisely these rows to `state='expired', completed_at=now()`, and never delivers expired commands. Applied the same conditional update with exact device ID and expiration predicate; returned six affected rows: four `STATUS`, one `START_DOWNLOAD_INGRESS`, and one `RESTORE_BRIDGE_LKG`. **No commands were executed, erased, or requeued.** Verified result: 24 `done`, 6 `expired`, 3 `failed`, **0 `queued`**. No triggers attached to this table.

## Read-only findings

1. Supabase: Grandma Relay and Reminder projects `ACTIVE_HEALTHY`; Beerlicity project `INACTIVE`. No causal inference for Beerlicity.
2. Grandma Relay: 28/28 Edge Functions listed ACTIVE (deployed, not proof that any companion is connected). Source search of all 28 functions for literal `grandma-s20fe` found four: `grandma-relay`, `grandma-supervisor`, `gpos-cockpit`, `gpos-cha-mobile`. The Cockpit and CHA Mobile code includes operations that can enqueue to that old identity; do not mistake them for an authorized S8 route.
3. `grandma-s20fe` device record still enabled, last seen 2026-10-11 09:13 UTC, despite the physical phone's reported loss. **NO device revocation or credential rotation performed.**
4. Six `gpos_core_devices` registrations have stale/null last-seen timestamps, no confirmed S8 identity. Do not reuse old identities.
5. `grandpa-desktop-erc405g` Lifeboat last seen 2026-10-01 04:53 UTC, stale. Grandpa Worker #001 last heartbeat 2026-10-04 20:30 UTC, stale.
6. F1 `primary` bridge remains disabled/credential-unverified. Nine historical rejected credential probes were recorded; this alone does not indicate a breach. No new probe was sent.
7. Grandma Relay outstanding counts: 7 `queued`, 27 `claimed`, 1 `staged`. Supervisor: 1 `queued`, 14 `claimed`. All seven queued Relay commands were diagnostic/status verbs; claimed records include BUILD_APK and GPOS_WRITE; **none were replayed**. The six previously queued Lifeboat commands had expired; this sweep reconciled them to `expired` via the existing code-equivalent expiry transition. They were never delivered.
8. Worker #002 preview-publication endpoint: 4,900 HTTP 409 events in the available last-day logs; by hour the burst appeared 02:00–09:00 UTC October 16. Source returns 409 for several proof/identity mismatches; exact error reason cannot be inferred from status alone. The latest 60-minute endpoint query returned no matching entries; there is no evidence the high-volume pattern remained active in that window. No source was patched and no endpoints disabled.
9. GPOS `factory_f1_worker_status` view calculates `effective_status='offline'` for heartbeats older than timeout. F1 primary dispatch uses that effective status. No reason to rewrite timeout logic based on present evidence.
10. Scoped SQL RLS inspection: the inspected `factory_f1_*`, `grandma_*`, `gpos_core*`, `lifeboat_*` base tables returned `relrowsecurity=true`; full security and performance advisor tools both timed out. Not a full authorization-policy audit.
11. GitHub GPOSLab private repositories and previously found Google Drive historical F1 milestone remain potential source/provenance. This sweep did not build/test packages or prove Grandpa connectivity.

## What was intentionally NOT changed

- Dead Grandma's enabled identity or credential; six stale Core registrations (identity revocation affects auth and needs exact Owner gate).
- Old command queue states (historical evidence, possible replay; needs per-command review and explicit disposition).
- F1 bridge disabled/unverified state; no auth bypass.
- Cockpit/CHA Mobile hardcoded old identity (code patch/deployment requires independent regression and authorization).
- Worker #002 repeated-409 client/server code (root cause not proven; no recent burst in latest window).
- Any phone/laptop, photograph, file, GitHub repository, Supabase project pricing tier, or new subscription.

## Order of next gates

**G1 (Owner-gated, cloud only):** Explicitly approve revoking the lost `grandma-s20fe` identity after dependency check, and separate any new S8 identity and credentials; do not adopt or replay the old queued jobs.

**G2 (Owner-gated, cloud only):** Audit pending old queues and static old-identity code; prepare precise non-destructive patch, test it independently, stage release candidate; no blind production deployment.

**G3 (physical later):** With Grandpa powered and existing permitted non-RDC road available, verify bridge/worker runtime with fresh heartbeat + authenticated bounded PING + signed receipt. No remote-desktop connector.

**G4 (physical later):** Back up S8 photographs, validate backups, then determine whether to deploy a minimal read-only GPOS companion; don't make S8 replacement of the S20 FE full build machine.

## GPOS two opinions / crews

- **GPOS:** 🟢 Worker metadata and Lifeboat expiry consistency corrected; 🟠 old device roads stale; 🟣 identity/queue/auth/deployment changes held.
- **DM:** Agrees. Successful read-only discovery plus one safe cloud correction. Bigger 'fixes' require actual machine or explicitly scoped higher-impact authorization.
- **Atlas/Ray:** Existing roads, not a new HQ. **TOOL005/006:** currentness and existing-route selection. **Pumpkin:** no retries/broken-loop false-GREEN. **NDT Guy:** deployment/heartbeat/end-to-end proof distinction. **Jerry:** corrected roads terminology; no CRUD. **Marusya:** this is a proposed checkpoint, not an update to canonical CURRENT. **Gertruda/Dobby:** preserved provenance. **Mayya:** future new-phone user-questions/support fit, no live helper claimed.

## Bone Watch / Mining Findings

Candidate reusable safeguards: (a) effective worker status must outrank stale `online` labels; (b) don't hand lost-device queues or credentials to replacement devices; (c) rejected HTTP 409 bursts deserve retry/backoff analysis and bounded alerts, not premature bypass. Not yet appraised as new Bones; no XP awarded.
