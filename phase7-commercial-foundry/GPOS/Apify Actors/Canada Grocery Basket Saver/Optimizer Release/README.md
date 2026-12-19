# Grocery Basket Trip Optimizer

A source-neutral decision Actor for grocery comparison data.

It does **not** scrape retailers and does **not** buy grocery data. You supply structured comparison rows; the Actor decides whether the cheapest practical basket is one store or a split across multiple stores after applying your own extra-store hassle cost.

## Why use it

Raw price comparison does not answer the final shopping question: **is saving a few dollars worth another stop?** This Actor converts price rows into a practical basket plan.

## Input

Required: `comparisonRows`.

Each row should include:
- `query`
- `retailer`
- `price`

Optional evidence fields:
- `product` / `matched_product`
- `packageSize` / `package_size`
- `matchConfidence` / `match_confidence`
- `matchScore` / `match_score`
- `store`
- `sourceUrl` / `source_url`

Decision controls:
- `maxStores`: 1–3
- `extraStorePenalty`: CAD cost of every additional stop after the first
- `minMatchConfidence`: low / medium / high

## Output

- best complete one-store basket
- best split-store basket
- recommended plan after hassle cost
- raw and net savings versus best one-store plan
- missing-item warnings
- weak-match warnings
- package-size fidelity checks
- selected item evidence rows

## Example

```json
{
  "queries": ["milk 2L", "eggs 12"],
  "maxStores": 2,
  "extraStorePenalty": 5,
  "minMatchConfidence": "medium",
  "comparisonRows": [
    {"query":"milk 2L","retailer":"store-a","price":5.48,"package_size":"2l","match_confidence":"medium","match_score":0.45},
    {"query":"eggs 12","retailer":"store-a","price":3.79,"package_size":"12ea","match_confidence":"high","match_score":0.92},
    {"query":"milk 2L","retailer":"store-b","price":5.49,"package_size":"2l","match_confidence":"medium","match_score":0.45},
    {"query":"eggs 12","retailer":"store-b","price":3.93,"package_size":"12ea","match_confidence":"high","match_score":0.92}
  ]
}
```

## Commercial boundary

This package intentionally contains **no retailer scraper and no paid upstream grocery dependency**. Source acquisition stays outside the product core. Users are responsible for having the right to use any input data they provide.

## Proof boundary

This source package is a release candidate extracted from the previously proven direct-data optimizer behavior. Publication, external usage, paid usage, and revenue require separate receipts.
