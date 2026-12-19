# GPOS Data Steward — 5-listing public evidence dry-run
**18 December 2026 (Toronto).** Internal demonstration only; no affiliation with the listed organizations, no commission, no invoices or contact. No buyer, earnings, future demand, or authorization to modify a listing.

## Scope and results

Compare exactly five Toronto Public Library branch listings, five organization-level fields each, between A (TPL branch page) and B (City of Toronto Employment Services Portal location record). Sources are separate publishers; shared upstream information is possible. Scope excludes special hours, operational availability, accessibility claims, individual contact information, and all private data.

Status: S = supported by both sources after ordinary normalization (branch/library labels, abbreviations, postal spacing); D = discrepancy — clarification required; P = partial/unverified, one source supplies value and other does not state it. M = neither source states value. "Supported" does not guarantee present-day factual accuracy.

| Listing / sources | Field | A: TPL | B: City location record | Status |
|---|---|---|---|---|
| 1 / A1 B1 | Branch | North York Central Library | North York Central Library | S |
| 1 | Street | 5120 Yonge Street | 5120 Yonge Street | S |
| 1 | City/province | Toronto, ON | Toronto, Ontario | S |
| 1 | Postal code | M2N 5N9 | M2N 2N9 | D |
| 1 | Branch phone | 416-395-5535 | Not stated | P |
| 2 / A2 B2 | Branch | Albion | Toronto Public Library - Albion Branch | S |
| 2 | Street | 1515 Albion Road | 1515 Albion Road | S |
| 2 | City/province | Toronto, ON | Toronto, Ontario | S |
| 2 | Postal code | M9V 1B2 | M9V 1B2 | S |
| 2 | Branch phone | 416-394-5170 | 416-394-5170 | S |
| 3 / A3 B3 | Branch | Parkdale | Toronto Public Library - Parkdale Branch | S |
| 3 | Street | 1303 Queen Street West | 1303 Queen St W | S |
| 3 | City/province | Toronto, ON | Toronto, Ontario | S |
| 3 | Postal code | M6K 1L6 | M6K 1L6 | S |
| 3 | Branch phone | 416-393-7686 | 416-393-7686 | S |
| 4 / A4 B4 | Branch | Don Mills | Don Mills Library | S |
| 4 | Street | 888 Lawrence Avenue East | 888 Lawrence Ave East | S |
| 4 | City/province | Toronto, ON | Toronto, Ontario | S |
| 4 | Postal code | M3C 1P6 | M3C1P6 | S |
| 4 | Branch phone | 416-395-5710 | 416-395-5710 | S |
| 5 / A5 B5 | Branch | Downsview | Downsview Library | S |
| 5 | Street | 2793 Keele Street | 2793 Keele St | S |
| 5 | City/province | Toronto, ON | Toronto, Ontario | S |
| 5 | Postal code | M3M 2G3 | M3M 2G3 | S |
| 5 | Branch phone | 416-395-5720 | Not stated | P |

**Baseline 25 fields: 22 S / 1 D / 2 P / 0 M.** Recommend the listing owner confirm North York Central's postal code against official branch information before making any corrections. The two missing City phone fields are information gaps in these specific pages, not a claim the phone numbers do not exist or a demand that the directory publish them. No action taken.

## Evidence register

Each URL accessed via indexed web text retrieval (including a direct open of the indexed page) on 2026-12-18; crawl ages vary, so this is not a guarantee of real-time changes. Data transcribed as above, phone punctuation normalized.

- A1: https://tpl.ca/locations/CL/?Entt=RDMLIB01&R=LIB01 — branch and address/phone, retrieved lines 187, 224–236 (crawl 2 days ago).
- B1: https://secure.toronto.ca/ECPortal/location.jsp?lid=5c16dfb2-e1d8-43df-9631-2f1f0ee750da — location lines 11–20 (crawl today).
- A2: https://tpl.ca/locations/ab/ — title / address/phone lines 234–247 (crawl today).
- B2: https://secure.toronto.ca/ECPortal/location.jsp?lid=6644ca59-26b6-4640-9ab0-929cd100334c — lines 13–28 (crawl 5 months ago).
- A3: https://tpl.ca/locations/PK/ — title 187 and address/phone 234–247 (crawl today).
- B3: https://secure.toronto.ca/ECPortal/location.jsp?lid=9de6fac4-1221-44c4-887d-eb0a7d66f891 — lines 11–23 (crawl 4 months ago).
- A4: https://tpl.ca/locations/DM/?Entt=RDMLIB09&R=LIB09 — branch name and address/phone lines 224–237 (crawl yesterday).
- B4: https://secure.toronto.ca/ECPortal/location.jsp?lid=24efb861-669e-484a-993a-37fc03cc399e — lines 13–28 (crawl 1.4 years ago).
- A5: https://tpl.ca/locations/DO/ — title 187 and address/phone 234–247 (crawl today).
- B5: https://secure.toronto.ca/ECPortal/location.jsp?lid=71d4157b-fc93-4d1a-8146-9908c7f7c77e — lines 13–24 (crawl 7 months ago).

## One simulated factual correction round (not a real client request)

Simulated objection: "Does another public directory corroborate the North York postal code?" Rechecked the 211 Central agency page (https://211central.ca/durham-region-agency-detail-page/?id=69800479, source's own last-updated date 2026-10-07, accessed 2026-12-18), lines 95–109: office phone 416-395-5535 and postal code M2N 5N9. This corroborates the TPL value, but the City listing still differs; D remains D. The table's P status for North York phone remains P specifically for the original A-versus-B comparison. Added this source-linked clarification only; no extra listing/field, no external correction, no individual contact information recorded. Baseline remains intact.

## Wall-time receipt / limits

Workspace UTC clock checkpoints (Toronto EST = UTC−5):
- 16:03:17Z: start. Scope selection, directory discovery, retrieval, branch/date review and resolving inaccessible lowercase Parkdale URL performed together until 16:04:02Z (45 s combined; not separately timed).
- 16:04:02Z–16:04:36Z: compare/normalize fields and prepare report (34 s).
- 16:04:36Z–16:04:43Z: same-author review (7 s), programmatically counted 25 rows, 5 each/5 groups, 22/1/2/0 statuses and 10 primary evidence URLs.
- 16:04:43Z–16:04:47Z: recheck previously discovered third source for simulated correction (4 s). Writing correction and receipt included in final elapsed below.
- Individual scope/retrieval, assessment/report times not isolated. Search/crawl caches and tool execution are included in elapsed; individual web call returned in under 2 s each, not representative of manual human labour.
- Owner active minutes = 0; acquisition/outreach/client communication, tax/payment/account verification, actual correction approval, independent auditor pass and post-delivery follow-up not performed and not timed. No inference of their time or zero future cost. No human end-to-end transaction measurement. Existing pilot maximum 60 minutes total and 15 Owner minutes remain unproven for real customers; no price change or recurring offer justified by this dry-run.

## A1/A2/A3 self-review (not independent QA)

- A1: 10 paired source pages and one supplemental corroborating page; data line references; row count checked by script. Historical indexed crawl age shown. No current field guaranteed; record values observed only.
- A2: no "incorrect listing" claim, normalized harmless variations; discrepancy remains after corroboration; no phone number invented for missing fields. Shared upstream source cannot be excluded.
- A3: actual scoped demonstration complete, zero incremental spend and zero Owner minutes. Time evidence applies only to this automated dry run with accessible cached sources; acquisition/terms/support/customer acceptance unmeasured. CAD35 hypothetical wedge only; no invoice/contact/customer/revenue.

Decision: GREEN scoped dry-run / YELLOW economic hypothesis / PURPLE outreach and paid job gates. No simulated market validation.

Final receipt written 2026-12-18T16:05:12+00:00 UTC; elapsed from recorded start 116 seconds (1.93 minutes), including simulated correction/report finalization. Start has 1 s clock granularity.
