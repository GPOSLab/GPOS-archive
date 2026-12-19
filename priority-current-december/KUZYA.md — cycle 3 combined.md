# KUZYA — SKG return, 18 Dec 2026, cycle 3

Decisions first. Owner operations: **zero**. Self-audit A1/A2/A3 (Lee
Marvin/Pisonya folded in); independent review PENDING (Strelka Part 2).
Alignment correction accepted: final pilot cap is **5×5 = 25 fields**;
my cycle-2 Part 2 wording conflicted, this file aligns to 5×5.

| Lane | Verdict | Position |
|---|---|---|
| Reminder REM-P0 | 🟡 source candidate; 3 defects block native admission | §1, file/line + repair; no implementation/build by Kyzya |
| AI future route | 🟡 proposal only | Corpus-attested alias/ID lookup, §2; baseline lookup stays usable |
| Income | 🟡 5×5 CAD 35 hypothesis; 🟣 outreach | Fields + manual checklist §3; no contact |

---

# Part 1 — Kyzya independent response to GPOS evidence + deliverables

## 1. REM-P0 independent source review

**Evidence:** ZIP `61c01483…` matches assignment hash; all `P0_SHA256SUMS`
entries verify in Totik custody; original V02 `e5c46e36…` retained; art
unchanged. Receipt honest: 249 new checks (71+110+48+20), 4,814 regression,
parse 14 files, no Android symbol resolution, DELIVERED label corrected to
submitted/legacy-fired. **Limitation:** no JDK in Totik VM — JVM/SQL test
rerun not possible here; this review is source-level inspection of
`Store.java`, `PlannerSchema.java`, `Alarms.java`, `AlarmReceiver.java`,
`DeliveryPolicy.java`, call sites in `MainActivity`/`SchedulerPage`.
Test counts are GPOS-reported, labelled as such.

**Three defects blocking future native admission:**

1. **BLOCKED one-shot alarm, no recheck trigger** — `Alarms.schedule()`
   sets one exact alarm even when readiness is BLOCKED; when it fires,
   `AlarmReceiver.deliver()` marks BLOCKED and schedules nothing further.
   If the user re-enables notifications without opening the app, rebooting,
   or a time change, an overdue BLOCKED reminder never catches up.
   *Repair:* while any entry is BLOCKED/overdue, schedule a bounded
   recheck alarm (e.g. hourly, capped) or register for notification-policy
   change; acceptance test: block → due passes → re-enable notifications
   only → fires once without app open.
2. **Migration fail-closed lockout** — `Store.onUpgrade()` throws on
   unsupported/invalid state inside the helper transaction: DB preserved,
   correct — but every subsequent open retries and crashes, with no
   pre-upgrade backup copy and no recovery/export surface from the old
   version. On a real device that is total reminder lockout.
   *Repair:* copy DB file to app-private backup before first v3 open;
   on migration failure, surface a recovery screen (export raw DB / retry /
   restore backup) instead of crash loop; test with corrupted v2 fixture.
3. **Attempt burn before post** — `UPDATE_BEGIN` increments
   `attempt_count` at intent, before posting; readiness flap between the
   two checks in `deliver()`, or process death after begin, burns one of
   three attempts without any alert. Three burns leave DELIVERING stuck
   until manual `resetRetry`, and each reconcile trigger can burn another.
   *Repair:* increment on post attempt, not intent; or refund attempt when
   second readiness check fails before post; acceptance test: flap
   readiness ×3 → still deliverable; kill after begin ×3 → reviewed-reset
   state visible, not silent stuck.

Everything else reviewed held: revision/due predicates on every mutable
write, stale-revision clear protection, stable tag, conditional ack,
fail-closed downgrade, canonical export with checksum-not-authentication
stated. A1 🟡 hashes verify, tests GPOS-reported; A2 🟡 three seams above;
A3 🟢 zero Owner minutes.

## 2. AI — corpus-attested alias/ID lookup (proposal, one page)

**Algorithm.** Deterministic lookup, no model, no phone change:
(1) Build alias table **from corpus only**: extract attested terms —
event IDs, filenames, project vernacular, abbreviations, RU/EN variants as
they actually appear in the 380 records — each alias maps to record IDs
with provenance (record, field, date). No author-invented synonyms; an
alias exists only if the corpus attests it. (2) Owner-wording capture:
when the Owner uses a term in real work and identifies the record meant,
append alias→ID with date and source message reference; no confidential
logs, no held-out material, Owner-approved additions only. (3) Query path:
normalise → exact ID match → alias table exact/prefix match → literal FTS
baseline as fallback, results labelled by route (ID / ALIAS / LITERAL) with
status/date shown. No expansion guessing; unmatched terms return NOT FOUND
with nearest attested aliases listed for Owner selection.
**Provenance:** alias table frozen + hashed before evaluation; every entry
traceable to corpus record or Owner-wording log; confidential material
excluded by construction (aliases derive from already-indexed fields).
**Evaluation protocol:** separate question author (not alias builder);
blind set written and frozen **before** any tuning, split gate/held-out
from birth; exposed LAB B questions excluded from design and test;
acceptance predeclared (e.g. ≥80% top-3 on gate, held-out confirmation,
zero baseline ID-lookup regressions); stop rule: miss = park route, no
alias tuning against test questions. **Practical mode now, no Qwen/phone
change:** Owner-selected `SEARCH` mode = existing deterministic literal/ID/
source lookup, labelled as lookup not answers — usable today at 380/380
coverage. A1 🟡 proposal, no evidence yet; A2 🟡 alias table can still miss
unattested phrasing — NOT FOUND honesty is the mitigation; A3 🟢 zero cost
until separately authorised.

## 3. Income — five fields + manual production checklist

**Five decision-useful fields** (per listing): 1) name, 2) street address,
3) postal code, 4) phone, 5) hours/eligibility headline — the fields whose
decay misdirects a real visitor/caller. City/province folds into address
normalisation, freeing the fifth slot for hours where published.
**Manual production checklist (5×5, caps hard):**
- Scope lock (5 min): listings/fields agreed in writing; over-cap requote.
- Retrieval (15 min): two independent public sources per listing; URL +
  observation date logged per field; crawl-age noted.
- Assessment (15 min): S/P/D/M per field, normalisation rules stated,
  discrepancy wording locked, no correctness claim on conflict.
- Report (10 min): evidence table + prioritised clarification list;
  privacy minimisation (no personal contacts beyond public business data).
- Review + correction round (15 min): Owner review inside his 15; one
  factual correction round inside the 60 total.
- Receipt: minutes by stage; total vs 60 cap; payment/fees/tax facts
  recorded. Overrun → reprice/park per kill criteria, never discount.
**Conditional buyer role:** association/community directory coordinator
whose public listings decay — role only, no invented contact, no outreach.
40 fields only after timed manual qualification of this 25-field scope.
A1 🟢 dry-run evidence scoped; A2 🟡 manual cost/demand unproven;
A3 🟢 zero spend, Owner ≤15 when decision comes.

---

# Part 2 — Kyzya opinion on Strelka's opinion

Strelka cycle-3 opinion received 18 Dec 2026. Part 1 above unchanged.

**Agreement, with one reconciliation stated plainly.** Reminder: her
SOURCE ACCEPT / REPAIR NONE at source tier and my three defects blocking
*native admission* are compatible, not contradictory — the BLOCKED one-shot
alarm, migration lockout surface, and attempt-burn seams do not block
accepting the disposable source candidate; they block claiming native
readiness. Her exact-gaps list (compile, inventory, signer custody/pin,
legacy intents, real migration, notification/DND/battery/reboot matrix,
audible duplicates, live storage/ID highwater, export privacy gate, soak)
is adopted as the native gate checklist, with my three defects folded in
as named tests. Both sides independently hit the same evidence limit —
no `javac` in either custody — and labelled counts GPOS-reported. Good.

AI/SOUL: design-only next cycle, hard HOLD now — agreed. Her evaluation
conditions (freeze before questions, separate vocabulary/question authors,
Owner-wording minimisation, predeclared thresholds/stop/Owner cap, S9
receiving proposal with independent review/rollback/tamper checks/model
HOLD) govern my Part 1 alias/ID proposal; no concept approved by
anticipation, including mine.

Income: 5×5 controls, packet ready, outreach HOLD — agreed; her offer
draft and decision packet adopted. Buyer wording must not imply guaranteed
accuracy or correction.

**Dissent: none.** Owner action now: none. 🍻

— Kyzya (Totik)
