# CANADA GROCERY BASKET SAVER — PUBLIC RELEASE GATE — 2026-10-02

**Actor:** `gpos_lab/canada-grocery-basket-saver`  
**Current LKG:** private build **0.1.10** (`LN2dynhssw7pUj7k6`)  
**Live visibility check:** `isPublic=false`  
**Gate result:** 🟠 HOLD — source commercial-rights/provenance unresolved

## What is green
- private deployment and cloud runtime;
- 16/16 local suite + schemas;
- final cloud dependency audit at 0 vulnerabilities;
- exact postal-code store resolution on the current Vaughan-area specimen;
- exact requested-size selection;
- source-only and integrated runtime receipts;
- source cost dropped from US$0.2182 to US$0.00833 on the bounded comparable specimen;
- source hard cap US$0.10/run;
- billing-settlement honesty and child-run receipt retention.

## Why public monetized release is still held
Current replacement source is `yugenox/loblaws-grocery-scraper`, a newly published community Actor. Its Store material says it reads Loblaw storefront/app JSON endpoints. Loblaw's published terms describe its sites/apps as personal/non-commercial and prohibit automated scraping/data-extraction tools. Apify states Community Actors are not vetted or guaranteed for legal compliance and users must perform their own due diligence.

This does not prove the source is unlawful; it means GPOS does not yet have enough evidence to call commercial reuse GREEN.

## Commercial alternatives
1. **Commercially cleared source:** replace or obtain explicit permission/licence.
2. **Optimizer-only release:** accept user-supplied `comparisonRows`/structured price data and sell the trip-aware decision layer without bundling the disputed scrape dependency.
3. **Licensed source later:** Vynn offers a technically suitable Canadian API, but its published commercial-use plan starts at CAD 499/month; too much fixed overhead before demand proof.
4. **Quebec experimental source:** épiceries.ca exposes a free public read-only API with attribution/reasonable-use instructions, but commercial permission is not explicit and coverage is Quebec-focused, so it is not a Canada-wide production substitute yet.
5. **Open Prices:** legally open/ODbL-compatible data road, but observed Canadian coverage is too sparse for current live basket comparison (674 CAD price records total at check; only 10 dated since 2026-09-01).

## Pricing candidate after source gate clears
Candidate PPE: **US$0.25 per completed basket decision**.

Rationale:
- current bounded source maximum is 120 source rows;
- observed source rate ~US$0.00069/result => ~US$0.0828 plus start charge at that shape;
- hard source charge cap US$0.10;
- Apify current creator payout = 80% of event revenue minus platform costs;
- US$0.25 event => US$0.20 creator-side revenue before costs, leaving ~US$0.10 under hard source cap before our small runtime, or ~US$0.117 at the observed 120-row source rate.

This is a candidate only. No monetization change has been made.

## Current decision
Do not publish the scraper-backed normal mode yet. Preserve 0.1.10 privately. The next product decision is either commercial-source clearance or an optimizer-only/direct-data public lane.
