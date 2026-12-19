# GPOS Atlas — Post-Funeral Road Sweep / Phase 2 Workpack

**Date:** 2026-10-16  
**Mode:** Read-only, report only.  
**Owner instruction:** "Go" following a read-only post-funeral Atlas sweep.  
**Prohibited / not attempted:** Remote Desktop Commander (RDC), local machine commands, mobile installation, account changes, database writes, credential rotation, device pairing, phone photo modification, replay of queued commands, paid subscriptions, new controller or topology.

## Plain-English conclusion
Grandma's physical phone is lost. Cloud buildings remain, but an ACTIVE deployment or ENABLED device registration is not a working road. The next repairs should preserve existing GPOS identity, historical receipts and hard gates, then prove a limited non-RDC connection. The Galaxy S8 needs a **new** device identity, not recycled Grandma credentials or work queues.

## Verified evidence — read-only queries against existing GPOS Grandma Relay Supabase

### Control plane and surviving shelters
- Supabase projects: `GPOS Grandma Relay` ACTIVE_HEALTHY, `Reminder` ACTIVE_HEALTHY, `Beerlicity pub` INACTIVE. This does not establish Beerlicity's application health or causation.
- In GPOS Grandma Relay, 28/28 listed Edge Functions have deployment status ACTIVE. These are deployment statements, not phone/PC runtime tests.
- Relevant function deployments: `grandma-relay` v72, `grandma-supervisor` v3, `grandpa-lifeboat` v5, `gpos-core` v2, `gpos-cockpit` v10; additional factory, updater and export functions exist.
- GitHub GPOSLab repository roster: three private, non-archived repositories (`Beerlicity`, `GPOS-Reminder-Dispatch`, `Crooked-Hand-Artist-Mobile`); no claim of source completeness.

### Lost phone / F1 / desktop
- `grandma_devices`: `grandma-s20fe` remains `enabled=true` but `last_seen=2026-10-11 09:13:21 UTC`; physical phone was reported lost. This identity must NOT be reused.
- `gpos_core_devices`: six device registrations exist; none recently seen in the 15-minute freshness test; two have approval timestamps and four do not. No entry was proven to be the Galaxy S8.
- `factory_f1_workers` uses a 180-second freshness limit. All three rostered worker heartbeats were stale during the sweep:
  - `worker-001-grandpa` stored offline; heartbeat 2026-10-04 20:30 UTC.
  - `worker-002-action-v06` stored online; heartbeat 2026-10-16 09:18 UTC, but over the 180-second limit at observation.
  - `worker-donkey-lifecycle-v01` stored online; heartbeat 2026-10-04 19:59 UTC.
- Grandpa Lifeboat `last_seen_at=2026-10-01 04:53:58 UTC` (agent 0.1.8), stale; deployed function is distinct from an actually working PC agent.
- F1 v0.6 primary authenticated bridge remains HOLD (disabled or unverified), `verified_at` null. Do not enable by inference.

### Old command mailboxes (read-only state and verb counts; no arguments fetched)
- `grandma_commands` for the lost phone: 7 queued diagnostic/status verbs, 27 claimed records, 1 staged record. No queued delete/write/build verb was found among those 7.
- Queued verbs: PING, RELAY_STATUS, STORAGE_STATUS, TERMUX_SELFTEST, UNIVERSAL_FINGER_DIAG, UNIVERSAL_FINGER_RECEIPT, WINDOWS_STACK_HEALTH (one each).
- Among *claimed*, past-operation verbs include BUILD_APK, GPOS_WRITE, GPOS_MKDIR, GRANDPA_BRIDGE and diagnostics; do not interpret claimed as actively executing.
- `grandma_supervisor_commands`: 1 queued STATUS; 14 claimed, including RELAY_ACTIVATE and INSTALL_APK categories. Do not replay or delete blindly.
- The deployed Supervisor function has an old `grandma-s20fe` branch that may enqueue a relay-activation command when an authorized poll happens.
- `lifeboat_commands`: 6 queued, **all expired** according to database `expires_at`, comprising 4 STATUS, 1 RESTORE_BRIDGE_LKG and 1 START_DOWNLOAD_INGRESS. The deployed Lifeboat poll function expires old queued commands and filters for unexpired ones before claim. No poll was triggered here.
- F1 v0.6 dispatch state inventory: 9 rejected credential probes, one probe_ready, two accepted jobs, one hold_credential. Rejected probes alone are not evidence of a breach.

### Deployed source review (read-only)
- In `grandma-relay` polling, queued commands are selected by registered device ID, prioritization, and creation time; no general command-age expiration was observed in that specific selection branch.
- In `grandma-supervisor`, polling is similarly scoped to device ID; it has a special old-Grandma relay activation path.
- In `grandpa-lifeboat`, queued jobs are explicitly limited by `expires_at` in the polling code.
- The old device name appears in live deployed source for Relay/Supervisor/Cockpit. Merely replacing a label or using a new phone without identity and command separation is NOT a qualified migration.

## Last-24-hour cloud activity — material additional seam
- Read-only unified logs (last 24 hours) show significant requests to `factory-f1-worker2` functions: approximately 5,327 `/publish-preview`, 3,106 `/claim`, and 1,030 `/hello` events (different aggregation queries can produce a small timing drift).
- `/publish-preview`: about 4,900 HTTP 409 conflicts and 426 HTTP 401 unauthorized responses. `/claim` was predominantly HTTP 200 (3,104); `/hello` had mixed 200/401 responses.
- Hourly 409 counts showed a cluster from about **02:00 through 09:00 UTC on October 16**, with 131 in the 09:00 hour. This overlaps the 09:18 UTC last heartbeat of worker-002, but does **not prove** the caller or root cause. No 409 events for this endpoint were observed in later hours of the checked log window; treat this as a historical high-volume cluster, not a proven current storm.
- Current deployed `factory-f1-worker2` code can return HTTP 409 for multiple distinct causes, including proof/job-spec binding failures and identity collisions. **HTTP 409 alone does not identify which check failed**.
- **ORANGE** Investigate the repeated rejected preview requests and whether any automated retry loop or quota impact exists *before restarting Worker #002*. There is no evidence of actual charges, compromise, or successful bad writes here. Never weaken the binding/identity validation merely to silence 409s.

## Distinct road states
| Road | Verdict | Evidence / limitation |
|---|---|---|
| Cloud Supabase + deployed Edge Functions | GREEN for deployment only | Not runtime connectivity |
| GPOSLab source shelters | GREEN for repository existence | Completeness unknown |
| Grandma-S20 FE runtime | RED | Reported lost; stale identity |
| Grandma command mailboxes | ORANGE | Stale work remains; no replay |
| Grandpa F1 worker + Lifeboat | ORANGE | No fresh heartbeat; no live local proof |
| Action Worker #002 | ORANGE | Stored 'online' contradicted by stale heartbeat |
| Primary F1 credential bridge | PURPLE HOLD | Unverified/disabled |
| Galaxy S8 onboarding | PURPLE HOLD | No identity proof; photos not yet verified backed up |
| Atlas physical cards / all buildings | YELLOW / incomplete | No full current physical inventory was done |

## Repair-order tickets (NOT EXECUTED)
**Ticket R1 — Identity protection.** Verify all old device dependencies and mailboxes, and specify an isolated identity for any replacement phone. Do not reuse `grandma-s20fe` secrets, identifiers or queued jobs. OWNER GATE for cloud enable/disable, revocation or credential changes. Reversible plan and evidence first.

**Ticket R2 — One existing non-RDC Grandpa road.** When Grandpa is physically available, use the previously prepared safe, non-admin `GPOS_Grandpa_Bridge_Preflight_READONLY.cmd` only if its contents and exact source are validated. Confirm file identity, services and permitted route; do not call RDC, open a generic shell or assume historical bridge hashes prove today's state. CURRENT route may have superseded the historical SSH/GrandpaGate lane: re-evaluate before choosing.

**Ticket R3 — Bounded proof ladder.** Device or worker registration → fresh heartbeat → authenticated narrow read-only status → independent receipt → Atlas status update. Never equate an HTTP health endpoint, deployed function or database `online` value with an end-to-end pass.

**Ticket R4 — S8 only after personal-data backup.** Verify copied photographs first. Evaluate smallest Android 9-supported on-demand companion. New RSA/identity and consented scopes only; no all-day Termux/SSH or background polling by default; no reset, cache sweep or root.

**Ticket R5 — Canonical reconciliation.** Marusya should append a minimal delta to the exact current Atlas/Nervous System home after confirming where authority actually resides. Preserve historical records and predecessor versions. This workpack is NOT a canonical-current mutation.

## Crew duties actually performed in this pass
- **Atlas / TOOL005 / TOOL006 / Ray:** Confirmed currentness of the documented map, identified old roads, categorized return route and required proof.
- **Gertruda / Dobby:** Kept old October 3/14 success receipts separate from October 16 liveness evidence; salvage before rebuilding.
- **Pumpkin / NDT Guy:** Examined false-GREEN/status loops and queue-replay hazards, distinguished command states and expiry handling.
- **Jerry:** Corrected mistaken Android cleanup/CRUD terminology; clarified that 'deployed', 'registered', 'enabled', 'online' and 'connected' are distinct.
- **Marusya:** Produced this scoped report; no canonical-current write performed.
- **Bone Smuggler:** Captured candidates for later appraisal.

## 🦴 Bone Watch / mining findings
1. Candidate: **Post-funeral identity and mailbox fence** — keep dead-device identities and work queues isolated before repurposing a phone; check whether old queue state expires on every command lane.
2. Candidate: **Proof hierarchy** — cloud deployment < worker heartbeat < authenticated bounded operation < independent result receipt; only later levels prove a useful road.
3. Candidate: **Different expiry semantics** — Grandma Relay/Supervisor queues should not be treated like Lifeboat's time-expiring command queue; investigate before restoring any worker.
No fabricated Bone ID or XP.

## Status / authority receipt
**FIRED:** Supabase metadata/list functions, targeted read-only SQL, selected deployed-source inspection, existing Drive/Library context, GitHub repository roster.  
**HOLD:** no device/PC operations, no re-pairing, no changes to old queues or auth.  
**NOT FIRED:** full 13×13 audit of every building, actual end-to-end worker proof, phone diagnostics, repair commands, canonical CURRENT write.  
**Next legitimate action:** After deliberate scope approval, perform bounded read-only Grandpa route requalification without RDC, or continue passive cloud inventory while waiting for access.
