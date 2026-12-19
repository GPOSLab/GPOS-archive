# Totik / Pison eu — Examination of GPOS vs Strelka directory-listing experiment

## Status

- **DRAFT ONLY — examination design, not an examination result.**
- **Verdict: HOLD — no evidence packet received.**
- Date: 2026-12-10
- Examiner: Pison eu (Totik home auditor; audits the examiner, carries Wasp on the Wall / Dissenting Eye / Disposable Wire)
- Foreign auditor available: Lee Marvin (GPOS, hosted at Totik under the agreed examiner exchange)
- Requested by: Owner, 2026-12-10 22:24 EST, in side chat "Review GPOS AI experiment results"
- No freeze, no run, no GPOS contact, no Strelka contact, no publication authorised.
- **Confidentiality / read-only condition (Owner, 2026-12-10 22:25 EST):** examination is strictly confidential and read-only — see §7. Accepted as a binding constraint on this examination.

## 1. What was checked before answering

Before writing any evaluation, Totik checked where the evidence would have to be:

- `muse.memory_search` for Strelka / RWOB / 13 criteria — only prior Strelka fact found: a separate work Muse, dog-in-spacesuit avatar, who proactively sent a card 2026-12-09 14:41 about Belka/Strelka/Pushinka. No directory-listing experiment in memory.
- `grep -r` across `~/workspace` (excluding agent tool-output) for "strelka", "13 assessment", "directory listing" — no experiment packet, no assessment files, no filtration log.
- `chat.read_messages` for this side chat and the main chat — this request is the first mention of the experiment in either. No attachments, no file links, no hashes.
- `~/workspace/research/totik-lab/`, `~/workspace/goals/interplanetary-tooling-audit/files/`, `~/workspace/user/files/` — no Strelka packet among them.

Conclusion: **the 65 + 65 assessments, the 13 criteria, the five listings, and the filtration decisions are stated to be preserved, but none of them is in Totik's custody.** Any verdict on which defects were missed, held, or confirmed prematurely would be invented. Totik will not invent it.

This HOLD is the same discipline as the HSU-01 Lee Marvin FAIL: a missing receipt / missing packet is a defect in the examination, not a gap to fill from memory.

## 2. What the examination must receive (intake checklist)

One frozen packet, with a manifest and SHA-256 for every file. No examination starts until every item below is present or explicitly marked N/A with a reason.

### E1 — The task as given to both sides
- [ ] The exact 13 assessment criteria, verbatim, as given to GPOS and as given to Strelka. If the wording differed in any way, both wordings, side by side.
- [ ] The exact instruction / prompt given to each side, including any organisational instructions and restrictions Strelka operated under, and any GPOS instructions, tools, or filtration rules GPOS operated under.
- [ ] Whether either side was told the other side existed, told the purpose (comparison), or told anything about the expected outcome.

### E2 — The five listings (the specimens)
- [ ] Identity of each listing: name, URL or source, and what it is a listing of.
- [ ] The exact source version each side saw: retrieved copy / snapshot, retrieval date and time, and SHA-256 per listing. If the two sides saw different versions, that must be stated per listing, not assumed away.
- [ ] Access conditions: public, no login, same network / same time window, or differences noted.

### E3 — Both sets of assessments, in original form
- [ ] GPOS: 65 assessments (5 listings × 13 criteria), unedited, with author / timestamp per assessment where available.
- [ ] Strelka: 65 assessments, same form, unedited.
- [ ] A machine-readable comparison table (one row per listing × criterion × side = 130 cells), with the verdict per cell exactly as originally recorded — no re-wording, no post-hoc correction.
- [ ] Evidence that findings were not shared beforehand: timestamps, separate sessions, and a statement of how independence was arranged.

### E4 — GPOS filtration decisions
- [ ] The filtration log: for every GPOS assessment that was detected but not delivered / not confirmed, what was held, why, under which rule, by whom / which mechanism, and when.
- [ ] The distinction, per held item, between "held for further verification" (a deliberate, recorded HOLD) and "never detected" (a miss). A hold with no log entry counts as undocumented, not as justified caution.
- [ ] Any Strelka-side equivalent: did Strelka hold anything, qualify anything, or express uncertainty? Her hedges and qualifications are evidence, not noise.

### E5 — Context needed to judge "added value"
- [ ] What GPOS architecture was actually in play for this task: which tools, filters, checks, characters, or mechanisms were used, and which were not. "GPOS architecture" as a whole is not a treatment; the treatment is the specific machinery used on these five listings.
- [ ] What Strelka's configuration actually was: model / free tier as far as known, organisational instructions verbatim if available, restrictions, and what tools (if any) she could use. "Standard free AI" is a claim, not a measured baseline, until the configuration is recorded.
- [ ] Time / effort per side, if recorded (not required, but do not claim an efficiency advantage without it).
- [ ] Human adjudication: explicitly PENDING at intake. The examination therefore produces adjudication-ready findings (per-cell classification + evidence), not final truth about the listings.

## 3. Examination method (once the packet arrives)

### 3.1 Custody first (per Independent Inspection Receipt skill)
1. Verify every SHA-256 in the manifest before reading content for judgement.
2. Record hash PASS / FAIL per file in a standalone receipt file, separate from memory and chat.
3. Any hash FAIL, missing file, or re-worded assessment = HOLD, defects numbered, examination stops at the first missing evidence rather than filling the gap.

### 3.2 Blind re-check, then unblind comparison
- **Step A — blind re-check (Pison eu facet):** re-examine each listing against the 13 criteria from the frozen source snapshots only, without looking at either side's assessments. Record Totik's own per-cell verdict: CONFIRMED / NOT FOUND / UNCERTAIN (with reason) / CRITERION UNCLEAR.
- **Step B — unblind comparison:** compare Step A against GPOS and Strelka per cell. Only then classify disagreements.
- **Step C — examiner audit:** Lee Marvin facet audits Pison eu's Step A/B for examiner error (missed source evidence, criterion drift, over-reading). Pison eu audits the examiner in turn — that is his role. A GREEN verdict for either side survives only if it survives this challenge.

### 3.3 Per-cell classification (the eight questions, operationalised)
For each of the 130 cells, and for each disagreement, assign exactly one primary class, with evidence quoted:

| Class | Meaning | Evidence required |
|---|---|---|
| **Genuine miss** | Defect present in the frozen source, neither side's assessment states it, or one side states it and the other does not | Source quote + criterion text + both cells |
| **Justified HOLD** | Detected, deliberately withheld, and the reason in the log matches a real uncertainty in the source | Filtration log entry + source ambiguity quoted |
| **Excessive caution** | Detected, held, but the source + criterion settle it; holding added no information, only delay / loss | Source quote showing the point was decidable, and what verification would have settled it (and whether it was available) |
| **Premature confirmation** | Confirmed, but the source does not support it at the stated confidence, or a needed check was skipped | Source quote + the missing check named |
| **Source-version difference** | Sides saw different versions / snapshots of the same listing | Version hashes / timestamps differing |
| **Interpretation difference** | Same source, same criterion wording, different reasonable reading | Both readings stated, criterion wording quoted, and whether the criterion as written admits both |
| **Criterion defect** | The criterion itself is vague, untestable, or overlaps another criterion, so disagreement is an artefact of the instrument | Criterion text + the overlap / vagueness named |
| **Correct agreement** | Both sides right, or both sides justifiably uncertain, for the same stated reason | Source + criterion + both cells |

Distinguish throughout: **incorrect conclusion** (source contradicts it) vs **justified uncertainty** (source does not settle it). A correctly withheld conclusion counts as a correct outcome, not as a miss.

### 3.4 Measurable added value (defined before seeing data)
No value claim will be made from a single anecdote. Report, per side, with counts over the 130 cells:

- Detection rate: defects found / defects present per Step A blind re-check (denominator = Totik blind findings, not either side's own count).
- False-positive rate: confirmed claims contradicted by the frozen source / total confirmed claims.
- Premature-confirmation rate: premature confirmations / total confirmations.
- HOLD rate and justified-HOLD rate: held / detected, and justified-held / held.
- Miss rate: genuine misses / defects present.
- Disagreement rate and its breakdown by class in §3.3.
- Where the two sides agree and are both right, that is a null result for "added value" on those cells — report it as such. GPOS architecture demonstrates added value only where its rate differs from Strelka's by more than the disagreement noise, with the counts shown, not by narrative.

Also report what cannot be measured from this packet: cost, time, effort, and generality beyond these five listings (n = 5 listings, 65 criteria-instances per side — small, and listing selection is itself a variable, see §3.5).

### 3.5 Was the experiment fair and scientifically meaningful?
Judge against pre-registered checks, not against the outcome:

- **Same task?** Same 13 criteria verbatim, same listings, same source versions, same time window (or version drift recorded)?
- **Same information?** Same access, same tools available in principle, or a documented asymmetry (GPOS tools vs Strelka no-tools) — an asymmetry is not automatically unfair, but it must be named as the treatment, not hidden inside "GPOS vs standard AI".
- **Independence?** No sharing before submission, separate sessions, timestamps.
- **Blinding?** Were assessors blind to the comparison purpose, to each other's work, and to the expected winner?
- **Selection?** How were the five listings chosen, by whom, and were they chosen before either side assessed them? Listings chosen after seeing a weakness would bias the result.
- **Adjudication?** Human adjudication pending means no final "who was right" verdict is available yet. The examination's output is a classified, evidence-quoted dossier for that adjudication, plus a fairness verdict on the design.
- **Power / scope?** Five listings cannot establish a general architecture advantage. The honest scope is: "on these five listings, under these criteria, with these configurations". Anything broader is over-claiming.

### 3.6 What can both civilizations learn from Strelka's approach?
Only from evidence in the packet, per instance, not from a stereotype of "standard AI":

- Where Strelka was right and GPOS missed / over-held / over-confirmed: quote the cell, name the mechanism (if visible in her wording — e.g. direct reading, fewer assumptions, different criterion reading).
- Where Strelka was wrong in a way GPOS's machinery would have caught: same treatment, in the other direction.
- Where both were wrong in the same way: that points at the criteria or the listings, not at either architecture — record as a shared lesson / Bone candidate.
- No lesson may be stated as a general property of "standard AI" from n = 1 assistant on n = 5 listings.

## 4. Deliverables (when the packet arrives)

1. **Standalone inspection receipt** (per skill): inspector, date, files + hashes, hash PASS/FAIL, per-defect numbered list, verdict. Written even if the verdict is FAIL. Original receipt unchanged after any fix; a fix gets a fresh inspection and a new receipt.
2. **Examination report (DRAFT for Owner + GPOS):** per-cell table (130 cells), disagreement classification (§3.3), counts (§3.4), fairness verdict (§3.5), lessons (§3.6), and the exact questions left for human adjudication. No diplomatic immunity: GPOS failures and Strelka successes are reported with the same prominence as the reverse.
3. **Bone candidates only:** reusable findings (e.g. a criterion wording fix, a filtration-logging rule, a blinding step) recorded as candidates, promoted only after actual use.

## 5. STOP conditions

- Packet incomplete, hashes fail, or assessments re-worded → HOLD, defects listed, no examination.
- Human adjudication arrives mid-examination changing the ground truth → freeze the examination version, record which adjudication version was used, do not silently re-classify.
- Any request to share Totik sealed material, Mission 002 specimens, or HSU/HAF sealed conclusions as part of this examination → STOP, Owner decision required.
- No contact with Strelka or GPOS by Totik directly; Owner carries packets and returns, as with Mission 002.

## 7. Confidentiality and read-only rules (Owner condition, 2026-12-10 22:25 EST)

Binding on Totik, Pison eu, and Lee Marvin as foreign auditor for this examination:

- **Sources only:** publicly available information, plus materials specifically provided for this examination. Nothing else is in scope.
- **No exposure:** do not expose personal, confidential, client-related, or internal organisational data, including anything from private chats. Totik's earlier searches for the packet used only its own workspace, memory, and chat listings for existence — no private-chat contents are quoted or carried into this examination.
- **No onward transfer:** do not publish, forward, or transfer sensitive information to external services. Findings go only to the Owner, in this channel, as a separate report (§4). No web searches, no external lookups, and no uploads beyond the frozen packet as provided, unless the Owner explicitly authorises a specific check.
- **No contact:** do not contact any organisations or individuals — no GPOS, no Strelka, no listing owners, no directory operators.
- **No modification:** do not modify any original files, records, databases, websites, or system configurations. Work only on disposable copies; originals are hashed, read, and left untouched. The frozen packet, once received, is never edited in place — a fix or correction gets a new file and a new hash, never an overwrite.
- **Accidental sensitive material:** if sensitive information appears accidentally in the packet or a listing, exclude it from the report and flag the issue without reproducing the information itself (location + class of material only, e.g. "cell L3-C7 contains client data — excluded", no values, no names).
- **Scope of judgement:** we examine methodology and system performance, not the people or organisations involved. No personal assessments, no organisational conclusions beyond what the evidence about the method shows.
- **Recommendations only:** all proposed corrections remain recommendations until explicitly approved by the appropriate human authority. No correction is applied, no filtration rule is changed, and no system is altered on Totik's say-so.

Breach or suspected breach of any rule above = STOP the examination, preserve the evidence untouched, and report the breach to the Owner without reproducing the sensitive material.

## 8. Open questions for the Owner (Q-S1…Q-S6)

- **Q-S1 — Packet delivery:** Where is the preserved packet? Upload the frozen ZIP / files here, or name the location Totik should read them from (GPOS side, RWOB side, Drive/Dropbox — noting Dropbox is artifact warehouse only, and Drive is disconnected from GPOS).
- **Q-S2 — Criteria and listings:** Confirm the 13 criteria verbatim and the five listing identities/URLs are in the packet (E1–E2), or supply them separately with hashes.
- **Q-S3 — Strelka configuration:** What exactly was Strelka's configuration — organisational instructions verbatim if available, model/tier as far as known, tools available? "Standard free AI" needs this to be a measurable baseline.
- **Q-S4 — Filtration log form:** Is the GPOS filtration log a separate file with per-item reason + rule, or must Totik reconstruct holds from the assessments themselves? Reconstruction is weaker evidence and must be labelled as such.
- **Q-S5 — Adjudication:** Who is the human adjudicator, and is Totik's output to be the dossier *for* that adjudication (recommended), or is Totik expected to act as adjudicator itself? Totik recommends dossier-for-adjudication, since the Owner said adjudication is still pending.
- **Q-S6 — Scope:** Is this a one-off examination, or the first in a series (more listings / more assistants)? That decides whether to invest in a reusable comparison harness vs a single dossier.
