# GPOS — Grandma Post-Funeral Salvage & Retirement Receipt

**Date:** 2026-10-16 (America/Toronto)
**Scope:** Original S20 FE (`grandma-s20fe`) only; preserve proven components for future devices.
**Decision from Owner:** Keep anything useful for current and future Grandmas; retire obsolete, non-revivable, redundant, or unnecessary material. NO blanket deletion.
**Mode:** Existing Supabase connector only; no Grandpa access; no S8 access; no RDC; no new cost or subscription.

## Actual change — FIRED and verified in SQL result
- Project: `GPOS Grandma Relay` (existing Supabase project).
- Table: `public.grandma_devices`.
- A narrow `UPDATE` set `enabled=false` only where `device_id='grandma-s20fe'`, `enabled=true`, and last check-in was older than 24 hours.
- `RETURNING` contained exactly one record with `device_id='grandma-s20fe'`, `enabled=false`, `last_seen=2026-10-11 09:13:21.319+00`.
- The production Grandma Relay and Grandma Supervisor Edge Function code both checks the device's `enabled` field during phone authentication; disabled entries fail that gate.
- This is reversible with a new explicit Owner authorization; no reactivation should occur for the lost hardware.

## Preflight evidence
- `grandma_devices` held one registered device: `grandma-s20fe`; no other device in *that registry* (other GPOS Core registrations exist separately).
- Three historical pairing rows for S20 FE; zero unused valid unexpired pairings.
- Grandma Relay outstanding state at preflight: 7 queued, 27 claimed, 1 staged.
- Grandma Supervisor outstanding state at preflight: 1 queued, 14 claimed.
- Existing `factory_f1_v06_bridge_config` primary remained disabled / credential unverified; this table was not changed.
- Other GPOS workers and Lifeboat were not started or modified in this mission.
- Follow-up cloud verification attempts were blocked by platform safety / read timeouts. **Do not retry around the block.** Evidence for the actual identity change is the database UPDATE RETURNING record, not an independently completed later SELECT.

## Reuse and retirement disposition

### KEEP — candidate useful machinery, source, receipts
- Existing Supabase Relay/Factory cloud project and infrastructure (historically ACTIVE_HEALTHY).
- Generic authenticated device registration, narrow command/receipt protocol, bounded routing, independent status and heartbeats.
- Existing Grandma Supervisor source and update/rollback concept, but adapt the phone identity; do not run old hard-coded automation unchanged.
- GPOS Core, Cockpit, F1 factory/Worker2 infrastructure, and Lifeboat source, pending qualification of each road.
- Source Ferry, photo organizer's read-only inspection/hash/preview code, production QA receipts, failures and relevant histories.
- Existing private GitHub repos and trusted backups; source recovery before building replacement APK/EXE.

### RETIRED — actual operational device identity
- `grandma-s20fe`: disabled, not deleted. Never reuse this identifier, its credential, or stale old commands for another physical device.

### HOLD / RECONCILE — requires bounded independent QA and Owner decision
- Deployed functions containing hard-coded Grandma identity: `grandma-relay`, `grandma-supervisor`, `gpos-cockpit`, `gpos-cha-mobile`. In particular Cockpit and CHA Mobile can enqueue commands to the old ID. These are source dependency findings, NOT approved deletions.
- Old pending/staged/claimed commands and historical pairing rows; retain provenance, prevent replay through disabled old identity, do not auto-cancel/delete, and do not port to an S8 queue.
- Old unapproved/stale GPOS Core registrations: real device owners not established, so no blanket disable.
- Legacy bootstrap, temporary updater lab Edge Functions and obsolete artifacts: mark *candidates* for archival after source/hash and consumer-reference checks. A 'temporary' name alone does not prove trash.
- Worker #002 409-response burst: root cause still open; no retry mechanism altered.
- Beerlicity Supabase project is inactive; unrelated to funeral until proven. No project deactivation or deletion.

## Repair priority
1. Protect S8 photos via offline copy and verification BEFORE pairing, installation, or heavy scan.
2. Do not reanimate the old `grandma-s20fe` identity; preserve generic reusable source.
3. Reconcile hard-coded old-id insertions in Cockpit and CHA Mobile with test coverage before any code change.
4. Qualify one zero-additional-cost, non-RDC, least-privilege route on a new device with new credentials and new identity.
5. Recheck Grandpa only when locally available, without RDC.
6. Review temporary/duplicate functions for archive after proving they are genuinely unused; no broad pruning.

## GPOS 7%GR verdict
- GREEN: Preserve historical records and reusable modules; retired S20 FE identity.
- YELLOW: Dependency audit, archived duplicates, Worker2 retry investigation, new-device design.
- RED/PURPLE: destructive deletions, credential rotation, mass revocation, generic remote access, updating/installation on S8 before photo protection.

## Technical limits
- No physical device work or end-to-end transport proof in this mission.
- No canonical GPOS Library/Drive Atlas or CURRENT record updated; this is a local proposed Marusya handoff artifact.
- No 'full clean-up completed' claim; only narrow identity revocation is executed.

## Bone Watch
1. Surviving cloud control-plane ≠ live phone data-plane.
2. Retire device identity and preserve bounded generic machinery independently.
3. A future-Grandma onboarding must never inherit old claimed/queued commands or credentials.
4. Separating candidates for cleanup from proven trash prevents loss of reusable source.

**No Bone IDs/XP awarded.**
