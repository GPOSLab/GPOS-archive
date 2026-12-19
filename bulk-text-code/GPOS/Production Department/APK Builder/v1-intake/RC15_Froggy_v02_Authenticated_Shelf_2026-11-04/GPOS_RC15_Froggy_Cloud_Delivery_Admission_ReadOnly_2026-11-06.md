# GPOS / RC15 — Froggy v0.2 next small step: existing relay admission check

Date: 2026-11-06 America/Toronto. Additive read-only evidence. The existing cartridge contains Mission Control. No GPOS components replaced or promoted.

## Actual live checks (read-only)
- Existing Supabase project, `gpos-s8-cdu-test-bake-v1`: ACTIVE v8. Exact current deployed `index.ts` returns a fixed baked recipe, client, finish script, and ZIP for the older CDU TEST; no versioned Froggy v0.2 route and no writable/register-based current-version route in inspected handler. This is source inspection, not a real authenticated endpoint fetch.
- Existing `gpos-s8-hands-v1`: ACTIVE v5, authorized actions in inspected code limited to PING/TOOLS. Not a native Froggy build dispatcher.
- `storage.objects` object names matching `froggy` or `cdu`: 0, for this project at check time. This is scoped to filenames; not proof all storage or local phone content absent.
- Old `grandma_commands` and `grandma_supervisor_commands`: 14,497 and 1,079 rows respectively; last entry 2026-10-11T19:49:41Z in both; current FIX01 recipe prefix `9e363cfd08cc6f45` and Froggy v0.2 text markers 0 rows. No payload or private data retrieved.
- Existing S8 Hands DB: last `last_seen` 2026-10-31T03:07:59.082Z; one queued job, latest created 2026-10-31T03:14:47.264Z; action types limited to `PING` and `TOOLS`. This cannot establish current Termux filesystem content or phone powered state.

## Decision and protection
Current candidate recipe SHA256 `9e363cfd08cc6f4520262c31ae4d5ca2877c1b8f408fa30637578e8cfc9f0d51` is locally verified in earlier RC15 receipts, but live authenticated delivery to Grandma is NOT demonstrated. Do not execute the old cloud recipe as Froggy v0.2. Do not bypass prior blocked cloud deployment via SQL, storage uploads, another tool, external provider or weakened auth; do not ask Owner to manually download/copy Python, ZIP, SH or APK.

**🟢 GREEN:** exact negative admission/read-only preflight performed through existing connected Supabase tools without modification; protected original player and TEST signer unchanged.
**🟠 ORANGE:** Froggy v0.2 delivery and native TEST bake remain blocked on a legitimately permitted, qualified source-to-Termux path and live device command channel.
**🟣 PURPLE:** installation/release remains Owner gate.

**Next real work:** legitimately qualify an existing non-bypassing authenticated transport that serves the exact current recipe; observe authenticated readback/hash and actual Grandma fetch; then Lil Baker native compile/sign with existing key and APK receipt. If no qualified permitted transport is available, return HOLD; do not create a new mini-framework or repeat unchanged checks.

Jerry: An older route that responds successfully is not proof it delivers the current product. Marusya: additive evidence only; do not promote any local acceptance to live delivery. Bone-mining: classify as existing R-014F/recipe-delivery integration seam, no new Bone or XP.
