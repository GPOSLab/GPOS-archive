# GPOS ACTOR FACTORY — PULSE SWEEP CURRENT

**Date:** 2026-10-02  
**State:** 🟢 FIRST HELP-FIRST MARKET PULSE SWEEP COMPLETE / BUILD DECISIONS REMAIN PER-ACTOR  
**Rule:** HUMAN PROBLEM → PULSE CHECK → COMPETITION GAP → GPOS REUSE → BUILD → TEST → REAL-WORLD VALIDATION → RELEASE

## Evidence boundary
This is a public-market snapshot from Apify Store pages checked on 2026-10-02. User/MAU/bookmark counts can change. "Crowding" is a qualitative first-page/store-density assessment, not an exact Store-wide actor count. Category usage does not prove demand for our exact differentiated product.

## Candidates

| # | Candidate | Related public pulse | Crowding | GPOS reuse | Gate |
|---|---|---|---|---|---|
| 1 | Facebook Marketplace Buyer Helper — fair-price + risk clues + duplicate/stale listing signals | Apify FB Marketplace scraper ~11K total users / ~838 MAU / 172 bookmarks | HIGH base-scraper crowding | marketplace ingestion, normalization, evidence, similarity, change tracking | 🟢 BUILD only as second-layer helper; do not clone scraper |
| 2 | eBay Sold-Price Reality Check — condition-aware sold comps and simple price band | eBay sold-listing actor ~126 total / ~32 MAU; several competing sold-comps actors | MED-HIGH | marketplace comps, normalization, statistics, evidence | 🟢 BUILD if human-facing differentiation is strong |
| 3 | Apple Refurbished Restock + Price Watch | Apple Refurbished actor ~2 total / ~1 MAU; very new | LOW | watcher, price/stock diff, alerts | 🟢 SMALL BUILD candidate; cheap test |
| 4 | Canada Grocery Basket Saver — cheapest basket by location/store | Loblaws grocery actor ~128 total / ~16 MAU; grocery comparison actor ~25 total / ~4 MAU | MED | product matching, unit-price normalization, comparison, location filters | 🟢 STRONG BUILD candidate |
| 5 | Kijiji Fair-Price + New-Deal Helper | Kijiji actor ~32 total / ~16 MAU; multiple Kijiji scrapers exist | MED-HIGH | classifieds ingestion, matching, price history, alerts | 🟢 BUILD only above raw scraper layer |
| 6 | Job Repost / Ghost-Job History Helper | LinkedIn jobs actor ~2.8K total / ~408 MAU; dedicated change monitors are still small/new | HIGH base; LOW-MED derivative | change engine, stable IDs, history, alerts | 🟢 STRONG differentiated candidate |
| 7 | Rental Listing Reality Checker — price-change, duplicate, stale/repost and comparable clues | Zillow rentals actor ~114 total / ~23 MAU; major Zillow actor ~6.7K total / ~566 MAU | MED-HIGH | listing normalization, history, duplicate/similarity, evidence | 🟢 BUILD derivative, not another Zillow scraper |
| 8 | Stock Event Translator — filings/earnings/dividends/splits/news timeline, no buy/sell advice | Yahoo Finance actors show active usage; one ~54 total / ~4 MAU; SEC actors are newer/smaller | MED | timeline, evidence, document extraction, change alerts | 🟡 BUILD after stronger exact-niche pulse |
| 9 | Terms / Fees / Policy Change Watcher — meaningful before/after only | Website Change Detector ~80 total / ~5 MAU; only a few focused competitors found | LOW-MED | universal watcher, diff, evidence, alert core | 🟢 STRONG GPOS-REUSE candidate |
| 10 | Personal Recall Watcher — food/drug/device/product recall matching | FDA recall actors are new; examples ~2 total / ~1 MAU | LOW | official-feed ingestion, normalization, dedupe, alerts | 🟢 HELP-FIRST small build; revenue uncertain |
| 11 | Flight Disruption Evidence Tracker — delay/gate/time history and clean evidence packet | Flight Status Tracker ~3 total / ~2 MAU | LOW | timeline, change detection, evidence, alerts | 🟡 SMALL experiment after top batch |
| 12 | Canada Used-Car Value + Recall/Listing Helper | Canadian used-car actors are new, examples ~2 total / ~1 MAU | LOW-MED | vehicle normalization, VIN, comps, duplicate detection, alerts | 🟡 HOLD for stronger pulse / source plan |
| 13 | Accessibility Quick-Fix Report — actionable obvious issues, not legal certification | WCAG audit actor ~2 total / ~1 MAU; very few direct competitors found | LOW | DOM inspection, evidence, rules engine, report generation | 🟡 HELP-FIRST experiment; low demand proof |
| 14 | App Store Review Pain Summarizer — group recurring complaints and feature requests | Apple App Store scraper ~22 total / ~1 MAU; newer review actors exist | LOW-MED | review ingestion, clustering, evidence, summarization | 🟡 Later candidate |

## First batch recommended for preparation
1. Canada Grocery Basket Saver
2. Terms / Fees / Policy Change Watcher
3. Job Repost / Ghost-Job History Helper

Reason: three materially different human problems, visible category heartbeat, differentiated gap, and strong reusable GPOS machinery.

## Second batch candidates
- Facebook Marketplace Buyer Helper
- eBay Sold-Price Reality Check
- Apple Refurbished Restock + Price Watch

## Hard rules
- High category traffic does not authorize a clone.
- Low competition does not prove demand.
- Weak evidence = HOLD.
- For high-crowding categories, build the missing second step users still do manually.
- Prefer Actors that solve a human problem and leave a reusable GPOS organ.
- Monetization is secondary to usefulness; keep pricing understandable and low enough for the human problem.

## CREW FIRED
- Gertruda: separated category pulse from exact-product demand and preserved dated evidence boundaries.
- Jerry: identified second-layer opportunity in crowded categories rather than scraper cloning.
- Dobby: captured current public Store evidence and candidate matrix.
- Bone Smuggler: rejected low-value generic clones; kept only differentiated/help-first candidates.
- Marusya: this file is the current pulse-sweep handoff.

## BONE WATCH
**TRAFFIC PROVES THE ROAD; THE PRODUCT IS THE MISSING STEP.** A strong Actor opportunity is often not another collector but the useful decision, comparison, alert, evidence, or explanation people still perform manually after collection.
