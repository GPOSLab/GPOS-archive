# Changelog

## 0.2.1 — release-candidate optimization

- Added explicit `no_plan` and `incomplete_plan` recommendation states.
- Prevented savings-vs-single calculations when no complete one-store baseline exists.
- Deduplicated explicit basket queries case-insensitively.
- Canonicalized retailer labels case-insensitively to avoid fake extra-store penalties.
- Charged hassle cost only for stores actually used by selected items.
- Expanded deterministic QA from 4 cases to 13 cases.
- Reworked Apify input UI with schema-based comparison rows, prefill, sections, and clearer limits.
- Added typed dataset fields and clearer output descriptions for API/agent consumers.
- Expanded Store README and source/data-rights boundary.
