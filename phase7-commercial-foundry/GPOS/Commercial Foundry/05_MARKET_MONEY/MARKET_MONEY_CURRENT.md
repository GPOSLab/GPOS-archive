# COMMERCIAL FOUNDRY — MARKET & MONEY CURRENT

**First milestone:** 🍺 FIRST BEER = first evidenced outside revenue/payment from a GPOS-built product.

## Per-product commercial fields
Public/listed?; active users/runs/downloads where observable; first outside user date; first paid event/payment date; gross revenue; platform fees; infrastructure/usage cost; refunds/credits; estimated net; support time/burden; conversion/pricing notes; evidence source/date.

## Current portfolio money status — 2026-10-02
- Existing Actor visibility/pricing surfaces exist for some products.
- **No outside revenue amount is claimed in this ledger yet because no revenue receipt has been attached here.**
- Revenue/cost fields remain UNKNOWN until evidenced; UNKNOWN must never be silently converted to $0.

## Decision rhythm
Use evidence, not vanity metrics. Products may be IMPROVE / HOLD / KILL / SCALE. Commercial decisions do not override safety/security/legal/platform gates.

## Initial tracked products
| Product | Public/listed state | Usage evidence | Revenue evidence | Current commercial action |
|---|---|---|---|---|
| Website Contact Enricher | Public/PPE surface; working Owner-confirmed | Not yet attached to this ledger | UNKNOWN | keep live; attach usage/revenue receipts when available |
| After-Purchase Money Saver | Private deployed technical build; release open | Not yet attached | UNKNOWN | finish UI/release/publication gates |
| Web Page to Markdown & JSON | Public/PPE surface proven | Current runtime/usage not revalidated here | UNKNOWN | revalidate bounded live function when next touched |
| Website Link & Redirect Auditor | Public/PPE surface proven | Current runtime/usage not revalidated here | UNKNOWN | revalidate bounded live function when next touched |
| Canada Grocery Basket Saver | **Private** (`isPublic=false`) | 1 Owner cloud smoke run on direct fixture data; no outside user proven | UNKNOWN | one small real upstream validation requires explicit metered-spend approval; public/revenue gate remains open |

## First Beer counter
**Evidence status:** 🟡 NOT YET PROVEN IN THIS LEDGER.  
Do not celebrate or reset the counter from memory. First Beer closes only when a dated outside revenue/payment receipt is linked to an exact product.


## 2026-10-02 — CANADA GROCERY BASKET SAVER COMMERCIAL RECEIPT
- Public status: **false/private**.
- Internal usage proof: one Owner-triggered direct-fixture cloud smoke run SUCCEEDED. This is QA usage, not external demand.
- External users: none proven.
- Revenue: UNKNOWN / no receipt.
- Build 0.1.3 cloud-build usage readback was approximately USD 0.003724; this is a build-cost datapoint only, not product run economics.
- Real upstream grocery comparison cost: not measured because no metered upstream run was authorized.
- First Beer: unchanged / NOT PROVEN.

## 2026-10-02 — GROCERY SAVER METERED VALIDATION ATTEMPT
- Owner approved one tiny real-world metered validation.
- Planned specimen: 2 grocery queries × 2 retailers in Vaughan, ON.
- Execution did not start because the existing Grandpa execution road was offline.
- No upstream Actor call occurred; no new metered validation cost was incurred.
- Commercial status remains unchanged: private / no external users / no revenue proof.
- Next: execute the same bounded specimen when the qualified Apify road is reachable; no fresh approval required unless scope/cost expands materially.


## 2026-10-02 — GROCERY SAVER LIVE VALIDATION ECONOMICS
- Product remains **private**; no external users or revenue are proven.
- Paid upstream run `lBgtCL4a1voscugHA` (wrong-region defect discovery): **US$0.2182**.
- Paid upstream run `wwNjQxDSLKb9w5q09` (Greater-Toronto compatibility run): **US$0.2182**.
- Upstream subtotal evidenced: **US$0.4364**.
- Outer product validation/replay run usage evidenced across `PfGucJyoBXnHjtRcX`, `ZxureWnoFRFBCUJa8`, `ELxx7RSxKM1iTOVVo`, `caJDB1R0xNBQS4Otd`: approximately **US$0.0008703**.
- Repair build usage 0.1.4 + 0.1.5 + 0.1.6: approximately **US$0.0109273**.
- Known surfaced validation/repair cycle usage from these receipts: approximately **US$0.4482**, excluding any standalone storage-read charges not represented in those receipts.
- Commercial implication: upstream dependency cost dominates our own compute by orders of magnitude. Do not set public pricing or scale tests until the dependency economics are explicitly solved or replaced.
- First Beer remains NOT PROVEN.


## 2026-10-02 — GROCERY SAVER SOURCE-ECONOMICS REPAIR
- Superseded comparison source observed specimen: **US$0.2182** for 2 queries × 2 retailers.
- Replacement source-only probe `LnpVHdOzpZROfeMCp`: **US$0.00833**, 12 charged result rows.
- Final integrated child source run `XAtZJbJkb8lm19R59`: **US$0.00833**, 12 charged result rows.
- Final outer Actor run `Jt95xzqfn1KIBUz0s`: **US$0.0003619451** platform usage.
- Observed replacement-source cost is roughly **26× lower** than the superseded source for the same bounded 2×2 specimen shape.
- Production guard: every replacement-source call sets `maxTotalChargeUsd=0.10`; input/output row limits also bound the work.
- Cost reporting rule: pay-per-event settlement can lag run completion. Provisional child usage is never reported as final; unresolved receipts are `pending`/null and the upstream run ID is retained for reconciliation.
- Coverage tradeoff: current cheap road is limited to supported Loblaw-family banners and remains a third-party dependency.
- Product remains private; external customer usage, revenue, First Beer and profitability remain **NOT PROVEN**.

## 2026-10-02 — GROCERY SAVER RELEASE-PRICING CANDIDATE
- Current LKG remains private build 0.1.10.
- Replacement source specimen cost: US$0.00833 for 12 rows; source hard cap: US$0.10/run.
- Current bounded maximum result shape: 10 queries × 4 retailers × 3 rows = 120 source rows, roughly US$0.0828 at the observed source result rate plus start charge.
- Candidate future PPE event: **US$0.25 per completed basket decision**.
- Under Apify's current 80% creator payout formula, US$0.25 yields US$0.20 before platform costs. Approximate margin after a US$0.10 hard source cap is ~US$0.10 before our small runtime; at the observed 120-row rate it is ~US$0.117 before our runtime.
- Pricing is NOT configured and publication is NOT authorized. Commercial-source rights/provenance remains the blocking gate.

## 2026-10-02 — GROCERY SAVER COST-FIRST RELEASE POSTURE
- Owner direction: concentrate on Actor #5 and avoid unnecessary source spend.
- Public candidate architecture is now **direct-data optimizer mode**: user-supplied comparison rows in, trip-aware basket decision out.
- Public candidate upstream grocery-data cost target: **US$0** because the Actor will not purchase/call a grocery source in this mode; normal Apify runtime/platform costs still apply.
- The technically cheaper community scraper road remains private-development-only until commercially defensible source rights exist.
- No more paid source qualification runs merely to repeat optimizer proof.
- Next commercial work: Store positioning, PPE/pricing for optimizer-only value, support/rollback, and release-gate review.
