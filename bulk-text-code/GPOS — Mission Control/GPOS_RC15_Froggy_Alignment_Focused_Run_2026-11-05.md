# GPOS — Existing Froggy RC15 / Isolated native-alignment fallback probe

**Date:** 2026-11-05 America/Toronto (runtime logs UTC November 6).  
**Home:** `/GPOS/Production Department/APK Builder/v1-intake/RC15_Froggy_v02_Authenticated_Shelf_2026-11-04/`.  
**Class:** Non-deployment; actual source-derived helper execution in disposable local Linux environment, NOT native Android field test. No new source or CURRENT promotion.

## Plain-English result
🟢 **5/5 scoped local probe PASS**: recipe's original SHA-pinned ZIP alignment fallback runs successfully on a synthetic APK. It correctly aligns three STORED native `.so` members to 4096-byte offsets and passes ZIP CRC. It fails closed when destination exists, arguments are invalid, or an input ZIP attempts `../` path traversal. This is independent new execution of the actual embedded helper, not a mere prose review. It is **not** official Android SDK `zipalign` conformance or native APK build evidence.

## Exact origin and controls
- Read exact previously protected separate candidate `/mnt/data/GPOS_Froggy_v02_OneStep_Termux_Bake_SDK35_HASH_FIX01_2026-11-05.sh`:
  SHA256 `9e363cfd08cc6f4520262c31ae4d5ca2877c1b8f408fa30637578e8cfc9f0d51` (153,279 bytes).
- Embedded source bundle independently decoded into disposable scratch (94,634 bytes), SHA256 `0101e348024524bc003b225fc035c4072589a629e1cba37d42dc261d73e0e514d05288bc`; ZIP CRC PASS. It was only read/extracted in scratch; no source changes.
- Extracted **real embedded** `zipalign_compat.py` heredoc (3,389 bytes), SHA256 `3712f3e2e12a0fb4b02a4e6ffa73a2b860e3dbacc10c46fcaba053ab4d4d06eb`; matches recipe's fixed SHA pin.
- All test input APK/SO contents were synthetic, created in disposable `/mnt/data/gpos_froggy_lab/`; not installed anywhere and no signing keys used.

## Focused execution / observed results
1. Exact embedded helper run on synthetic AndroidManifest + classes.dex + three arm64 STORED native libraries: exit 0 and `GPOS_ZIP_ALIGN_DEBUG_PASS` — PASS.
2. Native ZIP data offsets were 4096, 8192 and 12288 (all divisible by 4096); CRC passed — PASS.
3. Re-running on occupied destination: exit 69 / `output exists; no overwrite` — PASS.
4. Invalid `-q` argument route: exit 69 / `supported usage` refusal — PASS.
5. ZIP member `../escape.txt`: exit 69 / `path traversal` refusal — PASS.

## Unavailable external ingredient proof (not counted in 5/5)
- Official LibVLC 3.7.6 AAR was listed by third-party Maven index as a 92,876,086-byte archive. **The actual AAR bytes were NOT downloaded** into the isolated environment (network not available), so its assets, source-hash, compile/link behavior remain **UNVERIFIED HERE**. This did not change the pinned ingredient or recipe.
- `aapt2`, `d8`, `apksigner`, official SDK35 and LibVLC AAR are absent from this temporary container's checked environment; no native APK produced. This does not establish the state of Grandma's existing toolchain.
- Authenticated Grandma v0.2 recipe delivery remains **🟠 HOLD**: existing GPOS Supabase relay `/gpos-s8-cdu-test-bake-v1` v8 lacks the Froggy v0.2 route; earlier tool safety block on deploying that change remains binding. Do not reroute to evade it. GPOS Hands v5 limited to PING/TOOLS, not source delivery.

## Owner & production preservation
- No ZIP, `.py` or `.sh` manual transfer asked of Owner. No device, production app, cert/key, credential, cloud function, host install or protected original modified. No new automation (existing GPOS Froggy Workwatch daily remains active).
- **Whose turn:** Mario/Luigi / current authorized transport owner once a genuinely permitted route is available. Lil Baker follows only after current recipe/hash is received by Grandma and authenticated. Mayya/Farnsworth then inspect native signed TEST APK. Spike/Owner remain installation/release gate.
- **Crew methods effected:** Jenny/Lil Baker source/recipe validation; Mario/Luigi delivery-boundary analysis; Jerry prevention of owner file courier; Mayya negative local checks; Marusya continuity. No external Fairy workers, LLM agents or phone processes executed during this particular probe; do not count historical Fairy executions as a new run.

## Status / exact delta
KEEP: Original v0.1 and signer; repaired Froggy FIX01 candidate; prior actual LAB06 Fairy receipt.  
NEW: focused actual embedded zipalign fallback 5/5 isolated result in this additive checkpoint.  
HOLD: Native v0.2 build, audio EQ, device update QA, and authenticated delivery.  
NEXT: Do not spend more cycles on unchanged source tests; resume on materially new legitimate delivery capability or observed device result.

## Bone watch
Candidate learning: checking fixed-hash embedded fallback helper against actual synthetically structured ZIP with both data offset and negative paths is useful before costly native builds. Deduplicate with existing Bakery/zipalign lessons before any Bone/XP award.
