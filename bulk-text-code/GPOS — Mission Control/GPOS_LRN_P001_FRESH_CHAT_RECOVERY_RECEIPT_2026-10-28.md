# GPOS-LRN-P001 — Fresh-chat recovery receipt

**Date:** 2026-10-28 (Toronto)  
**Type:** Additive verification receipt only; not a release, lesson approval, new runtime integration, or replacement of earlier manifest.  
**Source home:** GPOS Library `/GPOS/School Learning Inbox/` and the two original Library source records.  
**Pilot authority:** bounded Owner-approved pilot; permanent School/Learning integration remains gated.

## Fresh-chat work performed

A *different* GPOS Mission Control conversation explicitly searched the Library using the stable `GPOS-LRN-P001` ID, read the original manifest and handoff, listed the School Learning Inbox, retrieved the two derivative PDFs and current manifest, and recovered both original source PDFs from their exact Library identities. Raw files were materialized in a disposable container and independently verified against the original manifest.

| Artifact | Pages | Expected / observed SHA-256 | Result |
|---|---:|---|---|
| `Lesson_1A_Materials_and_Processes_99_9_GREEN_A4.pdf` | 13 | `23e093236b476a3753579c94bb0339db5020609cec9e2cd615a008fa4ce6d3eb` | PASS |
| `Grade_7_Decimals_Practice_1.pdf` | 1 | `ced5d3a2e93cb376606d3abc8a90076584481f9fd73795545c4fcbed8296b3fd` | PASS |
| `Grade_7_Decimals_Practice_1_REV01_Student_Copy.pdf` | 2 | `7d330898f9e40b0444bdc3052bc0583bc6a49412feaeade20d27ddd67d432828` | PASS |
| `Grade_7_Decimals_Practice_1_REV01_Teacher_Answer_Key.pdf` | 1 | `900056a15714dfac8f5adee0fc10317680d490201576f3415cbb7ed6c2cf648e` | PASS |

### Current independent checks
- Library exact folder listing: four pilot files present (student copy, answer key, manifest and original handoff): **PASS**.
- Separate fresh-chat indexed ID/name retrieval and raw-file materialization: **PASS within explicit Library retrieval scope**.
- Four PDF SHA-256 comparisons to previous manifest: **4/4 PASS**.
- Four PDF page counts to previous manifest: **4/4 PASS**.
- Grade 7 original page versus revised page 1 rendered at 1.5x: same dimensions and identical raster pixels: **PASS**.
- Student supplementary page (page 2) and teacher key (page 1) extracted and rendered; visible content inspected: **PASS for opening/readability**, not an Owner teaching-quality acceptance.
- Decimal math independently recomputed with Python `Decimal`: **4/4 PASS**: $863.65; 503.65 kg; $15.20; 2.94 m².
- NDT 13-page file: page 12 quiz and page 13 key present: **PASS**.

### Previously recorded pilot checks (not newly rerun)
- Original-file preservation and hash stability: PASS in original 2026-10-28 receipt.
- Local PDF parsing/rendering and calculation checks: PASS in original receipt.
- Same-session Library roundtrip for student PDF, key PDF and pre-update manifest: PASS in original receipt.
- Library upload of four pilot files: PASS in original receipt; independently observed through fresh list here.

### Earlier runtime evidence, **separate** from P001
Oct 21 v0.5 real isolated lab: original Learning Runtime regression 44/44 PASS; original Chat Catcher 8/8 PASS; seven earlier expedition intakes; duplicate replay, tamper rejection, trivial `Go` rejection, 4/4 mission-brief retrieval and SQLite integrity check PASS. These were **not re-executed as part of P001**.

## Still HOLD / not proven
- **PURPLE — Owner/teacher review and acceptance of educational quality:** HOLD.
- **PURPLE — Permanent routine, Core rule, promotion or integration:** HOLD; bounded pilot alone does not authorize it.
- **ORANGE — Automatic cross-chat handoff/always-on learning:** NOT PROVEN. This chat proved *explicit* fresh-chat Library retrieval, not ambient signalling or automation.
- **YELLOW — Learning Runtime v0.5 P001 execution:** NOT TESTED in this pilot; earlier runtime regression does not transfer automatically.
- **YELLOW — NDT course-qualification claims:** NOT independently reverified by this pilot.
- **YELLOW — Attribution of original classroom worksheet to Owner's spouse:** UNKNOWN / NOT VERIFIED.
- **PURPLE — Promotion of any of the seven earlier Learning Runtime lessons:** no approvals; `PENDING` retained.
- **YELLOW — Actual printing/classroom use and teacher usability acceptance:** NOT TESTED in this recovery.

## Exact continuity change
The original P001 manifest's `cross_chat_retrieval: NOT TESTED` remains an accurate *historical snapshot* of the originating conversation. This **new evidence now qualifies the narrow explicit fresh-chat retrieval gate as PASS**. Do not rewrite or overwrite either original manifest or receipt; associate this addendum with them. Full background/automatic continuity remains unproven.

**Marusya:** retain source versions, exact hashes, additive revision relationship, unresolved approvals and next action. **Jerry:** do not merge `Learning Runtime` with `School` or equate Library retrieval with automatic learning. **Bone watch:** source preservation + additive worksheet + independent answer key + explicit cross-chat retrieval is a reusable candidate, **not** a promoted Bone or XP.

**Next gate:** Owner/teacher inspect revised Student Copy and separate Answer Key and explicitly approve, reject or request a revision. Do not deploy an always-on School/Learning integration under this receipt.
