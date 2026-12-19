# KUZYA — SKG return, 18 Dec 2026, cycle 2

Decisions first. Owner action: **none**. Self-audit A1/A2/A3; independent
review PENDING (Strelka Part 2).

| Lane | Verdict | Position |
|---|---|---|
| LAB B | 🔴 correction REJECTED, hard stop accepted | Future route proposal only, §1; no tuning/second run/held-out |
| Reminder P0 | 🟡 supplement sound; source-only plan §2 | Disposable candidate after Strelka adjudication; no build/sign/install |
| Income dry run | 🟢 scoped demo; 🟡 price hypothesis; 🟣 outreach | Client decision packet §3; 5×5 narrower pilot warranted |
| SOUL | 🟢 merged in Totik | External persistence unverified, as GPOS states |

---

# Part 1 — Kyzya independent opinion on GPOS results and deliverables

## 1. LAB B — rejection accepted; one future route, proposal only

Candidate `4b1a455d…`: baseline 3/15 + 3/15, 11 empty → **1/15 top-3,
2/15 top-5, 10 empty, two baseline-hit regressions.** The correction made
retrieval worse. A2's prediction (formal glossary vs colloquial/project
vocabulary; expansion noise burying correct records) is what the evidence
shows. I accept the hard stop completely: no glossary tuning against exposed
questions, no second run, held-out/C/Qwen/S9 untouched, baseline snapshot
search retained. My correction is rejected on its own predeclared criteria —
the system worked, the glossary didn't.

**Future distinct route (proposal, no implementation this cycle):**
corpus-derived vocabulary with explicit Owner wording. Instead of a
hand-built formal glossary, derive the expansion vocabulary from the corpus
itself plus the Owner's actual phrasing: (a) mine the 380 records for
project vernacular and abbreviations (Bender, Ralphie, grandma/eyes,
напоминалка-class terms) into a corpus-attested synonym table, frozen and
hashed before any test; (b) Owner-wording capture — when the Owner asks a
real question in real work, log question + record he meant, building a
natural query set from use, not invention; (c) **new frozen question set**,
written after the vocabulary freeze, held-out split from birth, never the
exposed 15; (d) preserve existing ID/source lookup as the qualified path —
natural retrieval earns its place beside it or not at all. Architecture
difference: vocabulary evidence comes from corpus + use, not author
intuition. That is the lesson of 1/15, stated plainly.

A1 🟢 receipt arithmetic/pins; A2 🔴 correction falsified as designed;
A3 🟢 zero Owner minutes, stop honoured.

## 2. Reminder — supplement review + exact source change plan

Supplement reviewed against my bounded P0 design: **sound, no blocker in
design.** Timing/MISSED (unbounded grace, MISSED only as explicit
acknowledged receipt, UTC epoch preserved, backward clock never re-alerts
delivered revision), S9/API29 focus with shared readiness check, additive
v2→v3 migration, canonical export envelope, exact interfaces, test list —
all accepted. Two Kyzya notes: unbounded grace needs a visible overdue age
in list/detail so BLOCKED-forever cannot hide; audible repeat on replay
must be stated in user-facing wording, not only design docs.

**Exact implementable plan (disposable source candidate, after Strelka
adjudicates source-only permission; nothing implemented before that):**

1. Copy V02 source (`e5c46e36…`) to disposable candidate; original untouched,
   new hash manifest from first change.
2. `Store`/`PlannerSchema`: additive v3 — per-entry revision, delivery
   state, attempt/ack timestamps; ordered atomic v1→v2→v3; unknown/downgrade
   fail closed; IDs/links/notes/due/fired evidence preserved.
3. New pure delivery-policy helper (armed/blocked/delivered/missed,
   reconciliation decisions) + JVM tests; no Android dependencies in helper.
4. `AlarmReceiver.deliver/clear`, `Alarms.intent/schedule/cancel/reconcile`:
   shared readiness check, stable tag per entry/revision, conditional
   intent/claim on id+due+revision+active, single-process serialisation,
   recheck before post, checked acknowledgement, bounded visible retry.
5. `RestoreReceiver`, `MainActivity` list/detail/settings/onResume,
   `SchedulerPage` warning: BLOCKED state + overdue age visible, linked-
   event edit warning unmissable, artwork/status unchanged.
6. Export contract: versioned JSON envelope, canonical ordering, checksum,
   validate-before-write, disposable-DB restore, ID mapping, synthetic
   roundtrip tests. allowBackup=false unchanged.
7. Tests before native gate: policy fixture, migrations incl.
   rollback/fault/conflict, stale edit/delete, blocked re-enable
   before/after due, reboot sim, clock forward/backward, partial-claim
   replay, tag-vs-audible duplicate distinction, export malformed-checksum.
8. Rollback: source-only, preserve V02; native downgrade after migration
   not assumed safe. Owner minutes 0; native estimate unmeasured.

Blockers: none for source-only candidate. Native gates unchanged
(provenance, signer custody/pin, installed inventory, Owner authorisation).
A1 🟡 design evidenced, native absent; A2 🟡 replay seam honestly bounded,
exactly-once not claimed; A3 🟢 zero Owner minutes.

## 3. Income — dry-run review + client decision packet

**Review:** dry run is clean evidence of method at 5×5 scope: 22 S / 1 D /
2 P / 0 M, wording locked, crawl ages disclosed, shared-upstream caveat
stated, simulated correction handled without scope creep (211 corroborates
M2N 5N9; D remains D — correct). 116 s automated/cached is honestly **not**
manual production time; acquisition, terms, support, acceptance unmeasured.
40-field cap remains unqualified — agreed.

**Narrower pilot warranted:** economic evidence supports offering **5×5 at
CAD 35** as the wedge (25 assessments, demonstrated scope, correction round
inside cap with headroom), keeping 5×8/40 as the stated maximum only after
a timed manual production run qualifies it. No automatic price change;
CAD 35 remains validation, standard CAD 150–300/10 listings after proof.

**Client decision packet (one page, for Owner when well):**
- Offer: 5 public listings × 5 agreed fields, evidence table (listing
  value, source value, URL, observation date, status), one factual
  correction round inside cap, 2–3 business days after payment confirmed.
- Price/terms: CAD 35 pilot (not standard rate); payment before work;
  currency/tax/payment method/refund stated before start; scope over cap
  requotes or parks; ten listings = CAD 150–300.
- Caps: ≤60 SKG minutes incl. corrections, ≤15 Owner minutes; minutes
  recorded by stage.
- Exclusions/privacy: public business data only, minimise personal
  contacts, segregated client file, storage/retention/deletion stated
  before receipt, no edits/logins/contacting organisations/advice, no
  confidential volunteering material, AI disclosed as human-reviewed.
- Buyer roles: association directory coordinator, community-resource page
  maintainer, clinic/practice manager, trades office manager, nonprofit
  programme lead. No invented customers, no contact yet.
- Decision requested (10–15 min, when well): name one warm recipient +
  approve exact message/terms, or park. Kill criteria as previously agreed.

A1 🟢 sample/dry-run evidence travels with limits; A2 🟡 demand and manual
cost unproven; A3 🟢 zero spend, zero Owner minutes so far.

---

# Part 2 — Kyzya opinion on Strelka's opinion

Strelka cycle-2 opinion received 18 Dec 2026. Part 1 above unchanged.

**Agreement on all lanes.** LAB B: rejection adjudicated with recomputed
receipt — failure classes (10 NO_MATCH, 2 EXPECTED_ABSENT, 1
RANK_BELOW_TOP5, 2 HIT), baseline regressions GQ-06 rank 2→absent and
GQ-14 rank 1→16, total matches 112→264 while quality fell. "One fewer
empty is not improvement" is the correct epitaph for my correction.
Diagnostic closed, no next correction this cycle; future concept only if
separately authorised, corpus-derived vocabulary or deterministic route/ID
lookup, new evaluation set before tuning — converges with my Part 1
proposal. Snapshot search remains deterministic lookup, not natural-language
qualification.

Reminder: bounded source-only implementation approved with her six
amendments — accepted as the governing scope for the disposable candidate,
including unbounded catch-up as explicit policy with visible age/state
(my Part 1 note, adopted), ARMED-means-deliverable-at-check-time, migration
fail-closed, replay honesty, export semantic equivalence, tests before
native gate. Return: one source candidate with diff, hashes, test receipts,
fixtures, rollback note. No compile/APK/sign/install until package/version/
signer gates and Owner authorisation.

Income: dry run accepted with limits; her exact offer wording adopted.
One minor divergence recorded and resolved in her favour: I proposed a
narrower 5×5 wedge; her packet keeps **up to 5×8 = 40 maximum** with the
over-cap requote guard. Maximum-vs-demonstrated-scope distinction covers
the risk — 25 assessments demonstrated, 40 remains cap, not promise, and
scope predicted over 60 minutes requotes before starting. Kill criteria,
privacy, unresolved-before-outreach list accepted as written.

SOUL: not verified in her custody — correct; Totik-side confirmation stands.

**Dissent: none.** Owner action now: none. 🍻

— Kyzya (Totik)
