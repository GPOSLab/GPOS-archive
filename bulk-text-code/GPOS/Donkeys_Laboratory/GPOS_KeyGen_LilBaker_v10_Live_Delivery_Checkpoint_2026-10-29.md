# GPOS KeyGen — Live Lil Baker v10 FIX03 delivery checkpoint

**Date:** 2026-10-29 (America/Toronto). **Owner-authorized scope:** One bounded addition to the existing KeyGen Bakery, with Termux manual test and GitHub prohibited. No permanent signing, Android install, real secrets, or new factory.

## 🍺 Result

**The missing-file handoff is repaired at the source-delivery level.** Owner's earlier `HOLD_NO_EXISTING_FIX01_FILE` showed our test script was not present on Grandma. Existing Supabase KeyGen Lil Baker `gpos-s8-keygen-lilbaker-v1` has now been updated from **ACTIVE v9 to ACTIVE v10**. Only an additional authenticated GET route serves the already-qualified 23,024-byte nonsecret FIX03 synthetic source. Existing authenticated `/bundle` for LAB04, public `/client.py`, public `/health`, existing `allowed(req)` Hands authentication, original source pins and existing LAB06 product were not altered by the additive patch.

## Exact source evidence — SHOW ME THE RECEIPT

- Previous provider source: **v9**, provider SHA `a56a11bcdcb82ffc0e158fdb8641bb0e6d3aae3387649811c3e8a2275ddbaf9d`, exact `index.ts` SHA `3f4d7f291539bd890b9384641bbb53478d032fb8c7b8b881121852b4a79b2a05`.
- New provider source: **v10**, provider SHA `ded53ac4a4e28dac9147e397fdb63b4aadb81de382cc659315ba1daec3187a81`, exact `index.ts` SHA `9df1838eedda6682cd01436414ff160c8ce4408d120b51db0d53f9f262278484`.
- Delivered optional payload SHA: `e0396b6dbd632d1913a022c73b81b1c2cb5d43e1ff32fea3835c049127d01499`, exactly 23,024 UTF-8 bytes. Independent local sha256sum and source syntax passed earlier and were checked again before deployment; five embedded source pins and standalone FIX03 tests qualified in prior receipts.
- Live source readback directly after deployment: **exact string match** to intended 100,171-character candidate; status ACTIVE; v10. Second readback found exactly one new source constant, one SHA header, unchanged original `return new Response(DATA,...)`, one unchanged `allowed(req)`, `verify_jwt=false` per existing custom Hands auth.
- **Authorization:** New route is behind the same existing `allowed(req)` call (device header + Hands secret hash validated by Supabase DB), and POST is excluded. Isolated mock test previously checked 8/8 behavior; not misrepresented as real authenticated HTTP 401.
- **Rollback:** Exact reverse patch (remove one inserted `GPOS_FIX03_SYNTHETIC_SOURCE` const and replace one optional route extension with former `/bundle`-only condition) was checked to reconstruct byte-identical v9 `index.ts` before deployment. On any rollback, verify existing v10 hash and absent concurrent edits first. There is no automatically created off-platform complete source snapshot in this turn. Supabase deployment history and exact source reversal are the available recovery mechanisms.

## Limitations / traffic lights

**GREEN:** live code deployment, two source readbacks, protected v9 route preservation in the retrieved source, exact FIX03 payload pin.

**YELLOW:** Public HTTP fetch was attempted from assistant environments, but DNS/network access was unavailable; no authenticated device request was made. Therefore actual live HTTP delivery **NOT yet observed**. Source deployment is not full network field acceptance.

**ORANGE:** official Android9 native `apksigner` signing with recovered synthetic GPOSKEY1 key remains **NOT RUN**, so no v2/v3, cert-pin, or tamper PASS yet.

**PURPLE OWNER HOLD:** any permanent signing identity, independent backup custody, stable package/signing lineage, installation, update or release. GitHub/RDC prohibited; no new Python Downloads on Grandma.

**MY STAGE:** delivered v10 authenticated fixture source and validated provider readback; test card drafted from tested local bash syntax.

**YOUR STAGE:** one Owner-invoked Termux copy-paste of accompanying test card, then one public screenshot. STOP on any HOLD; no downloads, repeats, packages or installation.

**GPOS OPINION:** GREEN for live source handoff; YELLOW for field transport and ORANGE for native signing readiness.

**Independent DM OPINION:** Delivery route is a real improvement, but there is still no independent authenticated HTTP response or Android native test. Keep those gates OPEN rather than extrapolating.

**Crew:** Jenny/Lil Baker bounded source addition; Dobby/Gertruda exact existing source recovery and payload pins; Donkey/Farnsworth mock-auth/checksum/negative guards; Jerry Owner-minimal card and missing-file trap; Marusya historical/current separation; Spike retains release HOLD. No independently operating fictional character agents.

**BONE WATCH / MINING FINDINGS:** Reusable candidate: qualify an ephemeral authenticated delivery route without disturbing last-known-good product route; use exact reverse-patch witness and byte-level delivery pin. No Bone/XP claimed.
