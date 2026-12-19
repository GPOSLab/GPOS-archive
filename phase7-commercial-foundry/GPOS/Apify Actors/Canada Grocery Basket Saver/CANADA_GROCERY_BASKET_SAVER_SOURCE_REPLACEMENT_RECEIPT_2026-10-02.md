# CANADA GROCERY BASKET SAVER — SOURCE REPLACEMENT RECEIPT — 2026-10-02

**Actor:** `gpos_lab/canada-grocery-basket-saver`  
**Current LKG:** private build **0.1.10** (`LN2dynhssw7pUj7k6`)  
**Publication:** `isPublic=false`

## Problem
The previous normal-mode dependency cost US$0.2182 on the bounded 2-query × 2-retailer specimen, dominating the product's own compute and blocking a credible low-cost release path.

## Qualified replacement
Current normal mode uses `yugenox/loblaws-grocery-scraper` behind `src/grocery_source.js`. The adapter converts vendor rows into the stable Grocery Saver comparison schema; optimizer logic remains vendor-independent.

Boundaries: max 10 queries, max 4 supported Loblaw-family banners, 3 results per query/store, one nearest store per banner, no sponsored rows, no unshoppable/out-of-stock rows, postal-code-only location, fixed dependency ID, and `maxTotalChargeUsd=0.10`.

## Proof receipts
- source-only probe `LnpVHdOzpZROfeMCp` — SUCCEEDED — 12 rows — settled usage **US$0.00833**;
- build 0.1.10 `LN2dynhssw7pUj7k6` — SUCCEEDED — final dependency audit 0 vulnerabilities;
- final integrated run `Jt95xzqfn1KIBUz0s` — SUCCEEDED — outer usage **US$0.0003619451**;
- child source run `XAtZJbJkb8lm19R59` — SUCCEEDED — 12 charged result rows — settled usage **US$0.00833**;
- current actor visibility remained private.

## Result quality
The bounded postal-code specimen resolved No Frills to Vince & Franca's NOFRILLS Vaughan and Superstore to Real Canadian Superstore Gerry Fitzgerald Drive. The final basket selected Superstore: 2 L milk CAD 5.48 + 12 eggs CAD 3.79 = **CAD 9.27**. Both selected rows were exact requested sizes with HIGH adapter confidence.

## Economics
Observed source cost dropped from US$0.2182 to US$0.00833 on the comparable bounded specimen — approximately 26× lower. This is an observed test result, not a guarantee of future vendor pricing.

## Billing settlement
Apify event charges settled after child runtime completion. Build 0.1.10 therefore polls briefly for settlement and otherwise reports `upstreamCostReceiptStatus=pending` with `upstreamUsageTotalUsd=null`; exact cost is later reconciled by child run ID. The final child receipt settled to US$0.00833.

## Current release boundary
Technical/private source economics are now materially improved and proven. Public release remains **HOLD** until the Commercial Foundry completes third-party source/provenance reliability, pricing/margin, support/rollback, Store/UI copy and final currentness/release review. External usage, revenue, First Beer and profitability are not proven.
