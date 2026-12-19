# GPOS ACTOR FACTORY — CANONICAL BUILD QUEUE

**Date:** 2026-10-02
**State:** 🟢 CURRENT / OWNER-APPROVED DIRECTION
**Build mode:** ONE BY ONE

## Mission
Build useful Apify Actors that:
1. help solve a real human problem;
2. have some plausible path to small revenue or cost recovery;
3. show evidence of real activity / demand before build;
4. avoid crowded generic clone territory where possible;
5. return reusable machinery to GPOS after validation.

## Mandatory flow
**HUMAN PROBLEM → PULSE CHECK → COMPETITION GAP → GPOS REUSE → BUILD → TEST → REAL-WORLD VALIDATION → RELEASE → SALVAGE REUSABLE BONES INTO GPOS**

Weak evidence = HOLD, not invented demand.
High traffic = road exists, not permission to clone.

## Canonical candidate queue

1. **Canada Grocery Basket Saver** — 🟢 PRIVATE DEPLOYED build 0.1.3 / direct-fixture cloud smoke PASS; 🟡 real upstream validation open; reusable bones: product matching, trip-friction optimization, comparison engine.
2. **Terms / Fees / Policy Change Watcher** — meaningful before/after changes only; reusable bones: watcher engine, snapshots, diffing, evidence, alerts.
3. **Job Repost / Ghost-Job History Helper** — track reposts, removals and material description changes; reusable bones: stable IDs, history, change detection, alerts.
4. **Facebook Marketplace Buyer Helper** — fair-price, suspicious-pattern, duplicate/stale listing signals; do NOT build as a raw scraper clone; reusable bones: marketplace ingestion, similarity, evidence, price comparison.
5. **eBay Sold-Price Reality Check** — condition-aware sold comps and simple price band; reusable bones: comps, normalization, statistics, evidence.
6. **Apple Refurbished Restock + Price Watch** — watch model/configuration availability and price changes; reusable bones: inventory watcher, stock/price diff, alerts.
7. **Kijiji Fair-Price + New-Deal Helper** — deal watch + fair-price/history layer above raw listings; reusable bones: classifieds ingestion, matching, price history, alerts.
8. **Rental Listing Reality Checker** — duplicate, stale/repost, price-change and comparable clues; reusable bones: listing normalization, history, similarity, evidence.
9. **Stock Event Translator** — filings, earnings, dividends, splits and major company-event timeline; no buy/sell advice; reusable bones: timeline builder, evidence, document extraction, change alerts.
10. **Personal Recall Watcher** — food/drug/device/product recall matching; reusable bones: official-feed ingestion, normalization, dedupe, priority alerts.
11. **Flight Disruption Evidence Tracker** — delay/gate/time history and evidence packet; reusable bones: timeline, change detection, evidence, alerts.
12. **Canada Used-Car Value + Recall/Listing Helper** — comps, recall/listing clues and duplicate detection; reusable bones: vehicle normalization, VIN/comps, history, alerts.
13. **Accessibility Quick-Fix Report** — obvious actionable accessibility issues, not a legal-compliance certificate; reusable bones: DOM inspection, rules engine, evidence, reporting.
14. **App Store Review Pain Summarizer** — group recurring complaints and feature requests; reusable bones: review ingestion, clustering, evidence, summarization.

## Current build order
### Active / first batch
1. Canada Grocery Basket Saver — PRIVATE build 0.1.7; one real upstream validation completed; locality + upstream economics gate remains OPEN; publication HOLD
2. Terms / Fees / Policy Change Watcher — next candidate after #1 gate or explicit lane switch
3. Job Repost / Ghost-Job History Helper — queued

### Second batch candidates
4. Facebook Marketplace Buyer Helper
5. eBay Sold-Price Reality Check
6. Apple Refurbished Restock + Price Watch

Remaining candidates stay in queue until their Pulse Check is refreshed before build.

## Actor Factory acceptance fields
Every candidate must carry:
- Human problem
- Demand signal(s)
- Existing competitors
- Observable usage/activity where available
- What users still do manually
- Our useful difference
- GPOS reusable bones / GPOS PAYBACK
- Build difficulty / cost / support burden where known
- Gate: BUILD / HOLD / DROP

## Confirmed archaeology anchors from prior lost table
Facebook / Apple / eBay confirmed by Owner.
Stocks / stock-market discussion = same-session contextual anchor; exact original row wording remains unrecovered.
Do not overwrite this queue with the old unrecovered table; keep archaeology and current queue as separate records.

## Two-opinion standing rule
- Assistant opinion and GPOS opinion should both be shown for substantive Actor portfolio/build decisions.
- Jerry and Marusya should visibly fire when materially applicable.

## CREW
- Jerry: human-problem / missing-step / competition seam.
- Gertruda: current market evidence / provenance.
- Dobby: source / evidence / artifact handling.
- Bone Smuggler: reject generic clones and false demand.
- Marusya: preserve queue, status, build order, and handoff.

## MARUSYA DELTA
Current: original 14-candidate help-first queue preserved; **1 is now an established private deployment and 13 remain not-yet-built candidates**.
Mode: build one by one.
Next: Canada Grocery Basket Saver requires one bounded real upstream validation before public release; every later candidate still refreshes Pulse Check before BUILD.

## BONE WATCH
**TRAFFIC PROVES THE ROAD; THE PRODUCT IS THE MISSING STEP.**

---

## 2026-10-02 — MANDATORY QA / RELEASE PACK
Every Actor in this queue now inherits the canonical Donkey Lab harness: `/GPOS/Donkeys_Laboratory/ACTOR_QA_RELEASE_HARNESS_CURRENT.md`.

Updated mandatory flow:
**HUMAN PROBLEM → PULSE CHECK → COMPETITION GAP → GPOS REUSE → SPEC/FREEZE → BUILD → TECHNICAL TEST → QA → SECURITY/ADVERSARIAL → REAL-WORLD VALIDATION → PRIVATE DEPLOY → RELEASE GATE → PUBLICATION → POST-RELEASE CHECK → GPOS BONE SALVAGE → CURRENT UPDATE.**

No Actor may be called WORKING merely because it built or deployed. Build, test, deploy, public visibility, and runtime proof remain separate receipts.

### Required Actor closeout
- QA + negative/edge tests complete.
- Security/adversarial review complete or explicit HOLD.
- Real-world specimen validated where feasible.
- Release/readme/input/output/pricing/support surfaces checked.
- Rollback/LKG preserved.
- Post-release bounded verification completed where appropriate.
- Reusable GPOS bones appraised and salvaged only if proven.
- Per-Actor CURRENT + Factory queue + task state updated by Marusya.

### Automatic crew
Jerry + Gertruda + Dobby + NDT Guy + Scammer + Bone Smuggler + Marusya; Maya/Reanimator joins for support/recovery when materially useful.

## MARUSYA DELTA — QA LOCK
Current: Canada Grocery Basket Saver has crossed BUILD → QA → SECURITY → PRIVATE DEPLOY → direct-fixture cloud smoke; every remaining candidate inherits the same Donkey QA/release machinery.
Next: Actor #5 real upstream validation remains open; no public promotion until that proof and release gate close.


---

## 2026-10-02 — QUEUE EXECUTION RECEIPT #1
Canada Grocery Basket Saver moved from candidate-only to **established private deployment**.

Proof boundary: build 0.1.3 succeeded; 5/5 pure-logic tests PASS; Apify schemas PASS; final production dependency audit reports 0 vulnerabilities; one cloud runtime smoke on direct fixture rows SUCCEEDED; Apify readback confirms `isPublic=false`.

Open: real Canadian grocery source validation, cost observation, public Store/pricing/release decision, external usage, revenue.

Queue consequence: preserve the original 14-idea lineage, but operationally **13 not-yet-built candidates remain**.
