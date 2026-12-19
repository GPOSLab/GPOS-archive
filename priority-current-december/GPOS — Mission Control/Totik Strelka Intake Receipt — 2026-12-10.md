# Totik / Pison eu — Intake Inspection Receipt: GPOS vs Strelka evidence packet

## Verdict

- **Intake hashes: PASS 10/10.**
- **Packet custody: PASS** — working copy hash matches the uploaded original.
- **Scope: RETROSPECTIVE AUDIT ONLY, subject to Owner approval. Strict blind re-check: HOLD.**
- **Assessment files: NOT YET OPENED.** Only `READ_FIRST_INTAKE_LIMITS.md` and `MANIFEST_SHA256.json` were read in this step, as instructed.
- Date: 2026-12-10 (packet received 22:31 EST)
- Inspector: Pison eu facet (Totik home auditor), custody check by Kyzya/Totik
- Examiner audit: Lee Marvin facet to audit this receipt before the examination proceeds (per examiner-exchange rule: Pison eu audits the examiner; a verdict survives only if it survives challenge)

## 1. Packet received

- Original (untouched): `~/workspace/user/files/Totik_Five_Cards_Examination_Evidence_CANDIDATE_2026-12-10_1__0_p11b.zip`
- Size: 61,831 bytes
- SHA-256: `8a3d25e6a09382e126cbbc3d87cebe08784f6770802b9caf23a596e5fac655c6`
- Working copy: `workspace/research/totik-lab/strelka-experiment/intake-2026-12-10/packet.zip` — SHA-256 identical to the original. All work is on the copy; the original was not modified.
- Files inside: 11 entries (10 manifest files + manifest itself).

## 2. Hash verification (manifest `MANIFEST_SHA256.json`)

All 10 files PASS against the manifest:

| File | SHA-256 (first 12) | Result |
|---|---|---|
| `130_cells_DERIVED.csv` | `6107eb253bb1` | PASS |
| `Independent-Public-Directory-Review-2026-12-10.md` | `3e6d779492ca` | PASS |
| `READ_FIRST_INTAKE_LIMITS.md` | `0d6965b9057d` | PASS |
| `RWOB_Five_Cards_Field_Evidence_2026-12-10.csv` | `cc12d4b5187c` | PASS |
| `RWOB_Five_Cards_Source_Register_2026-12-10.csv` | `eab7289989e6` | PASS |
| `TASK_CRITERIA_RETAINED_TEXT.md` | `5f4af8fb79de` | PASS |
| `replay/results/fine_documentary_return.json` | `9b48c2569563` | PASS |
| `replay/results/fine_filter_output.csv` | `1391bd7281d3` | PASS |
| `replay/results/summary.json` | `7b67ea8ab115` | PASS |
| `replay/settings.json` | `1f43c37bb6f3` | PASS |

Note: the manifest is JSON (filename → hash), not `sha256sum` text format, so verification was done by direct comparison in Python, not `sha256sum -c`. The result is the same: 10/10 match. The manifest authenticates the retained documents in the packet. It does **not** authenticate the original public pages — see limitation L2 below.

## 3. Intake limitations — as stated in the packet, accepted as stated

Read verbatim from `READ_FIRST_INTAKE_LIMITS.md` (SHA-256 `0d6965b9…`). Totik did not re-word them; the summary below is a faithful condensation, and the file itself is the authority if they disagree.

- **L1 — Task / prompts (E1):** retained criterion text is provided; full original GPOS task instructions, Strelka's actual received prompt bytes, internal organisational instructions, and independent session telemetry are unavailable / not included. Same wording in the retained GPOS review and the independent request is **not** proof of an identical delivered prompt. Strelka reports no prior answers seen. Independent identity / configuration not attested.
- **L2 — Sources (E2):** five identities and URLs are in the criteria and evidence register, with observation dates and source-date caveats in the originals. Exact raw page snapshots and per-page hashes for both sides are **not available**. Evidence summaries are **not** snapshots. No claim of identical source version, network, or time. Access differences and crawl limitations appear in Strelka's report and GPOS notes.
- **L3 — Assessments (E3):** GPOS field register includes original, later, candidate, and strict labels; Strelka's original report is byte-preserved. The derived 130-cell table copies GPOS candidate and Strelka heading labels, no verdicts changed. All unadjudicated. GPOS selected the first five full directory entries excluding featured; order can vary. No exact per-cell timestamps or independent session telemetry.
- **L4 — Filtration (E4):** exact reconstructed candidate fine output and documentary replay are provided. 36 HUMAN_REVIEW flags, 4 SCOPE_SENSITIVE flags among 29 documentary support rows; release false for all 65. These are flags **in a replay of prior recorded judgments, not proof of original native automated detection** or a contemporaneous per-item operator/time log. Reasons are in register notes; no invented attribution. Strelka's qualifications are preserved in her original report. Original native complete filtration logs are unavailable. Replay files were extracted verbatim from a reconstructed archive whose 31-entry manifest was verified before extraction. No code/binary or unrelated specimens included.
- **L5 — What GPOS / Strelka actually were (E5):** GPOS public research was human-directed model-assisted web research plus later manual evidence review. The reconstructed receiver processed synthetic cases and replayed recorded judgments (coarse admission, medium source/scope, fine alternative retention); settings and summary included. **No autonomous semantic review or independent system qualification is claimed.** A prior native structural audit reported zero changes/issues on 65×7 cells; that is **not** semantic validation. Strelka reported public searches, page opens, masking, and rate limits. Exact model, tier, internal instructions, tool permissions, time/cost are not verified. No human final adjudication. First exploratory comparison, no commitment to a future series.
- **L6 — Confidentiality:** Owner review required before sharing. Retained source documents contain public professional names/contact details relevant to the directory, not authorised for general onward disclosure. No private chat, credentials, patient/client records, or unrelated GPOS internals intentionally included. If public professional details are also out of scope under Owner policy, STOP and request a separately redacted derivative; do not silently rewrite originals. Read-only; no public searches, transfers to other services, contact, forms, edits, or publication without specific Owner authorisation. No automatic rule changes. Flag accidental sensitive material without reproducing it.
- **L7 — Scope as offered by the packet:** a retrospective evidence/filtration audit can assess documentary consistency and documented uncertainty. Strict blind re-check of original source versions remains HOLD. Totik may accept a limited audit only with Owner approval, or retain full HOLD; no invented ground truth, no claim to causal architecture advantage. Future blind review needs separately delivered matched frozen source snapshots **before** any answer-file exposure. 65 paired criterion instances (130 reviewer judgments), **not** 130 independent specimens. Do not grade a missing original hold log as a verified HOLD. Preserve disagreements without collapsing scope and confidence.

## 4. What this means for the eight questions

Under a retrospective audit (if approved), Totik can answer, with evidence quoted from the packet:

- Which disagreements are visible in the retained records, and how each is classified (miss / HOLD / over-caution / premature confirmation / source-version / interpretation / criterion defect) — **as documentary consistency, not as ground truth about the live listings**, because L2 means the live sources cannot be re-checked from frozen snapshots.
- Which GPOS holds are documented in the replay (36 HUMAN_REVIEW, 4 SCOPE_SENSITIVE, release false for all 65) vs which would require an original native log that does not exist (L4) — a missing log is **not** a verified HOLD.
- Whether the filtration was excessively cautious **within the replay's own rules**, and where confirmations in the retained records lack supporting evidence in the retained records.
- Whether the experiment design was fair **as documented** (same retained criteria wording, independence as reported, selection as documented) — with the explicit caveat that identical delivered prompts, identical source versions, and Strelka's configuration are all unverified (L1, L2, L5).

Totik **cannot**, from this packet, answer as established fact:

- Which side was right about the live public pages (no frozen snapshots — L2).
- What causal advantage the GPOS architecture demonstrated (no verified Strelka baseline, no time/cost, human-directed GPOS research, reconstructed — not native — filtration, n = 5 listings — L1, L4, L5).
- Whether a hold was a genuine native automated detection (no original native log — L4).
- Any general claim about "standard AI" from one assistant on five listings (L5).

Any report that presented those as established would be a beautiful but unsupported GREEN. Totik will not write it.

## 5. Defects / gaps found at intake

Numbered per the Independent Inspection Receipt skill. None is a hash failure; all are evidence-scope gaps, recorded so the examination does not silently fill them.

- **D-I1 — No frozen source snapshots (L2).** Blocks strict blind re-check. Consequence: blind reproduction stays HOLD; retrospective audit is the maximum scope.
- **D-I2 — No original native filtration log (L4).** Blocks any verdict that a hold was natively detected in real time. Consequence: holds are graded only as "documented in replay" vs "undocumented", never as "verified native HOLD".
- **D-I3 — No delivered-prompt bytes / telemetry for either side (L1).** Blocks a "same task" verdict stronger than "same retained wording". Consequence: fairness verdict is capped at "as documented".
- **D-I4 — Strelka configuration unattested (L1, L5).** Blocks any causal "GPOS architecture vs standard AI" claim. Consequence: value is reported as observed differences on these 65 paired instances, with the baseline labelled unverified.
- **D-I5 — No human adjudication (L5).** Blocks final "who was right" verdicts. Consequence: Totik's output is a dossier for adjudication, with per-cell classifications and quoted evidence, not a final truth table.
- **D-I6 — Derived table is a copy, not an original (L3).** The 130-cell table copies labels; it must be checked cell-by-cell against the two originals before any count is trusted. Consequence: the examination's first step (if approved) is a derivation audit of the 130-cell table against the GPOS register and Strelka's report.

## 6. Scope decision requested from the Owner

Totik asks the Owner to choose one:

- **A — Approve the limited retrospective audit** under L1–L7 and D-I1…D-I6: documentary consistency + documented uncertainty only, no blind re-check, no ground-truth claims, no causal architecture advantage, dossier for human adjudication. Assessment files are opened only after this approval.
- **B — Retain full HOLD** until a stronger packet arrives (matched frozen source snapshots delivered before any answer-file exposure, original native filtration log, delivered-prompt bytes, attested Strelka configuration).

Either answer is acceptable to Totik. A legitimate incomplete verdict beats a beautiful unsupported GREEN.

## 7. Confidentiality / read-only — reaffirmed

Owner condition 2026-12-10 22:25 EST stands: strictly confidential, read-only, public information + provided materials only, no exposure of personal/confidential/client/internal data, no publication/forwarding/transfer to external services, no contact, no modification of originals, accidental sensitive material flagged without reproduction, methodology/system performance examined — not people or organisations. All corrections remain recommendations until explicitly approved by the appropriate human authority. This receipt contains no assessment content, no names, no contact details, and no source content beyond file names and hashes.
