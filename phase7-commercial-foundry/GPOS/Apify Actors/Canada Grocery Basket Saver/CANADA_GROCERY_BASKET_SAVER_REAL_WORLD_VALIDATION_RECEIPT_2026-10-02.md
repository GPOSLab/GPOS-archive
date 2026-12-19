# CANADA GROCERY BASKET SAVER — REAL-WORLD VALIDATION RECEIPT

**Date:** 2026-10-02  
**Actor:** `gpos_lab/canada-grocery-basket-saver`  
**Actor ID:** `NNQdhOP8syXRia7O7`  
**Disposition:** 🟠 PRIVATE / HARDENED / PUBLICATION HOLD

## Approved specimen
- Requested location: `Vaughan, ON`
- Queries: `milk 2L`, `eggs 12`
- Retailers: `nofrills`, `superstore`
- maxStores: 2
- extraStorePenalty: CAD 5
- minMatchConfidence: medium

## Real upstream execution
- Wrapper run: `GDfVdNEBcfYMg7Kqw`
- Wrapper build: 0.1.4
- Wrapper status: SUCCEEDED
- Wrapper usageTotalUsd: 0.0002593897498428822
- Upstream run: `e46hGKCqmZzJsqr2b`
- Upstream build: 1.0.25
- Upstream status: SUCCEEDED
- Upstream usageTotalUsd: 0.2182

## Upstream billing
- 4 retailer-search events × USD 0.05 = USD 0.20
- 12 result rows × USD 0.0015 = USD 0.018
- 4 actor-start events × USD 0.00005 = USD 0.0002
- Upstream total = USD 0.2182

## Defects found
1. Requested `Vaughan, ON` resolved through the upstream metro route to Toronto stores, including Real Canadian Superstore Don Mills Road and Bo's NO FRILLS Toronto Richmond.
2. `milk 2L` yielded 1 L and 2 L rows at the same match score; build 0.1.4 selected a cheaper 1 L row.
3. Validation exceptions were initially masked as SUCCEEDED because `Actor.exit()` executed from a `finally` block.

## Repairs
- Normal mode now requires Canadian postal code; city/metro names fail closed.
- Explicit normalized requested package size/count outranks cheaper wrong-size ties.
- Success `Actor.exit()` only occurs after successful work; thrown validation errors propagate to FAILED.
- QA suite: 12/12 PASS.
- Schemas: PASS.
- Production dependency audit: 0 vulnerabilities.

## Hardened cloud proof
- Current LKG build: **0.1.7**
- Build ID: `dED8bBGyK4F52Bg2a`
- Invalid-city guard run: `WgBYnhgG9pygx47uW` — FAILED as intended before any upstream call.
- Direct real-row replay: `GGzaFnOzRLHH16D7h` — SUCCEEDED.
- Replay result selected `milk 2L` → package `2l`, `sizeMatch=true`, price CAD 5.48.
- Replay result selected `eggs 12` → package `12ea`, `sizeMatch=true`, price CAD 3.79.
- Recommended one-store replay basket: Superstore, CAD 9.27.
- Actor remains private.

## Commercial gate
Do not publish yet. Upstream technical compatibility is proven, but exact locality with postal-code input has not yet been re-metered, and the observed PAY_PER_EVENT cost may be too high for ordinary multi-item baskets unless the dependency, product limits, or pricing model changes.
