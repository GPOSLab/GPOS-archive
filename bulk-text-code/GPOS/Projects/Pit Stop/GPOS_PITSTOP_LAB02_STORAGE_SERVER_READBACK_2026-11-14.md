# GPOS PIT STOP — LAB02 Storage server-side readback
Date: 2026-11-14 (Toronto)
Authority: Owner authorized isolated LAB02 test; read-only verification at this step.
Home: existing `/GPOS/Projects/Pit Stop/`.

## Confirmed remotely via live Supabase connector
Project: GPOS Grandma Relay `jovkiokgorpwfblcmyce`.
Private bucket: `gpos-updates`.
Verified Storage object records under `windows/pitstop/`:
- `lab01/PitStop_SELF_UPDATE_1.1.0.zip` — 2,356,757 bytes (protected original, unchanged in this step).
- `lab02/signed-catalog.json` — 839 bytes, created 2026-11-14T06:10:09.875021Z.
- `lab02/PitStop_SELF_UPDATE_1.3.0.zip` — 2,667,611 bytes, created 2026-11-14T06:10:11.140744Z.
Storage record checks are NOT independent downloaded byte SHA-256 readback.

Edge functions list:
- `gpos-updates-pitstop-catalog-lab02` ACTIVE v1; deployed code targets `windows/pitstop/lab02`, verifies a test-signed catalog, checks ZIP SHA-256 before serving package, and expires 2026-11-30T23:59:59Z.
- `gpos-updates-pitstop-lab01` ACTIVE v1 (protected).
- `gpos-updates-pitstop-publisher-lab01` ACTIVE v1 (protected).
Project ACTIVE_HEALTHY.

## Still open / NOT proven
- Live HTTP GET/readback of the LAB02 Edge Function manifest and release bytes (tool environment couldn't reach endpoint; tool failure does not prove service failure).
- Actual v1.2.0 -> v1.3.0 online Windows self-update/restart/rollback on Grandpa.
- Permanent publisher signing key custody, production promotion.
- UI Graphite/CRT real Windows visual acceptance.

## Smallest next step (no installer or further upload)
Owner opens public test endpoint in browser:
`https://jovkiokgorpwfblcmyce.supabase.co/functions/v1/gpos-updates-pitstop-catalog-lab02?action=manifest`
Expected successful content: JSON with `payload_b64` and `signature_b64`; a HOLD or gateway error means stop and diagnose. This only requests the signed catalog; it must not run the release ZIP or install anything.

## Safety and handoff
No cloud changes, product install, rebuild or file overwrite in this readback verification. LAB01 preserved. Do not invent remote HTTP PASS, installation PASS, or award Bones/XP. Jerry: no repeated offline ZIP loops. Marusya: exact current checkpoint. Dobby/Gertruda/Bone Smuggler: candidate reusable evidence-tier distinction between cloud object listing, actual HTTP delivery and native install, subject to existing appraisal.
