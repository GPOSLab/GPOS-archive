# Grocery Basket Trip Optimizer

**Turn grocery price rows into a practical shopping plan.** Give this Actor comparison data you already have, set how much an extra store visit is worth to you, and it decides whether the best complete basket is one store or a split across multiple stores.

This release is intentionally **source-neutral**. It does not scrape retailers, call a grocery-price provider, or purchase upstream grocery data. That keeps the optimizer cheap and makes it usable with your own spreadsheet exports, internal price feeds, licensed data, or results from another Actor. Normal Apify platform/runtime charges still apply.

## What it answers

Raw price comparison tells you which individual item is cheapest. It does not answer the final shopping question: **is the saving worth another stop?**

The Actor evaluates:

- the cheapest complete one-store basket;
- split-store baskets using up to 2 or 3 stores;
- your `extraStorePenalty` for each additional stop;
- match-confidence filtering;
- requested package-size fidelity when the query includes a measurable size such as `2L`, `750g`, or `12`;
- incomplete basket coverage and evidence warnings.

The result includes the recommended plan, raw and adjusted totals, savings versus a complete one-store baseline when that comparison is valid, and the item-level rows selected for the recommendation.

## Quick start

The easiest first run is the prefilled example in the Apify input UI. Replace the example rows with your own comparison data and press **Start**.

Each `comparisonRows` item should contain at least:

- `query` — basket item, for example `milk 2L`;
- `retailer` — store/retailer label;
- `price` — positive CAD price.

Useful optional fields include `product`, `packageSize`, `matchConfidence`, `matchScore`, `store`, and `sourceUrl`.

Example:

```json
{
  "queries": ["milk 2L", "eggs 12"],
  "maxStores": 2,
  "extraStorePenalty": 5,
  "minMatchConfidence": "medium",
  "comparisonRows": [
    {"query":"milk 2L","retailer":"store-a","price":5.48,"packageSize":"2l","matchConfidence":"medium","matchScore":0.45},
    {"query":"eggs 12","retailer":"store-a","price":3.79,"packageSize":"12ea","matchConfidence":"high","matchScore":0.92},
    {"query":"milk 2L","retailer":"store-b","price":5.49,"packageSize":"2l","matchConfidence":"medium","matchScore":0.45},
    {"query":"eggs 12","retailer":"store-b","price":3.93,"packageSize":"12ea","matchConfidence":"high","matchScore":0.92}
  ]
}
```

## Decision settings

`maxStores` controls how many stores may be used. `extraStorePenalty` is your own estimate of the time, fuel, parking, and inconvenience of every additional stop after the first. A high penalty naturally favors one-store plans; a low penalty allows a split basket when the item savings justify it.

`minMatchConfidence` can be `low`, `medium`, or `high`. Rows below the selected floor are removed before optimization. If filtering makes the basket incomplete, the Actor reports an `incomplete_plan` rather than pretending the result is complete.

## Output

The default dataset contains:

1. one `_type = basket_decision` row with the overall recommendation; and
2. `_type = shopping_item` rows with the evidence selected for that recommendation.

A compact summary is also stored in the run key-value store under `OUTPUT`.

Possible recommendation states are:

- `one_store` — complete basket at one store;
- `split_store` — complete basket across multiple stores;
- `incomplete_plan` — some basket items could not be covered;
- `no_plan` — no usable comparison rows survived validation.

Savings versus one store are reported only when a **complete one-store baseline** exists. This prevents misleading comparisons between a complete split basket and an incomplete single-store basket.

## Data and commercial boundary

The Actor does not acquire grocery data. You are responsible for having the right to use the comparison data you submit. This separation is deliberate: the optimizer can remain stable while data sources change independently.

## Limits in this release

- currency is CAD;
- up to 1,000 comparison rows;
- up to 100 explicit basket queries;
- up to 3 stores in a plan;
- package-size parsing currently covers common `ml`, `L`, `g`, `kg`, `ea`, and `ct` forms;
- the Actor optimizes the supplied rows; it does not verify that source prices are current.

## Reliability

The 0.2.1 release candidate includes a 13-case deterministic logic suite covering size fidelity, one-store and split-store decisions, incomplete coverage, confidence floors, zero/negative prices, sale prices, duplicate queries, retailer-name casing, and valid one-store savings baselines. Cloud build/runtime qualification remains a separate release step.
