# GPOS Grandma Hands v0.3 / S9 Signed Source Shelf — Deployment Checkpoint

**Date:** 2026-11-16, America/Toronto. **CURRENT existing home:** `/GPOS/Tool Room/Grandma Hands/`.

## Owner scope and result
Owner explicitly approved publishing **only** additive signed read-only GET `/hands-s9/v03/bundle` in existing `gpos-core`, using the prequalified 14,127-byte ZIP. Preserve all existing Core behavior, devices, job permissions; no enqueue, S9 install, worker, polling or remote execution. **Completed bounded Core deployment; full live HTTP behavior is not yet accepted.**

- Source package SHA-256 `62f80820db0f96522d48ce05467c07a9051332d512b21c8a94814380dfd11caf`, **14,127 bytes**, ZIP CRC PASS, original source hashes unchanged:
  - `hands_panel_v0_3.py`: `41501f85a4343151ab8109f198a583899a71bf13cea20620c6608d1fb71ddcd2` (21,544 bytes)
  - `gpos_files_v1_1.py`: `f3f961ca253c65f66c10bf0a30297397ec1abb940aecf371447247e83172e57e` (11,509 bytes)
  - `voice_controls_v0_2.js`: `af0ac21b2dbbd019b1a91b1d085025cf1c9a8253318a88189dd8fcf64c65c931` (4,307 bytes)
- Live preflight before deploy: existing `gpos-core` ACTIVE **v3**, one `index.ts` entry 15,102 chars, `verify_jwt=false` with *existing in-function signed-device verification*, S9 device `core-d881358430718cbea4afcb19` enabled and public-key fingerprint exact.
- Core v3 additive preflight **14/14 PASS**, including single splice anchors, old `/poll` and `/receipt` unchanged, no existing v0.3 endpoint, signature check preceding new handler and exact source reversal; source candidate prior qualification: browser session isolation 10/10, bundle stage safety 14/14, handler mock 14/14, source integration 12/12. All source/local checks, **not S9 field browser tests**.
- Executed one `mcp__Supabase__deploy_edge_function` call replacing **same `gpos-core` function** with additive new version. Result: **ACTIVE v4**, same function ID and slug; platform deployment SHA `9a61b1555f487a8ef33cb18f36718e208baab7b7348c437bcc81a938b771d2a9`, `verify_jwt=false` unchanged. No new service.
- Independent deployed source readback: v4 ACTIVE; exact S9 restriction; only GET at `/hands-s9/v03/bundle`; inserted after `verifySigned` / unauthorized 401; no-cache/no-sniff; embedded ZIP b64 expected 18,836 chars and advertised SHA pin; original source recovered by reverse-splice **15,102 chars**; old S9 source and `/poll` `/receipt` retained. **Static source inspection does not equal an HTTP field response.**
- One read-only SQL job query after deploy: S9 has **one historical `PING` job `done`**, zero queued or claimed; no jobs inserted/claimed/changed in this operation. Phone untouched; no source staged/installed/activated on S9; browser/cookie handoff remains pending.

## Open blocker — live HTTP negative test
External unsigned GET from assistant container failed **DNS/HTTP network unavailable**. Public web fetch refused to access this endpoint. Therefore **LIVE UNSIGNED 401 NOT VERIFIED** despite accurate signed-auth source guard and local negative tests. No retry via alternate hosting, no new function, no bypass. Signed GET from physical S9 and ZIP hash not yet field-tested. State: 🟢 deployed source/readback; 🟡 live HTTP negative and S9 signed GET pending; 🟣 local phone installation and browser pairing require separate Owner gate.

## Exact handoff
**Current heartbeat:** Grandma automation 5/6 **83%**, no promotion. Existing S9 receiver v0.1 has real one-job cloud PING pass; separate v0.3 browser panel not yet on S9.
**Whose turn:** Owner for one bounded **read-only unsigned access** field request from Grandma S9 to check HTTP 401. It does not need the private key, does not enqueue a job, does not download-to-disk or run code. If 401, GPOS should then verify live signed S9 GET ZIP hash with separate safe bounded step; only then ask separate approval to stage panel locally and pair browser.
**Security restriction:** No cloud polling, worker, automatic command execution, changes to existing device/job permissions, signing credentials, unrelated tools, new factory or relaxed browser authentication. Do not represent the ZIP as installed. Exact source and receipt in existing Grandma Hands Library home.

**Jerry:** Maintain direct next-step and heartbeat in same message; do not send another package/link. **Marusya:** Preserve version 3-to-4 deployment and HTTP qualification OPEN, do not overwrite original v0.3 source. **Dobby/Gertruda/Bone Smuggler:** Candidate finding: successful service deploy + static guard is not proof of live unauthenticated endpoint response; no Bones/XP created.
