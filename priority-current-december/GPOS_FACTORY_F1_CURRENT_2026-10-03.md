# GPOS FACTORY F1 — CURRENT

Date: 2026-10-03
Status: 🟢 TINY F1 FIRST QUALIFIED SLICE GREEN
Purpose: remove recurring CHA infrastructure friction without paid services.

## Live F1 organs
- Heartbeat: automatic Grandpa probe every 2 minutes.
- Stale rule: Worker #001 becomes effectively offline after 180 seconds without a successful heartbeat.
- Warehouse: Google Drive `GPOS/CHA`.
- Dispatcher: assigns only to a fresh worker with required capability.
- Receipts: `factory_f1_receipts` binds results to exact job/artifact identity.

## Worker #001 — Grandpa
- ID: `worker-001-grandpa`
- Type: `windows-local`
- Current status: ONLINE / heartbeat GREEN.
- Qualified capabilities now include: Windows, Python, CHA local LCM, browser, factory cloud pickup, CHA Organ-003 run.
- Grandpa remains a local Windows/fallback worker, not the canonical warehouse.

## First production ticket — GREEN
- Job: CHA Organ-003 14/14
- Job ID: `4e8049e1-d937-41f7-a94d-a94071b2f154`
- Frozen harness SHA-256: `8CC7CC8CA3246B1BE209163B61B6F5B82B8057846CAA45F37B03E13E6FAA47A0`
- Drive artifact ID: `1X6SPLFrsJcQemlglZD2ZSSzQK7Y0cWYK`
- Package SHA-256: `15FC033A014FB3AB7E1F91DEDF47537F871FECB4D4B74E54772B01DEA9E0B56F`
- Cloud pickup receipt: GREEN, 4,711 bytes, exact package SHA.
- Grandpa destination harness hash: exact frozen harness SHA.
- Organ-003 execution: 14/14 GREEN.
- Factory receipt ID: `a04937a8-a192-44b9-8673-ce81ccb3160b`
- Receipt marker: `FACTORY_F1_CHA_ORGAN003_GREEN`.

## Regression / current nervous system
- Grandma current relay: Relay46.
- Relay marker: `GPOS_GRANDMA_RELAY_CLIENT_V46_FACTORY_F1_ORGAN003_RUN`.
- Grandpa Bridge restored to canonical `v1.10.21` after a temporary F1 wrapper experiment was removed.
- Current v1.10.21 wrapper SHA-256: `25EC88DBFD0C4C9F6F759FAE2BD1C7BADCA5CAB3E0D21EFF68978577E22B3F70`.
- v1.10.21 base SHA-256 reported by `GPOS_VERSION`: `A10FAC1C98AD767F9DFA810B75B9CEEA8E66703B5928410A753425D2C97DD2FD`.
- Post-restore factory Organ-003 regression command: `6b35c0a6-81e2-4e39-b056-7f727276f3b9`.
- Post-restore result: 14/14 GREEN.

## Preview road
- Fresh `GPOS_CHA_ORGAN2_REAL_SMOKE_PREVIEW` completed GREEN through Relay46.
- Source SHA-256: `4413139E8EBCE5EA9A214747FB9979A935FECC8947E37EDEC7C1F2FE0D0ECE85`.
- Source: 512x512 / 395,813 bytes.
- Preview SHA-256: `15C789DB5CFEBA5CDC4EE5DCB2415801E021E4C46AD7CCAC466656306AB9D577`.
- Preview: 192x192 / 77,529 bytes.
- The PNG was successfully rendered visibly in the ChatGPT conversation on 2026-10-03.

## Current next gate
Tiny F1 infrastructure is no longer the blocker for CHA Organ-003. CHA remains at 45% until Owner human visual KEEP/REJECT is bound to the exact visual candidate/source hash required by the 45→50 gate. No additional transport work is required before that decision.
