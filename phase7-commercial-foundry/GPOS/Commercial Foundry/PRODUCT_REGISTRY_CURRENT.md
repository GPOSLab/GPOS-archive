# GPOS COMMERCIAL FOUNDRY — PRODUCT REGISTRY CURRENT

**Date:** 2026-10-02  
**Rule:** portfolio identity + per-product CURRENT must travel together. Missing identity or missing current proof = HOLD, never invented state.

## Production Line #1 — Apify Actor Factory
Project home: `/GPOS/Apify Actors/`

### Established products
1. **Website Contact Enricher** — `gpos_lab/my-actor` — 🟢 published/working by Owner confirmation; v0.1.2 source preserved; independent current runtime revalidation remains separate.
2. **After-Purchase Money Saver** — `gpos_lab/gpos-after-purchase-money-saver` — 🟡 private deployed build 0.3.8 / 35-of-35 technical PASS preserved; UI/release/publication gate open.
3. **Web Page to Markdown & JSON** — `gpos_lab/web-page-cleaner` — 🟢 public + pay-per-event surface proven; 🟡 exact build/runtime health not independently revalidated.
4. **Website Link & Redirect Auditor** — `gpos_lab/website-link-redirect-auditor` — 🟢 public + pay-per-event surface proven; 🟡 exact build/runtime health not independently revalidated.
5. **Canada Grocery Basket Saver — Trip-Aware** — `gpos_lab/canada-grocery-basket-saver` — 🟢 private deployed build 0.1.3 + direct-fixture cloud runtime PASS + dependency audit 0 vulnerabilities; 🟡 real upstream validation open; 🔴 not public / no external revenue proof.

Canonical Actor portfolio CURRENT: `/GPOS/Apify Actors/ACTOR_FACTORY_CURRENT_2026-10-01.md`
Actor #5 CURRENT: `/GPOS/Apify Actors/Canada Grocery Basket Saver/CANADA_GROCERY_BASKET_SAVER_CURRENT_2026-10-02.md`

### Remaining approved candidate/build queue — one by one
1. Terms / Fees / Policy Change Watcher
2. Job Repost / Ghost-Job History Helper
3. Facebook Marketplace Buyer Helper
4. eBay Sold-Price Reality Check
5. Apple Refurbished Restock + Price Watch
6. Kijiji Fair-Price + New-Deal Helper
7. Rental Listing Reality Checker
8. Stock Event Translator
9. Personal Recall Watcher
10. Flight Disruption Evidence Tracker
11. Canada Used-Car Value + Recall/Listing Helper
12. Accessibility Quick-Fix Report
13. App Store Review Pain Summarizer

Canonical original queue: `/GPOS/Apify Actors/ACTOR_BUILD_QUEUE_CURRENT_2026-10-02.md`

## Future production lines
None created yet. Add only after a real external commercial product class exists (for example API/SaaS/connector), then register the line here with exact project-home pointer and CURRENT.

## Every registered product must carry
Exact identity; human problem; platform; project home; current version/build; proof layers; Pulse disposition; QA/security state; deploy/public/runtime state; pricing model; usage; cost; revenue; support/rollback; GPOS payback; exact next action.

## MARUSYA DELTA
Commercial Foundry now has **5 established Actor identities + 13 remaining Actor candidates**. Actor #5 is deliberately classified private-deployed/runtime-smoke-proven rather than public/paid.


## 2026-10-02 — Registry delta: Canada Grocery Basket Saver
**Canada Grocery Basket Saver — Trip-Aware** — `gpos_lab/canada-grocery-basket-saver` — current LKG **0.1.6** / private / 12-of-12 QA PASS / schemas PASS / dependency audit 0 vulnerabilities / real upstream compatibility exercised / size-fidelity repair proven on paid source rows. Normal mode now requires Canadian postal code. Public/commercial release remains 🟠 HOLD for exact-local proof as needed and, more importantly, upstream-cost/pricing viability (~US$0.2182 upstream usage for a 2-query × 2-retailer specimen).


## 2026-10-02 — Registry delta: Grocery source replacement
**Canada Grocery Basket Saver — Trip-Aware** — current LKG **0.1.10** (`LN2dynhssw7pUj7k6`) / private / **16-of-16 QA PASS** / schemas PASS / dependency audit 0 vulnerabilities.

Normal mode now uses a bounded adapter to `yugenox/loblaws-grocery-scraper` rather than the prior expensive comparison Actor. Final 2-query × 2-retailer source usage settled at **US$0.00833** versus **US$0.2182** observed with the superseded source. Current source calls carry a **US$0.10 maximum charge ceiling**, maximum 3 candidates per query/store, max 10 queries, max 4 supported Loblaw-family banners, and postal-code-only locality.

Final integrated run `Jt95xzqfn1KIBUz0s` succeeded and selected exact requested package sizes. Product remains **private**. Release gate is now primarily third-party source/provenance reliability + pricing/support/Store release review, not the earlier source-cost blocker.

## 2026-10-02 — Grocery Saver release-gate delta
Canada Grocery Basket Saver current LKG is private build **0.1.10**. Technical/private source economics are qualified with the replacement Loblaw-family source, but public monetized release is **HOLD** on third-party source commercial-rights/provenance. Candidate future PPE price: US$0.25 per completed basket decision, not configured. Alternative safe release lane: optimizer-only/direct-data mode.

## 2026-10-02 — ACTOR #5 COST-FIRST RELEASE CANDIDATE
**Canada Grocery Basket Saver — Trip-Aware**
- Current private LKG remains build 0.1.10.
- Release candidate scope changed to **direct-data optimizer mode only**.
- Public candidate does not depend on the disputed grocery scraper road and therefore carries no purchased upstream grocery-data cost by design.
- Cheap scraper adapter remains private-development-only pending commercial-use clearance.
- Publication remains separate and unproven; next gate is Store/pricing/support/release review for optimizer-only mode.

## 2026-10-02 — ACTOR #5 OPTIMIZER PACKAGE CREATED
**Canada Grocery Basket Saver — Trip-Aware** now has a standalone optimizer-only release candidate:
- package: `grocery-basket-trip-optimizer-0.2.0.zip`;
- Library home: `/GPOS/Apify Actors/Canada Grocery Basket Saver/Optimizer Release/`;
- SHA-256: `f2e6fb403ca06059cebd6fbb00c941c3a680da95dc96b55e323ea56a63b20176`;
- local source/logic proof: PASS / 4-of-4 tests;
- public-candidate purchased grocery-data cost: US$0 by design;
- cloud LKG remains private 0.1.10 until 0.2.0 is independently built/tested through a qualified non-RDC Apify road;
- publication/users/revenue remain unproven.

## 2026-10-02 — ACTOR #5 OPTIMIZER 0.2.1 LOCAL CANDIDATE
**Canada Grocery Basket Saver — Trip-Aware** now carries optimizer-only local release candidate **0.2.1**.
- package SHA-256: `0e7ffd0a803dcf026482bcc0734129636855536c5731204d000103c8fd652502`;
- direct-data / no purchased grocery-data dependency;
- clean-extract logic QA: **13/13 PASS**;
- Apify input/output/dataset surfaces optimized locally;
- new logic guards: no-plan state, incomplete-plan state, complete-single baseline gate, case-insensitive retailer/query canonicalization, actual-used-store hassle costing;
- static source sweep: no retailer fetch, upstream Actor call, shell/eval execution path;
- fresh cloud dependency audit/build/runtime still unproven;
- cloud LKG remains private **0.1.10**;
- execution order: **Apify optimization complete locally → Tailscale nerve → private 0.2.1 cloud qualification**.
