# Website Contact Enricher — Evidence-First

Turn public company websites into **one clean row per company**.

Instead of dumping every email as a separate dataset item, this Actor scans the homepage plus a small number of high-value public pages and returns a compact company-level record with source evidence.

## What it extracts

- Public email addresses
- Public phone numbers
- Official social profile links
- Company/organization name when exposed in JSON-LD
- Best contact page discovered
- Exact pages scanned
- Evidence for each extracted value
- Per-site errors instead of silently failing the whole run

## Why this Actor exists

Many contact scrapers produce noisy, repeated rows. This Actor is designed for **CRM enrichment, spreadsheet enrichment, AI agents, research, and company datasets** where one predictable record per website is easier to use.

## Input

```json
{
  "urls": [
    "https://apify.com",
    "https://example.org"
  ],
  "maxPagesPerSite": 4,
  "requestTimeoutSecs": 12,
  "includeEvidence": true
}
```

## Output example

```json
{
  "inputUrl": "https://company.example/",
  "resolvedUrl": "https://company.example/",
  "domain": "company.example",
  "organizationName": "Example Company",
  "emails": ["hello@company.example"],
  "phones": ["+14165551234"],
  "socials": {
    "linkedin": ["https://www.linkedin.com/company/example-company"]
  },
  "contactPage": "https://company.example/contact",
  "pagesScanned": [
    "https://company.example/",
    "https://company.example/contact"
  ],
  "evidenceCount": 3,
  "errors": [],
  "scrapedAt": "2026-09-29T00:00:00.000Z"
}
```

## Pricing design

The source includes a draft PPE event named `site-enriched` at **$0.005 per processed website**. Final pricing should be verified in Apify Console before publication. Apify pricing configuration is authoritative.

## v0.1.2 boundaries

- Public web pages only.
- HTTP fetches only; no browser in v0.1, which keeps cost and memory low.
- Up to 50 input sites and 8 pages per site.
- It does not bypass logins, CAPTCHAs, access controls, or anti-bot protections.
- It does not verify mailbox ownership or deliverability.
- Some JavaScript-only websites will expose limited data without browser rendering.

## Next earned upgrades

Only after real usage proves they are needed:

- CSV/XLSX input and enriched spreadsheet output.
- Optional DNS/MX validation.
- Optional browser fallback for JavaScript-only pages.
- Confidence scoring and role classification (`support`, `sales`, `press`, etc.).

## v0.1.2 pre-flight fixes

- Tightened email de-obfuscation so ordinary words containing `at` are not rewritten.
- Rejects common ISO/date-like strings before phone normalization.
- Removes code/pre/script/style text from visible phone scanning so documentation examples do not become contacts.
- Visible-text phone detection rejects bare digit runs; `tel:` links remain trusted and normalized.
- Failed websites return an error row without triggering the `site-enriched` paid event.
- Successful PPE output uses the current Apify `Actor.pushData(result, eventName)` charging pattern.
