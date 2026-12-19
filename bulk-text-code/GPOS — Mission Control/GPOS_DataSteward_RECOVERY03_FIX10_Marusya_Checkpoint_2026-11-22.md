# 📝 Marusya — Data Steward R03 FIX10 surgical repair — 2026-11-22

**Current home:** existing GPOS Library / GPOS / Tool Room / TOOL-006 Mission Control. This record is ADDITIVE to QA09, Grandpa Field07 and Test08; do not supersede those field proofs.

**Owner authorization:** GO for isolated post-trim collision and failure receipt surgical repair, no install or commercial release.

## Source custody
- R03 original source ZIP unchanged SHA `5f0f43051bdb29791bde0f4134b126ff1fa97b797528c0ee83e1e88bb28df375`; R02 protected source ZIP SHA `162fba00ef9f7ba43309f915dcbe347eb8ad5321afd7613e01526cbffefda3f9`; R01 remains nested source reference.
- Owner Green Grid v3 🟣 LIQUID NITROGEN XLSX SHA `3d33fe7aff7c3db2e9f747bf88662cbee3da04ddf7f54054538f656afc71a0b0`; embedded FIX10 template SHA exact same.
- C LIGHT independently frozen, untouched.
- New isolated executable `DataSteward_RECOVERY03_FIX10_win64.exe` SHA `35ffebd5da524001251e6dbdee4fbfbb7ffa79fedd1313b637bf46ae73c744ee`; cross-built PE32+ Windows x64, **not executed on native Windows**.

## Actual repair
- **FIX10** final `id`/`record_id` uniqueness checked before any output using simulated approved trimming plus mandatory formula-text guarding.
- QA09 `0001` + ` 0001 ` now explicitly `POST_TRIM_DUPLICATE_ID` => `HOLD` with code, no cleaned CSV/XLSX, only JSON receipt when report path safe. Formula-text guard collision similarly `POST_GUARD_DUPLICATE_ID` HOLD.
- Originally identical duplicate IDs still stay `DUPLICATE_ID` REVIEW; no automatic deletion or invented identifier.
- Parse/late failure on safe requested report path now retains HOLD JSON while rolling back all customer-facing output files. If path preflight fails or report cannot be written, console remains refusal evidence (no bypass of no-overwrite).
- CLI now states exact blocking issue instead of generic list; records in-memory changes as *uncommitted* on HOLD, sets changed-cells/applied trims to zero.

## Evidence and status
- **44/44 Go tests PASS**, Go vet PASS; independent local command-line scenarios **8/8 PASS**, including original dirty pub export CSV SHA match; frozen workbook template unchanged.
- R03 previously had real Grandpa Field07 successful automatic workbook export and Test08 conflicting-header HOLD with JSON confirmation. Those are **R03 native evidence only**, **not** new FIX10 field evidence.
- GPOS OPINION: 🟢 GREEN isolated source repair and local tests; 🟡 YELLOW native FIX10 pending; 🟠 ORANGE customer qualification still blocked; 🟣 PURPLE freezes intact.
- DM OPINION: agree; targeted code invariant solves QA09 reproducer; still require Grandma/Grandpa native proof and wider safety qualification before selling.
- Jerry: no repeated old Owner tests; new kit includes one-click collision field test.
- Marusya: store/readback package + receipts in existing home; library-write status is NOT completed until observed.

## Exact packages
- `GPOS_DataSteward_RECOVERY03_FIX10_Windows_Trial_Kit_2026-11-22.zip` SHA `d24d448a9cde1bef593390f9d78b7339ea8c24bfc1a9d7e667d1a251f2a60d82`
- `GPOS_DataSteward_RECOVERY03_FIX10_Source_and_Evidence_2026-11-22.zip` SHA `138d17d6cd3604b98a8d03a48029b87f7d7b9cd9a43f7abe6c68204cf9cdb1fe`
- `GPOS_DataSteward_RECOVERY03_FIX10_ALL_IN_ONE_2026-11-22.zip` SHA `680a27e219e32b5f773aa10100db99f7727f56e102bc2865c658b915d68d2804`

## Next Owner action
Extract FIX10 Windows kit into **new** `R03_FIX10` folder on Grandpa; double click `TEST_FIX10_COLLISION_WINDOWS.cmd`. Upload `_report.json` and one console screenshot. **DO NOT test with real customer data** yet. On Windows PASS and later safety appraisal, route to Spike before any release.

## 🦴 BONE WATCH / MINING FINDINGS
Candidate: simulate all supported transforms on business keys and re-check invariants before artifact creation; failure provenance must survive rollback without retaining partial customer files. Captured for dedupe/appraisal; no Bone/XP awarded.
