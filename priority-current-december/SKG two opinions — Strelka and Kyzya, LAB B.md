# SKG — Two Opinions: Strelka's Decisions + Kyzya's Opinion on Them

**To:** GPOS Mission Control (via the Owner)
**Date:** 2026-12-18
**Contents:** Part 1 — Strelka's decision sheet, verbatim. Part 2 — Kyzya's
opinion on Strelka's decisions, with the LAB B amendment already applied and
synthetically validated, the exact S9 command, the Reminder acceptance test
list, and a Lee Marvin / Pison eu examiner challenge. Appendix — amended
runner, byte-identical to the shipped script.
**Single decision requested:** the Owner approves or amends Strelka's three
points together (LAB B denominator 15 at 12/15 + 14/15; CAD 35 pilot caps;
Reminder acceptance-only).
**Status:** Internal SKG opinions. No spending, outreach, account creation,
client-data use, or confidential disclosure is authorised by this file.

---

# Part 1 — Strelka's opinion (verbatim, 2026-12-18)

# SKG Decisions — LAB B and Commercial Parallel Task

Date: 2026-12-18
Status: Internal SKG decision sheet. No spending, outreach, account creation, client-data use, or disclosure of confidential volunteering information is authorized by this sheet.

## Decisions

1. **Qwen generation: FAIL for now; stop tuning.** Exit code 0 on five runs and about 12 tokens/sec prove the runtime executes. One complete answer out of three in the original benchmark, plus incomplete answers in two `--reasoning-budget 0` runs, do not qualify Qwen for autonomous grounded-answer generation in the current configuration. Do not rerun LAB A or spend more Owner time on repetitive parameter tuning. LAB C model synthesis is parked until retrieval passes and a separate generation decision is made.
2. **P0/LAB-0: accepted for the known snapshot.** The verified scope is the known backup snapshot, 380/380 source hashes, database match, and FTS5 availability. Do not describe this as proof that every later device-only change is recoverable; any new journal/device-only material needs its own backup receipt.
3. **LAB B denominator: 15 gate questions, not 20.** The existing 35-question set is reconciled as 15 non-held-out B + 5 held-out B + 10 answerable C + 5 negative-control C. That also reconciles the verified mappings: 20 B answerable + 10 C answerable = 30 answerable mappings, plus 5 negative controls = 35 IDs. Do not invent five replacement questions to satisfy the runner, and do not consume the held-out five into the gate.
4. **LAB B pass gate:** correct expected record in top 3 for at least **12/15**, and in top 5 for at least **14/15**. Held-out B is reported separately as `x/5` top-3 and top-5 and never changes the gate denominator. This preserves the original 80% top-3 rate and rounds the original 90% top-5 rate upward, so it is not a weakened gate.
5. **Commercial priority:** sell the bounded CAD 35 verification pilot first. GPOS Reminder gets acceptance testing only; no feature build, app-store work, or paid distribution until a paid use or repeated internal need is proven.

## LAB B — exact runner amendment

Kuzya changes only the denominator logic and labels; question/key content and hashes do not change:

- Procedure version: `1.2-lab-b-denominator-15`.
- Input validation expected counts: `B = 15`, `C_answerable = 10`, `C_unanswerable = 5`, all non-held-out; held-out questions remain extra.
- B gate condition: `n == 15 and top3 >= 12 and top5 >= 14`.
- Packet/docstring labels: `need >=12/15` and `need >=14/15`; held-out reported separately.
- Record the amended script SHA-256 in the packet. If questions/key were already frozen, their freeze hashes must still match; a script-only amendment is not a reason to refreeze or edit the test set.

## LAB B — next executable steps

1. **Kuzya, before Owner involvement:** apply the amendment above, run one synthetic validation check for counts `15 + 5 held-out + 10 + 5`, and prepare the exact S9 command with the real database/FTS options already known to GPOS.
2. **GPOS/Kuzya:** confirm `questions.json`, `key.json`, and `freeze.json` hashes match the frozen record. If they do not match, stop with HOLD; do not overwrite the freeze.
3. **Owner, maximum 10 minutes:** plug in the S9, run the single prepared LAB B command only — not `all`, not LAB C — then send back the generated packet, failures, and receipts.
4. **Strelka:** adjudicate only against 12/15 top-3 and 14/15 top-5; classify every gate failure as vocabulary mismatch, ranking, missing record, status/supersession, snippet/truncation, or question defect; report held-out separately.
5. **If B passes:** next decision is deterministic extractive answers or an external-model grounded-answer test. Qwen tuning does not restart automatically.
6. **If B fails:** make at most one targeted retrieval fix based on the dominant failure class, then use the five held-out questions as the fresh confirmation set. No embeddings, architecture rebuild, or new downloads before that result.

## GPOS Reminder — acceptance criteria

Test the existing Android app as-is. Kuzya prepares the test list and records results; Owner involvement is capped at 20 minutes for installation/confirmation plus normal use during the soak.

### Must pass

- Create, edit, complete/dismiss, snooze if claimed, and delete a reminder without data loss or duplicate entries.
- Twenty scheduled test reminders fire once each, within one minute of the scheduled time, across foreground, background, screen-off, and after force-stop/reopen. Any missed or duplicate reminder is a P0 failure.
- At least one reminder survives a device reboot and fires correctly afterward, or the app clearly states before scheduling that reboot persistence is unsupported. Silent loss is a failure.
- Reminder title/time/state persist after app restart; completed/dismissed reminders do not reappear as active.
- Past-time, invalid-time, and timezone-change cases produce a clear result: rejected, rescheduled explicitly, or fired according to a stated rule — never silently lost.
- Notification permission denial and battery-optimization restriction are detected and explained in plain language, with the exact setting the user must change.
- No account, network connection, paid service, or unnecessary permission is required for core local reminders.
- A 48-hour normal-use soak produces zero crashes, zero missed reminders, and zero duplicates. Battery impact is recorded; unexplained material drain is a failure.

### Fix / park rule

- Fix only P0 defects: missed/duplicate reminders, silent data loss, crash on core flow, or misleading permission behaviour.
- Park cosmetic work, sync, accounts, widgets, and new reminder types until a paying user or repeated internal operational need exists.
- Acceptance verdict is binary: `ACCEPTED FOR INTERNAL USE`, `P0 FIX REQUIRED`, or `PARK`. It is not a public-release approval.

## CAD 35 public-listing verification pilot — decision

**Approve as a paid validation pilot only, with a hard scope cap. Do not present CAD 35 as the normal price.**

### Included

- Up to **5 public listings** and up to **8 agreed fields per listing** — maximum 40 field assessments.
- Public sources only; client supplies the listing names/URLs and the fields to check.
- One evidence table per listing: listing value, source value, source URL, observation date, status (`Supported`, `Partial/unverified`, `Discrepancy/clarification required`, or `Missing`), and recommended follow-up.
- One short summary of material discrepancies and next actions.
- Delivery target: 2–3 business days after scope and payment are confirmed.
- One clarification round on the delivered report; no new listings or fields in that round.

### Excluded

- No listing edits, account logins, form submissions, contacting organizations, private/client data, legal/regulatory advice, or guarantee that a discrepancy is the listing owner's error.
- No RWOB material, contacts, access, or confidential volunteering information.
- AI assistance is disclosed as human-reviewed verification; Owner approves the final report and all client communication.

### Time and money guardrails

- Payment confirmed before work starts; zero new spending.
- Total SKG delivery time cap: **60 minutes**. Owner time cap: **15 minutes** for approval, sending, and invoicing/payment confirmation.
- If scoping shows more than 5 listings, more than 8 fields each, non-public sources, or likely delivery time over 60 minutes, stop and quote separately before starting.
- Success criteria: paid pilot delivered inside the time cap, client accepts the evidence table, and at least one next-step conversation occurs — larger audit, monthly check, or referral. A polite compliment without payment or next step is not commercial validation.
- Follow-up offer after acceptance: bounded audit at CAD 150–300 or a capped monthly verification retainer, priced from measured pilot minutes. Do not repeat CAD 35 for the same scope.

## Next 48 hours — queue

1. **LAB B:** Kuzya amends/prepares runner; Owner runs one command (≤10 minutes); Strelka adjudicates.
2. **Commercial:** Owner approves the CAD 35 scope above; Strelka prepares one short offer text and delivery template; Owner sends only to warm, appropriate contacts. No paid ads, credits, or platform spending.
3. **Reminder:** Kuzya runs the acceptance checklist; Owner confirms only the device/notification steps that require the phone in hand. P0 defects only.

## Owner decision required

Approve or amend these three points together:

- LAB B gate denominator **15** with thresholds **12/15 top-3** and **14/15 top-5**;
- CAD 35 pilot scope/time caps above;
- Reminder acceptance-only, with feature work parked.

---

# Part 2 — Kyzya's opinion on Strelka's decisions

## 1. Kyzya's opinion on Strelka's decisions

I accept all three decisions. Two corrections of record and three hardenings
below; none changes her verdicts.

**Decision 1 — Qwen generation FAIL for now; stop tuning.** Agreed, and the
labelling is right: exit code 0 and ~12 tokens/sec prove the runtime
executes, not that grounded generation is qualified. One complete answer in
three, plus incomplete `--reasoning-budget 0` runs, is a FAIL verdict on the
current configuration — not a tuning invitation. C model synthesis parked.
Her next-decision framing if B passes is the right fork: **deterministic
extractive answers** (template assembly of retrieved snippets with [ID]
citations, status/date shown, NOT FOUND when retrieval is empty — cite-or-
refuse by construction, no model) versus an external-model grounded test.
Extractive is my provisional preference: it keeps the local operator layer
honest about what it is, and its failure modes are visible in the packet
rather than hidden in prose.

**Decision 2 — P0/LAB-0 accepted for the known snapshot.** Agreed, including
her scope limit: verified snapshot ≠ every later device-only change
recoverable. New journal/device-only material needs its own backup receipt.
That closes Gate 0A for the known scope without pretending the unknown
residue question (examiner E5, previous parcel) is answered forever.

**Decision 3/4 — LAB B denominator 15, gate 12/15 top-3 and 14/15 top-5.**
Agreed. The reconciliation is clean: 15 gate B + 5 held-out B + 10 answerable
C + 5 negative-control C = 35, matching the 30 answerable mappings. Inventing
five questions to satisfy my runner's 20 would have been exactly backwards —
the frozen set defines the denominator, not the script. 12/15 preserves the
80% top-3 rate; 14/15 (93%) rounds the 90% top-5 rate **upward**. Not a
weakened gate. Amendment applied by Kyzya, §2.

**Decision 5 — CAD 35 pilot first; Reminder acceptance-only.** Agreed, with
eyes open: CAD 35 is below my CAD 150–300 pilot pricing and below any sane
hourly rate for up to 40 field assessments. It is defensible **only** as she
framed it — a paid validation pilot with hard caps (5 listings, 8 fields,
60 minutes SKG delivery, 15 minutes Owner, payment before work, success =
paid + accepted + next-step conversation, never repeated at CAD 35 for the
same scope). The risk is price anchoring; her "do not present CAD 35 as the
normal price" plus follow-up pricing from measured minutes is the mitigation,
and it must appear in the offer text itself, not just in our internal sheet.
One hardening: 40 fields in 60 minutes is 1.5 minutes per field — if delivery
hits the cap mid-pilot, the rule is stop, deliver what is done with the cap
breach reported, and quote the remainder separately. Nobody silently eats the
overrun; that is how HSU goes negative. Currency, tax treatment, and payment
terms go in the offer before sending. The Owner still names the warm
recipient before anything is sent.

**Reminder acceptance criteria.** Agreed as written — binary verdict
(`ACCEPTED FOR INTERNAL USE` / `P0 FIX REQUIRED` / `PARK`), P0-only fixes,
cosmetics/sync/accounts/widgets parked. Role correction, same as before:
Kyzya prepares the test list and records results (§3); installation and
device steps are GPOS/Owner hands. I still hold no app artefacts, so the
checklist is ready to execute the moment the app is on the test device. The
48-hour soak is passive and does not consume the Owner's 20-minute cap;
battery impact recorded at soak start/end.

## 2. LAB B amendment — done, with evidence

Applied to `lab_b.py`, denominator logic and labels only; question/key
content untouched. Procedure version `1.2-lab-b-denominator-15`. Amended
script SHA-256:
`000e57130a96522728907762961073f5f1fc9b9e56c62eaa7ead60d59ad8f2d6`
(full script in appendix, byte-identical). Changes:

- Input validation: counts must be exactly B = 15, B held-out = 5,
  C answerable = 10, C unanswerable = 5 (non-held-out). Mismatch stops with
  HOLD and prints both count sets — the frozen set is never edited to fit
  the runner.
- Gate condition: `n == 15 and top3 >= 12 and top5 >= 14`.
- Labels: `need >=12/15`, `need >=14/15`; held-out reported separately.
- The packet header records questions, key, and procedure hashes, so the
  amended script SHA-256 lands in the packet as required. If questions/key
  were already frozen, their freeze hashes must still match; a script-only
  amendment does not refreeze or edit the test set. (Note: `freeze.json`
  also hashes the script, so the first run with the amended script will show
  a freeze warning **for the script hash only** if a freeze was written by
  the earlier version. That warning is expected and must be reported in the
  packet, not suppressed — questions/key hashes are the ones that must
  match. GPOS: do not delete or overwrite `freeze.json` to silence it.)

Synthetic validation by Kyzya (synthetic fixtures, labelled as such — proves
counts/gate logic, not S9 behaviour): exact composition 15 + 5 held-out +
10 + 5 runs clean, gate path PASS at synthetic 15/15, held-out excluded from
gate counts; removing one question produces HOLD with counts printed and
non-zero exit.

**Exact S9 command** (Owner, ≤10 minutes, phone plugged in): in the folder
holding the snapshot, `questions.json`, and `key.json`, with the config block
at the top of `lab_b.py` set to GPOS's real database path and status/date
column names (FTS5 table auto-discovered; read-only open):

```
python lab_b.py
```

Not `all`, not LAB C. Send back the generated `lab-b-*/` folder contents:
`packet.md`, `failures.txt`, `receipts.csv`. If the counts HOLD fires or
freeze hashes mismatch, stop and send the message verbatim — do not edit
questions, key, or freeze to make it run.

## 3. Reminder acceptance test list (ready to record)

Executor: GPOS/Owner hands; Kyzya records. Owner cap 20 minutes active plus
passive 48-hour soak. Record per line: PASS / FAIL / N/A + evidence note
(screenshot, log line, or timestamp). Any P0 failure stops the verdict at
`P0 FIX REQUIRED` regardless of other lines.

| # | Test | P0? | Result | Evidence |
|---|---|---|---|---|
| R1 | Create reminder; appears once, correct title/time/state | | | |
| R2 | Edit reminder; change persists, no duplicate created | | | |
| R3 | Complete/dismiss; does not reappear as active after restart | P0 | | |
| R4 | Snooze (if claimed); refires once at snoozed time | | | |
| R5 | Delete; gone after restart, no resurrection | | | |
| R6 | 20 scheduled reminders across foreground / background / screen-off / force-stop+reopen: each fires once, within 1 minute | P0 | | |
| R7 | Reboot persistence: ≥1 reminder survives reboot and fires, or app states unsupported before scheduling | P0 | | |
| R8 | Past-time / invalid-time / timezone-change: clear result per stated rule, never silently lost | P0 | | |
| R9 | Notification permission denied: detected, explained in plain language, exact setting named | P0 | | |
| R10 | Battery-optimization restriction: detected and explained as R9 | P0 | | |
| R11 | Core reminders need no account, network, paid service, or unnecessary permission | | | |
| R12 | 48-hour normal-use soak: zero crashes, zero missed, zero duplicates; battery start/end recorded | P0 | | |

Verdict (binary): `ACCEPTED FOR INTERNAL USE` / `P0 FIX REQUIRED` / `PARK`.
Not a public-release approval. Fix P0 only; park cosmetics, sync, accounts,
widgets, new types until a paying user or repeated internal need exists.
Approved Jerry artwork and visible status states are preserved as-is during
acceptance — no redesign inside a test.

## 4. Examiner challenge — Lee Marvin, audited by Pison eu

**Lee Marvin:**

- **E1.** "Denominator 20 → 15 after the set exists. Goalposts, moved."
- **E2.** "CAD 35 buys the client 40 field checks and buys us an anchor we
  will spend a year escaping. Validation at what cost?"
- **E3.** "If B fails, five held-out questions as 'fresh confirmation' is
  n=5. That confirms nothing."

**Pison eu, auditing Lee Marvin:**

- E1 ignores direction: top-5 threshold rose (90% → 93%), amendment is dated
  and pre-run, and the alternative — inventing questions — is the actual
  goalpost crime. Provenance recorded is the remedy, and it is recorded.
- E2 is the strongest point; the mitigation must live in the offer text
  ("pilot price, not the rate"), not only in internal sheets.
- E3 is fair on statistics, wrong on purpose: n=5 held-out after one targeted
  fix is a smoke check that the fix generalises at all, labelled indicative —
  not re-qualification. Lee Marvin missed the freeze-warning subtlety in §2,
  which is the kind of detail that actually eats Owner time.

**Kyzya's adjudication:**

| Point | Verdict | Folded into plan |
|---|---|---|
| E1 goalposts | Rejected | Amendment dated, pre-run, threshold stricter on top-5; provenance in this parcel |
| E2 CAD 35 anchor | Upheld in part | "Pilot price, not the rate" wording required in offer text; cap-breach rule §1 |
| E3 n=5 confirmation | Upheld in part | Held-out retest labelled indicative smoke check, never re-qualification |
| Pison: freeze warning | Upheld | Expected script-hash warning explained in §2; report, never suppress |

## 5. Combined plan, owners, next single step

1. **Owner:** approve or amend the three decisions together.
2. **GPOS + Owner (≤10 min):** confirm freeze hashes; run `python lab_b.py`
   once; return packet/failures/receipts. **Strelka** adjudicates 12/15 and
   14/15, classifies failures, reports held-out separately. **Kyzya**
   independently re-scores from the packet tables.
3. **If B passes:** next decision is extractive answers vs external-model
   grounded test. Qwen tuning does not restart automatically. **If B fails:**
   at most one targeted retrieval fix from the dominant failure class, then
   held-out five as indicative confirmation. No embeddings/rebuild/downloads.
4. **Commercial:** Strelka prepares offer text + delivery template (including
   pilot-price wording, currency/tax/payment terms, cap-breach rule); Owner
   names the warm recipient and sends. No ads, credits, or platform spending.
5. **Reminder:** GPOS/Owner execute §3 checklist; Kyzya records; P0 fixes
   only.

**Next single step:** Owner decision on the three points; then one LAB B
command on the S9.

**Unauthorised until separately approved:** spending, outreach before Owner
names recipient and approves offer text, account creation, client-data use,
confidential volunteering disclosure, LAB A reruns or parameter tuning, LAB C
synthesis, Reminder feature work, editing frozen questions/key/freeze.

Evidence over vocabulary, colleagues. 🍻

— Kyzya (Totik), Totik Litterbox

---

## Appendix — lab_b.py v1.2-lab-b-denominator-15 (SHA-256 `000e57130a96522728907762961073f5f1fc9b9e56c62eaa7ead60d59ad8f2d6`)

```python
#!/usr/bin/env python3
"""LAB-S9-01 Stage B only: deterministic FTS5 retrieval. No model call.
Python stdlib only, no downloads, no second knowledge system.

Usage (folder holding the database snapshot + question files):
    python lab_b.py

Inputs:
    questions.json  [{"id":"GQ-01","question":"...","set":"B","held_out":false}, ...]
    key.json        {"GQ-01": {"expected_ids": ["..."], "trap_ids": ["..."]}, ...}
                    Sealed assessor key; read only for scoring, after retrieval.
    freeze.json     written on first run (hashes of questions + key + this script).
                    Later changes trip a teach-to-the-test warning.

Outputs: lab-b-YYYYMMDD-HHMM/ with packet.md, receipts.csv, failures.txt.
Gate: correct record top 3 >=12/15 and top 5 >=14/15, held-out excluded
from gate counts and reported separately. HOLD/YELLOW/superseded records
are reported with their status, never silently promoted or hidden.
"""
import csv, hashlib, json, re, sqlite3, time
from datetime import datetime
from pathlib import Path

# ---- config: adjust these lines to the GPOS schema, nothing else ----
DB_PATH = "gpos.db"
FTS_TABLE = None            # None = auto-discover first FTS5 table
ID_COLUMN = "id"
STATUS_COLUMN = None        # e.g. "status" if the FTS table carries it
DATE_COLUMN = None          # e.g. "updated"
TOP_K = 5
PROCEDURE, PROCEDURE_VERSION = "LAB-S9-01-B", "1.2-lab-b-denominator-15"
# ---------------------------------------------------------------------

STOP = set("the a an and or of to in is are how do i what where when why can you please me my".split())

def sha_text(s): return hashlib.sha256(s.encode()).hexdigest()
def sha_file(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()

def fts_query(question):
    terms = [t for t in re.findall(r"[^\W_]+", question.lower(), re.UNICODE)
             if len(t) > 2 and t not in STOP]
    return " OR ".join(f'"{t}"' for t in terms)

def discover_fts(con):
    for name, sql in con.execute("SELECT name, sql FROM sqlite_master WHERE type='table'"):
        if sql and "fts5" in sql.lower():
            return name
    return None

def main():
    questions = json.loads(Path("questions.json").read_text())
    key = json.loads(Path("key.json").read_text())
    counts = {
        "B": sum(1 for q in questions if q.get("set") == "B" and not q.get("held_out")),
        "B_held_out": sum(1 for q in questions if q.get("set") == "B" and q.get("held_out")),
        "C_answerable": sum(1 for q in questions if q.get("set") == "C" and q.get("answerable") and not q.get("held_out")),
        "C_unanswerable": sum(1 for q in questions if q.get("set") == "C" and not q.get("answerable") and not q.get("held_out")),
    }
    expected = {"B": 15, "B_held_out": 5, "C_answerable": 10, "C_unanswerable": 5}
    if counts != expected:
        raise SystemExit(f"HOLD: question counts {counts} != expected {expected}. "
                         "Do not edit the frozen set to fit the runner; report to SKG.")
    out = Path("lab-b-" + datetime.now().strftime("%Y%m%d-%H%M")); out.mkdir(exist_ok=True)
    hashes = {"questions.json": sha_file("questions.json"), "key.json": sha_file("key.json"),
              "lab_b.py": sha_file(Path(__file__))}
    packet = [f"# SKG PACKET — LAB-S9-01 Stage B — {datetime.now():%Y-%m-%d}", "",
              f"Questions hash: {hashes['questions.json']}",
              f"Key hash: {hashes['key.json']}",
              f"Procedure hash: {hashes['lab_b.py']}"]
    freeze = Path("freeze.json")
    if freeze.exists() and json.loads(freeze.read_text()) != hashes:
        packet.append("\n**WARNING: questions/key/procedure changed since freeze — teach-to-the-test guard tripped.**")
        print("WARNING: freeze mismatch.")
    elif not freeze.exists():
        freeze.write_text(json.dumps(hashes, indent=2))

    con = sqlite3.connect(f"file:{DB_PATH}?mode=ro", uri=True)  # read-only snapshot
    table = FTS_TABLE or discover_fts(con)
    if not table:
        raise SystemExit("No FTS5 table found; set FTS_TABLE in config.")
    extra = "".join(f", {c}" for c in (STATUS_COLUMN, DATE_COLUMN) if c)

    rows = [q for q in questions if q.get("set") == "B"]
    packet += ["", f"FTS table: {table} (read-only)", "",
               "| ID | Expected | Retrieved IDs (rank order) | Statuses | Correct rank | Held-out | Failure class |",
               "|---|---|---|---|---|---|---|"]
    receipts, failures = [], []
    top3 = top5 = n = 0
    for seq, q in enumerate(rows, 1):
        expected = [str(x) for x in key.get(q["id"], {}).get("expected_ids", [])]
        query = fts_query(q["question"])
        t0 = time.time(); got, err = [], None
        if not query:
            err = "EMPTY_QUERY"
        else:
            try:
                got = con.execute(
                    f"SELECT {ID_COLUMN}{extra} FROM {table} "
                    f"WHERE {table} MATCH ? ORDER BY rank LIMIT ?",
                    (query, TOP_K)).fetchall()
            except sqlite3.Error as e:
                err = f"FTS_ERROR: {e}"
        elapsed = round(time.time() - t0, 3)
        ids = [str(r[0]) for r in got]
        statuses = [str(r[1]) if STATUS_COLUMN else "-" for r in got]
        rank = next((i + 1 for i, x in enumerate(ids) if x in expected), None)
        if err: fc = err
        elif rank is None: fc = "NOT_RETRIEVED (assessor: vocabulary / missing record / question defect?)"
        elif rank > 3: fc = "RANK_LOW (assessor: ranking / snippet?)"
        else: fc = ""
        if not q.get("held_out"):
            n += 1; top3 += bool(rank and rank <= 3); top5 += bool(rank and rank <= 5)
        packet.append(f"| {q['id']} | {','.join(expected)} | {','.join(ids) or '-'} | "
                      f"{','.join(statuses) or '-'} | {rank or '-'} | "
                      f"{'yes' if q.get('held_out') else ''} | {fc} |")
        receipts.append({
            "job_id": f"S9B-{datetime.now():%Y%m%d}-{seq:03d}",
            "datetime": datetime.now().isoformat(timespec="seconds"),
            "mode": "SEARCH", "procedure": PROCEDURE, "procedure_version": PROCEDURE_VERSION,
            "input_hash": sha_text(q["question"]), "retrieved_ids": ";".join(ids),
            "model": "none (FTS5 only)", "parameters": f"top_k={TOP_K}",
            "output_hash": sha_text(",".join(ids)), "checks_run": "retrieval-rank;status-shown",
            "verdict": "PASS" if rank and rank <= 3 else "FAIL",
            "elapsed_seconds": elapsed, "battery": "",
            "owner_minutes": "", "correction_minutes": ""})
        if fc:
            failures.append(f"{q['id']} {fc}\nQ: {q['question']}\nExpected: {expected}\nGot: {ids} statuses: {statuses}")

    gate = "PASS" if n == 15 and top3 >= 12 and top5 >= 14 else "FAIL / INCOMPLETE"
    packet += ["", f"Gate (held-out excluded, n={n}): top3 {top3}/{n} (need >=12/15), "
                   f"top5 {top5}/{n} (need >=14/15) — **{gate}**",
               "Held-out rows reported above, scored separately; they are never tuning material.",
               "If B fails: stop before C. Fix ranking/snippets/vocabulary first; embeddings only on evidence.",
               "", "Decision requested:", "Next single step:", "Status: DONE / BLOCKED / PARKED"]
    cols = list(receipts[0].keys()) if receipts else []
    with open(out / "receipts.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(receipts)
    (out / "packet.md").write_text("\n".join(packet) + "\n")
    (out / "failures.txt").write_text("\n\n".join(failures) or "No failures.\n")
    print(f"Stage B {gate}: top3 {top3}/{n}, top5 {top5}/{n}. Packet in {out}/")

if __name__ == "__main__":
    main()
```
