# CANADA GROCERY BASKET SAVER — LIVE VALIDATION RECEIPT — 2026-10-02

**Actor:** `gpos_lab/canada-grocery-basket-saver`  
**Current LKG:** private build **0.1.6** (`YSh6Vcn9lAOQvhIV4`)  
**Publication state:** private / `isPublic=false`

## What the real specimen proved
The bounded paid specimen used `milk 2L` + `eggs 12` across No Frills + Real Canadian Superstore. It exposed and drove repair of two genuine defects: unsupported geography mapping and explicit package-size fidelity.

The final 0.1.6 source requires a Canadian postal code for paid normal mode to prevent silent distant-store defaults. Its 12/12 QA suite, schemas and fail-closed dependency audit passed. A private 0.1.6 cloud replay using the already-paid real rows selected `2l` milk and `12ea` eggs with `sizeMatch=true`, producing a one-store Superstore basket of CAD 9.27.

## Real paid source receipts
- Upstream wrong-region discovery run: `lBgtCL4a1voscugHA` — SUCCEEDED — US$0.2182.
- Upstream Greater-Toronto compatibility run: `wwNjQxDSLKb9w5q09` — SUCCEEDED — US$0.2182.
- Upstream subtotal: US$0.4364.

## Final private proof
- Build 0.1.6 ID: `YSh6Vcn9lAOQvhIV4` — SUCCEEDED — build usage US$0.0032075556.
- Cloud smoke/replay run: `caJDB1R0xNBQS4Otd` — SUCCEEDED — usage US$0.000156766.
- Dataset: `QPKfWTw0OENga6kD4`.
- Result: Superstore one-store plan CAD 9.27; milk 2 L exact-size row selected; eggs 12 exact-count row selected.

## Current release decision
**HOLD PUBLICATION.** Technical/private runtime state is qualified, but the upstream dependency cost is too material to ignore and exact Vaughan-local pricing has not been proven with a real postal-code specimen. Do not buy another upstream run until the pricing/dependency strategy is reviewed.

## Proof boundary
This receipt proves private build/runtime behavior and the stated paid validation observations. It does not prove public Store publication, external adoption, revenue, profitability, or exact Vaughan-local prices.
