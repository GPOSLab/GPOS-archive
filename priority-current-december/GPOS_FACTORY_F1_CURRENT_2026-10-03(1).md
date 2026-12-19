# GPOS FACTORY F1 — CURRENT

Status: TINY F1 LIVE / FIRST CHA JOB HELD AT CLOUD-PICKUP GATE

## Purpose
Tiny F1 exists only to remove recurring CHA infrastructure friction.

## Live organs
- Heartbeat: automatic Grandpa probe every 2 minutes through existing Grandma/Grandpa road.
- Stale rule: Grandpa becomes effectively offline after 180 seconds without a successful heartbeat.
- Warehouse: Google Drive GPOS/CHA.
- Dispatcher: assigns only to a fresh worker with required capability.
- Receipts: factory_f1_receipts table ready.

## Worker #001
- ID: worker-001-grandpa
- Type: windows-local
- Capabilities: Windows, Python, CHA local LCM, browser.
- Google Drive private pull: NOT YET QUALIFIED.

## First production ticket
- Job: CHA ORGAN003 14/14
- Job ID: 4e8049e1-d937-41f7-a94d-a94071b2f154
- Frozen payload SHA-256: 8CC7CC8CA3246B1BE209163B61B6F5B82B8057846CAA45F37B03E13E6FAA47A0
- Drive artifact ID: 1X6SPLFrsJcQemlglZD2ZSSzQK7Y0cWYK
- Current state: HOLD
- Reason: WORKER_CLOUD_PICKUP_NOT_QUALIFIED

## Important behavior proved
F1 does not equate ALIVE with CAPABLE. Grandpa can be online while a Drive-based job is held because his cloud-pickup hand is not qualified.

## Next seam
Build the smallest zero-extra-cost cloud-pickup hand, then rerun the same frozen job without changing its SHA.
