# GPOS ONE TEAM — OT-P03 Dobby / NOTHING GETS LOST

**Date:** 2026-10-30 local Toronto · **Existing home:** TOOL006 Mission Control  
**Mode:** Read-only original Library sources; disposable manifest + local Python integrity test.  
**Owner work order:** Continue the ten separate proposed-perk tests; next named case OT-P03 Dobby.  
**Verdict:** 🟢 **PASS — BOUNDED LOCAL CUSTODY METHOD**, 🟠 **native Disposable Teen run unavailable**, 🟣 **permanent perk award/release not granted**.

## What happened (My English)

Dobby checked custody of recovered KeyGen/Ray evidence. A new **disposable custody manifest** was built from five real Library file copies. Before tampering, the manifest matched the actual bytes. One SHA-256 entry was deliberately altered in a *separate disposable JSON fixture*, leaving the KeyGen evidence, previously accepted Ray proof ZIP and the original manifest untouched. The verifier **rejected the altered entry**, named the exact affected source, and still accepted the untouched baseline. A separately implemented local verifier checked the results again.

This is **one distinct tamper challenge** with **9/9 explicit assertions** (not nine independent perk trials).

## Provenance: actual Library source bytes

| Exact materialized source | Local SHA-256 | Bytes |
|---|---|---:|
| `GPOS_KeyGen_v2_3_Finish_Repair_v5_Checkpoint_2026-10-30.md` | `65d73045ec41ca031356f6a83235738013882b5795baba913d013d5c60d934aa` | 5,306 |
| `GPOS_KeyGen_v2_3_Real_Android_InPlace_Update_PASS_2026-10-30.md` | `10df15f4064af08a98d95d1d41e882f364986785e0a0f86fe4d21cec3836dc56` | 4,834 |
| `GPOS_ONE_TEAM_OT_P02_RAY_REVISION_COMPASS_2026-10-30.md` | `900114c7e4b95dc9443a1e708a17e3f1b0cb75d2d5c2c6769c8e082a28d147c6` | 6,746 |
| `GPOS_ONE_TEAM_DISPOSABLE_TEEN_10_PERK_TEST_CARDS_2026-10-30.md` | `59852ea37b37ca4a4895900a823309ef9851750e8b8818d190178fad0191ef1e` | 11,640 |
| `GPOS_ONE_TEAM_OT_P02_RAY_LOCAL_PROOF_2026-10-30.zip` | `79850dbd379636e7eade87a5d23fef2d876fd8a277e28e85a3bdc94ac9a13aaa` | 20,147 |

The existing Ray proof ZIP has **8 members**, passed archive CRC validation, and the 4 documents also supplied separately matched corresponding ZIP members byte-for-byte. No original evidence was rewritten. The manifest is a fresh disposable test fixture, not a previously signed/canonical GPOS manifest.

## Test order and observed return

| Step | Expected | Observed |
|---|---|---|
| Establish original source fingerprint baseline | All five source hashes agree with bytes | 🟢 PASS |
| Test actual previously saved Ray ZIP | CRC clean; four recovered source documents match | 🟢 PASS |
| Corrupt **one** SHA-256 entry in disposable manifest | Integrity gate notices mismatch | 🟢 PASS — negative fixture refused |
| Identify precise bad entry | Name the changed source; no misleading generic GREEN | 🟢 PASS — `SHA256_MISMATCH:GPOS_KeyGen_v2_3_Real_Android_InPlace_Update_PASS_2026-10-30.md` |
| Recheck original files and baseline | All byte-identical; original accepted | 🟢 PASS |
| Independent local readback checker | Re-hash and challenge receipt using separate code path | 🟢 PASS |

**Reported public provenance, not direct rehash of APKs:** historical records include signer cert SHA-256 `348479c5ba76cf3da522433c157fc4a02317b7461a57ccd5d73888185183ecc7` and signed v2 TEST APK SHA-256 `6173a5c1efd6234ca0e9457a42f525131dd90ff6a20a2ef9b001e121c2a8e5c9`. **Actual APK or keystore bytes were not available in this bounded test**; the checker only verified that the public fingerprints were consistently recorded in recovered documentation. No password/private key read, signing, installation, or device command took place.

## Test truth and scope

- **Source material:** prior KeyGen finish v5 checkpoint, later Owner S8 in-place installation screenshot checkpoint, Ray OT-P02 receipt and proof ZIP, and current ONE TEAM ten-card matrix.
- **Test code:** `run_ot_p03.py` — local deterministic positive/negative manifest verification and receipts; `verify_ot_p03.py` — separate local readback with standard-library SHA-256 and ZIP integrity checks. Not independent people or remote agents.
- **Result:** one previously untouched source-byte/manifest-custody scenario verified, deliberate manifest tampering correctly refused; **9/9** acceptance assertions TRUE.
- **Disposable Teen:** installed connected plugin's recent status identifies only historical 12/12 qualification and `native_execution_host=OFFLINE_NOT_CONNECTED`, `command_dispatch=NOT_AVAILABLE`. This test was **NOT** run on Teen's native host; no new native Teen PASS.
- **Current program scoreboard:** 10 test cards; **3 bounded local tests exercised** (Mayya OT-P10, Ray OT-P02, Dobby OT-P03); **7 not yet exercised**, **0 native Teen cases run**, **0 newly proven permanent perk awards**. Historical character methods and RPG awards remain separate.
- **Owner gate:** no change to KeyGen permanent keys, signing, runtime, source protected files, production release, remote host, or Character Bank.

## Next stage

**OT-P04 — Mario / Master Pipeline Vision:** recover the *real* KeyGen source-shelf → Lil Baker → signed TEST APK → same-app updater → S8 UI-launch evidence chain and distinguish from separately missing functional recoverability proof. Trace the Teen plugin→execution-bench road and state the exact absent host/`run_test` socket. Do not fabricate a full chain PASS or restart product signing.

**GPOS OPINION:** 🟢 bounded custody tamper detection; source originals preserved.  
**Independent DM OPINION:** 🟡 valuable local proof, but a single synthetic hash change is not proof of universal auto-custody or of a new permanent RPG perk. We agree on the narrow result.  
**🐭 Jerry:** integrity of receipts ≠ original phone APK verified; avoid calling a manufactured manifest a canonical one.  
**📝 Marusya:** additive evidence in existing TOOL006 home; unchanged prior Ray and Mayya receipts; no supersession to KeyGen runtime state.  
**🦴 BONE WATCH / MINING FINDINGS:** Candidate: a source-custody manifest must fail closed on a changed digest and name the specific broken link; no new Bone ID or XP.
