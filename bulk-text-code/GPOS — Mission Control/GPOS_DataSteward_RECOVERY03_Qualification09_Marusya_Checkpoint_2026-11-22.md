# 📝 Marusya — Data Steward R03 Qualification09 checkpoint — 2026-11-22

**Existing home:** GPOS Library / GPOS / Tool Room / TOOL-006 Mission Control. Additive to R03 field records; does not supersede proven Field07 / Test08.

**Owner GO scope:** continue qualification, not permission to overwrite R02, R03 or frozen Green Grid, install or commercial-release.

## Verified
- Unmodified RECOVERY03 source SHA `5f0f43051bdb29791bde0f4134b126ff1fa97b797528c0ee83e1e88bb28df375`; approved Green Grid master SHA `3d33fe7aff7c3db2e9f747bf88662cbee3da04ddf7f54054538f656afc71a0b0`; same as recorded baselines.
- Existing Go tests + go vet pass in local Linux runner. 25 synthetic cases meet predeclared expected results (safe CSV/XLSX, anomalies, nine refusal/rollback patterns, foreign/long-precision amounts, international names, formulas, distinct schemas and path collisions). **This is bounded local evidence, not native Grandpa qualification or commercial certification.**
- Local independent read of generated 18-order XLSX: all three tabs parse; 18 order strings plus three footnotes present. Formula XML absent in tested XLSX cases. Local rendering confirms table is structurally readable; preview shortens ID/amount strings visually and must not be mistaken for actual numeric corruption. **Native Excel view remains NOT VERIFIED.**

## 🟠 MATERIAL NEW DEFECT — QA09_POST_TRIM_ID_COLLISION
- Reproducer source CSV: `0001` and ` 0001 `; operator-approved trim yields **two `0001` IDs**.
- Unmodified R03 returns `EXPORTED`, `review_required=0`, `corrections=1`, only `WHITESPACE` correction.
- Generated Green Grid shows `OK` / `CORRECTED` (no duplicate warning), potentially misleading customer.
- Source cause: duplicate scan in `engine/engine.go` runs before trim and is not repeated after transformations.
- Evidence: QA09 receipt, exact regression fixture, output CSV, JSON, XLSX, screenshot created by local render (NOT Grandpa).
- **Disposition: ORANGE — restrict unmodified R03 approved-trim exports on real customer data.** Keep existing R03 as engineering-only; do NOT promote to customer service until fixed and verified.

## Other material seam
- Refusals from parsing/late XLSX export can stop/roll back successfully but have **no JSON reason receipt**. Customer-grade provenance gap, not a denial of observed HOLD.
- Frozen master still owner-accepted (PURPLE) and unchanged; 3 prior individual style assignments in actual Grandpa output remain a minor visual qualification; actual Microsoft Excel screenshot outstanding.

## Decisions / next handoff
- **GPOS OPINION:** ORANGE for customer-grade trim export due newly created duplicate IDs; GREEN for scoped synthetic tests; PURPLE preserved freezes.
- **DM OPINION:** AGREE; prioritize isolated code repair (post-transform collision validation) and refusal receipt, then targeted regression; no new broad 25-case sweep until code changes warrant it.
- **Jerry:** Avoid calling the clean XLSX 'review-free' when its status was evaluated before a data mutation; cannot ask Owner to keep sending same field files.
- **Dobby/Gertruda:** Save proof hashes, baseline unchanged; local tests are not a character-run execution.
- **Marusya:** This record must be written/read back in same existing Library home; cannot claim stored until verified.
- **Next Owner gate:** explicit GO for isolated repair candidate. Do not rewrite frozen design or R02.

## 🦴 BONE WATCH / MINING FINDINGS
Candidate: all cleaning operations that can change identifiers must re-evaluate downstream uniqueness/status invariants **on the final output values**, and refuse or flag new collisions. Also improve failure JSON completeness. Not appraised/awarded, no XP.
