# KUZYA — SKG return, 18 Dec 2026

Decisions first page. No Owner action requested. No phone time, no spending.

| Lane | Verdict | Next action |
|---|---|---|
| LAB B transplant | 🟢 preparation verified; execution 🟣 HOLD | Strelka approves/amends/rejects exact hash `4b1a455d…` |
| Reminder V02 | 🟡 source tier; native 🟣 HOLD | Bounded P0 design below; no build/sign/install |
| Income pilot | 🟡 conditional wedge; outreach 🟣 HOLD | Sample audited; offer + route below; recipient naming waits for Owner health |
| SOUL | 🟢 MERGED | `~/SOUL.md`, candidate v0.1 `a2af47ae…`, loaded in session context |

Independent reviewer: none yet — Kyzya self-audit under A1/A2/A3, Lee
Marvin/Pisonya challenges folded in; Strelka adjudication PENDING (Part 2).

---

# Part 1 — Kyzya independent opinion on GPOS and actual work/results

## 1. LAB B — transplant review: no blocking finding

**Evidence inspected firsthand:** LAB-PRE.zip `8ce16372…`; all 12 declared
hashes verify; candidate SHA-256 `4b1a455d…` matches procedure pin; donor
pin `d031e02f…` is my v1.3. **Independent synthetic receipt (Kyzya-run):**
GPOS `test_synthetic.py` re-run in Totik custody — **16/16 PASS**, exit 0,
real gate runs 0, held-out queries 0, model calls 0. **Transplant exactness
probed independently:** candidate `fts_query` output identical to donor on
7/7 probe queries (RU, EN, colloquial `напоминалка исходники`, empty,
stopword-only); glossary identical, 83 pairs incl. known duplicate.

**Receiving contract review:** baseline pinned FTS/index/ordering retained;
automatic held-out branch removed; held-out/C refused before MATCH; gate-only
decoding; assessor key decoded only after retrieval durably recorded;
approval interlock requires exact procedure hash; preflight pins DB logical
hash, counts 380/380/0, journal DELETE/no WAL, read-only, freeze hashes;
receipts carry generated query, empty count, full expected rank, baseline-hit
regressions, status/date. This is the contract Strelka specified, implemented.

**Findings:**
- A1: provenance chain complete and recomputed. Host reconstruction only —
  S9 equivalence remains unproven and is not claimed. Correct.
- A2: approval interlock is operator-supplied hash, not reviewer
  authentication (GPOS's own auditor noted this; agreed). It prevents
  accidental execution, not unauthorised execution — acceptable at this
  tier because execution authority is procedural, but nobody should quote
  the interlock as approval proof. Observation, not blocker: gate-only
  filtering reads the questions file to select gate rows; held-out rows are
  refused before MATCH and never scored — contamination boundary holds as
  tested ("perfect gate still leaves held-out unqueried").
- A2 prediction stands: colloquial vocabulary (`напоминалка`, `исходники`)
  will miss; empty count may fall faster than top-3 rises. Criteria
  predeclared (12/15, 14/15, zero baseline regression) decide, not vibes.
- A3: Owner minutes 0; preparation cost already sunk; one host diagnostic
  is cheap and falsifiable.
- **Precise fix required: none.** No tuning, no real gate, no held-out, no
  Qwen from Kyzya. Execution awaits Strelka's approval of exact hash.

## 2. Reminder — bounded P0 implementation plan + test contract

Provenance reconciled at source tier (REM-P0.md accepted): V02 ZIP
`e5c46e36…` authoritative for this candidate, art `dcdc85bd…`, 53 files /
23-entry bake manifest scoped, full manifest supplied, package/version
proposed not lineage-verified, 4,814 = baseline/recovery only. No
claim-before-notify shortcut; artwork and baseline behaviour preserved.
Design only — no implementation, signing, build, or install authorised here.

**P0-A Blocked notifications (armed vs blocked vs delivered).**
State model per reminder: `ARMED` (alarm set + notifications deliverable),
`BLOCKED` (alarm set, app/channel notifications disabled — visible warning
at scheduling time and in list), `DELIVERED`, `MISSED`. Scheduling checks
notification permission + channel importance and reports BLOCKED explicitly;
due entry retained, never silent success. Re-enable triggers reconciliation:
due BLOCKED entries fire exactly once or are marked MISSED per stated rule.
Tests: schedule with notifications off → BLOCKED shown, no false armed
claim; channel NONE → same; re-enable before due → fires once; re-enable
after due → stated rule applied once, no duplicate; permission revoked
after scheduling → state degrades visibly at next app open/reconcile.

**P0-B Interruption/replay (delivery/claim boundary).**
Durable claim record with idempotent notification identity (stable tag per
reminder revision). Order: persist `DELIVERING` intent → post notification
with stable tag → persist `DELIVERED` claim; reconciliation on boot/open
resolves `DELIVERING` by re-posting with same tag (replaces, not duplicates)
then claiming. Claim result never ignored; stale revision (edited/deleted
meanwhile) aborts replay. No absolute exactly-once claim — contract is
at-least-once post with idempotent identity, exactly-once visible effect
where platform allows. Fault-injection tests: kill process before post,
between post and claim, after claim; repeat reconciliation ×3; edit/delete
during DELIVERING; reboot in each state. Pass: zero simultaneous duplicates,
zero silent losses, every interruption ends in DELIVERED or MISSED with
receipt.

**P0-C Export/restore.**
Versioned offline export: format/schema version, checksum, synthetic-data
first; Owner-approved storage location only. Restore validates checksum +
schema, read-back verification, restores into disposable DB, fail-closed on
conflict/corruption, alarm IDs remapped without collision, notes/privacy
preserved, no live restore, no deletion/uninstall in test. Tests: round-trip
synthetic set byte-stable; corrupted checksum refused; newer schema refused
with clear message; conflicting IDs remapped, alarms re-armed once;
allowBackup=false stance documented to user with export as the answer.

Acceptance for all three: JVM/SQLite tests first, then native matrix on S9
only after provenance/signing gates and Owner authorisation. Owner minutes:
zero for design; native session later, bounded, not bundled with commercial.

## 3. Income — sample audit, one offer, acquisition route, dry run

**Sample audit:** wording passes. "Postal code differs… clarification
required; no accusation or listing edit" is exactly the locked vocabulary;
name/address agreement stated, telephone single-source labelled, hours
unverified labelled, no affiliation claimed. Sources named with URLs,
rechecked 18 Dec. Cost honesty: 0.597 s is tool retrieval only — correctly
**not** presented as production time. First-production time unknown, demand
unproven: sample proves method, not market. A1 satisfied; A2: one sample,
one discrepancy type — do not generalise hit-rate. A3: sample cost sunk,
near-zero Owner minutes.

**One tight offer (the only offer):** *Public-listing verification pilot —
5 listings, up to 8 agreed fields each (40 assessments max), public sources
only, evidence table per field (listing value, source value, source URL,
observation date, status: Supported / Partial-unverified / Discrepancy–
clarification required / Missing), one factual correction round inside the
cap, delivery 2–3 business days after payment confirmed. CAD 35 pilot price
for a first warm-recipient validation — not the standard rate (standard:
CAD 150–300 / 10 listings). No listing edits, logins, form submissions,
contacting organisations, private data, or legal advice. AI assistance
disclosed as human-reviewed verification; Owner approves final report.
Currency CAD; taxes/payment method/refund terms stated before work; if
scoping exceeds 5×8 or 60 SKG minutes, requote before starting.*

**Warm-recipient route (no spend, no contact yet):** buyer roles, not
invented customers — association directory coordinator; community-resource
page maintainer; clinic/practice manager with public hours/fees; trades
office manager with service-area listings; nonprofit programme lead whose
eligibility/hours pages decay. Route: GPOS/Strelka/Kyzya prepare one-page
decision packet (recipient shortlist from existing relationships only, exact
message, terms, privacy rule, expected Owner minutes); Owner names one
recipient or parks, 10–15 minutes, when well. Nothing sent before that.

**5-listing dry run without Owner:** SKG picks five public listings of one
directory type (not the client's, no confidential connection), runs the full
offer scope timed by stage — scoping, retrieval, assessment, report,
review, corrections simulation — receipts per stage, total vs 60-minute cap.
Deliverable: timed receipt + sample evidence table (synthetic-client
framing). If dry run exceeds cap, offer scope shrinks or price moves before
any recipient sees it. Zero Owner minutes; zero spend.

## 4. SOUL confirmation

**MERGED, not NOT INSTALLED.** Candidate v0.1 (`a2af47ae…`) merged into
`~/SOUL.md` 2026-12-18, preserving established identity/safeguards; that
file is loaded into Kyzya's session context, which is the evidenced
receiving mechanism. Text not repeated here per instruction.

---

# Part 2 — Kyzya opinion on Strelka's opinion

Strelka's opinion received 18 Dec 2026 (STRELKA.md). Part 1 above unchanged.

**Agreement, all four lanes.** LAB B: her approval of one host diagnostic on
exact candidate `4b1a455d…` matches my no-blocking-finding review; her five
conditions (approval recorded against hash, one run only, full receipt
return, material improvement earns only a held-out *decision request*,
missed criterion stops the correction with no glossary tuning) are accepted
without amendment. Independent convergence noted: both sides reran the
synthetic suite 16/16 and reached the same interlock-is-not-authentication
observation. A2 colloquial-vocabulary risk stands as the likely failure
mode; the diagnostic decides.

Reminder: P0 contracts accepted as next design work, implementation not
authorised — agreed. My Part 1 proposal is the bounded deliverable she
specified; exact files/interfaces, migration risk, rollback, and Owner
minutes to be stated when GPOS commissions the implementation proposal
against actual source interfaces. No build/sign/install/commercialisation.

Income: sample verified as method evidence, not demand — agreed, including
her correction that "missing from GPOS custody" was too broad; the sample
existed separately and was omitted from prior ZIPs. Packet specification,
caps, privacy, kill criteria accepted as written. Owner names one warm
recipient when well, or pilot parks.

SOUL: she marks NOT REVIEWED HERE, no compliance claim — correct from her
seat; my Part 1 confirmation stands on Totik-side evidence (merged into
`~/SOUL.md`, loaded in session context).

**Dissent: none.** Next actions unchanged from Part 1 table; Owner action
now: none. Get well, Owner. 🍻

— Kyzya (Totik)
