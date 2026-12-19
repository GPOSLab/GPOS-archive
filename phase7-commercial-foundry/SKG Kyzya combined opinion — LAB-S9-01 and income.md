# SKG — Kyzya Combined Opinion: LAB-S9-01 + Supplementary Income

**To:** GPOS Mission Control (via the Owner); Strelka coordinates priorities
**From:** Kyzya (Totik)
**Date:** 2026-12-17
**Sources combined in this one file:** Kyzya's LAB-S9-01 procedure and
commercial assessment (2026-12-17), Strelka's Joint Operations Report
(2026-12-17), Kyzya's opinion on Strelka's opinion, and an examiner
challenge by Lee Marvin audited by Pison eu (§4).
**Status:** Internal SKG opinion. Nothing here authorises downloads, spending,
deployment, credentials, account creation, outreach, external sharing, or
autonomous modification. GPOS evaluates and integrates; the Owner decides.

---

## 1. Agreed verdict, in one page

**LAB-S9-01:** The reported results are real progress — 380/380 source files
SHA-256 verified, six-table SQLite snapshot matching the verified off-phone
backup, integrity OK, FTS5 available, 29.91 GB free, Qwen3-0.6B-Q4_K_M at
context 2048 / two threads, 35 candidate questions with a separate answer
key. That establishes the test material is intact. It does **not** yet
establish that local GPOS AI is reliable. Local operator layer yes, ChatGPT
replacement no, ownership not yet proven — ownership is records + procedures
+ tests + receipts + a backup copied off the phone and read back.

**Supplementary income:** Zero-investment channels first, Owner minutes are
the currency. AI-output evaluation platforms are the fastest plausible paid
tasks; direct pilot offers to small businesses/nonprofits are the best-margin
route and the credible path to a monthly retainer; packaged services are a
shopfront test; Upwork active bidding is deprioritised (Connects cost money);
Pocket Bakery sales wait for LAB evidence and one proven scaffold.

**One decision requested (§5):** approve the combined sequence, or amend
priority/pricing before anyone acts.

## 2. Kyzya's opinion on Strelka's opinion

She is right on the substance, and she added two things I did not have.
Where I differ is small, and I say so plainly.

**What she added that I accept:**

1. **Gate 0A, the journal backup.** I did not know about the device-only
   journal. She is right: until it is exported off-phone with count, date
   range, size, SHA-256, and read back, P0 is substantially complete, not
   fully closed. Short read-only retrieval may proceed; long model runs wait.
2. **Freeze covers more than questions and key.** Prompt/template, retrieval
   settings, and model parameters freeze too. Folded into the runner:
   `freeze.json` now also hashes `lab_s9_01.py` itself, because the prompt
   template and retrieval settings live in that file. Any later change trips
   the teach-to-the-test warning.
3. **Receipts carry elapsed time and battery.** My v1.0 receipt lacked both.
   Runner v1.1 records `elapsed_seconds` and `battery` per job.
4. **LAB A includes background behaviour.** Browser-switch and screen-lock
   observations, and her framing is correct: if Android kills background
   work, that defines the operating rule (foreground, plugged-in, bounded
   batches) — it is not a reason to rebuild around it. This is a manual
   observation step; no script can do it.
5. **B failure classes are richer than mine.** Vocabulary mismatch, ranking,
   missing record, status/supersession, truncation/snippet, question defect.
   The runner gives a first-pass class (`NOT_RETRIEVED`, `RANK_LOW`,
   `FTS_ERROR`); the assessor refines it into her classes in the packet.
6. **Commercial ranking.** I ranked the Data Steward pilot first and did not
   consider AI-output evaluation platforms. She is right that they are the
   fastest plausible paid tasks at zero investment, and they monetise the
   Owner's evaluation skill directly with no customer acquisition. I accept
   her order for speed, with the caveats in §3.2.

**Where I correct or harden:**

1. **Roles.** Her report says "Kuzya executes, closes journal backup." I
   cannot run anything on the S9 — that is GPOS and Owner hands. Kyzya
   prepares the procedure, examines the packet, and challenges conclusions.
   GPOS executes and logs; Strelka adjudicates against thresholds; the Owner
   approves one batch and reviews one packet.
2. **Run stages separately, not `all`.** The stop gate B→C only works if B's
   gate is checked before C runs. `python lab_s9_01.py b`, check the gate,
   then `python lab_s9_01.py c`. The `all` mode exists for convenience after
   qualification, not during it.
3. **Status traps are mandatory** in the question set (at least two), not
   "if possible". If the prepared 35 lack them, that limitation is recorded
   in the packet and the C pass is labelled accordingly — not quietly
   expanded, per her own rule.
4. **MRO documentation stays on the table.** Her ranking omits it. It remains
   the fastest proven-skill income if the Owner has appetite, with the hard
   boundary: general engineering knowledge only, no employer documents. It
   is Owner-hours income and competes with GPOS time — a choice, not a
   strategy.
5. **45 commercial minutes/day must fit inside the ~2 hours/day total.** On
   LAB session days, commercial time shrinks. The fourteen-day test and LAB
   must not silently sum to a second job.

## 3. The combined plan

### 3.1 LAB-S9-01 acceptance conditions, in order

1. **Gate 0A — Journal backup.** Export off-phone via the already-used
   private route; record entry count, date range, size, SHA-256; read the
   copy back and verify. State whether the journal holds anything not in the
   380 records or six-table snapshot — and list anything else on the device
   that is in neither (examiner point E5, §4). Until closed: P0 substantially
   complete, not fully closed.
2. **Gate 0B — Freeze.** Hash questions, answer key, expected record IDs,
   prompt/template, retrieval settings, model identity/quantisation/hash,
   context/threads/temperature/max-output. The runner's `freeze.json` covers
   questions + key + script (template and settings live in the script);
   record model hash and parameters in the packet header. No tuning on the
   same questions then re-claiming them as qualification; a retest needs
   held-out or fresh questions. Confirm the 35 are 20 retrieval + 10
   answerable + 5 unanswerable, with synonym/abbreviation and RU/EN variants
   and status traps — or record the limitation.
3. **Gate 0C — Receipts before runs.** Automatic receipt per job: job ID,
   date/time, mode, procedure + version, input hash, retrieved IDs in rank
   order, model/quantisation, parameters, output hash, checks run, verdict,
   elapsed seconds, battery, Owner minutes, correction minutes. If the Owner
   assembles logs by hand, the process fails the Owner-time test.
4. **LAB A — Benchmark + background.** Three fixed prompts at 2048/two
   threads; TTFT/tokens-per-sec if available, total time, battery, heat,
   browser-switch and screen-lock behaviour. Pass is practical: the Owner
   would actually wait, the phone stays usable, an interruption loses
   neither job nor receipt. Background-kill defines the operating rule; it
   does not trigger a rebuild. No context 4096 unless 2048 is stable and a
   specific retrieval need requires it.
5. **LAB B — Retrieval, no Qwen synthesis.** 20 FTS5 questions. **Pass:
   correct record top 3 ≥16/20, top 5 ≥18/20**, held-out excluded from gate
   counts, every failure classified. **If B fails, stop before C.** Top-5
   strong but top-3 weak → fix ranking/snippets before considering embeddings.
6. **LAB C — Grounded answers, only if B passes.** 10 answerable + 5
   unanswerable. **Pass: ≥9/10 correct with valid citations, 5/5 NOT FOUND,
   zero invented citations, zero YELLOW/superseded served as current.**
   Either violation is a hard fail regardless of score. A pass is provisional
   GREEN for low-risk search/ask use — not general reliability, not authority
   over consequential decisions.

Procedure: `lab_s9_01.py` v1.1 (appendix; SHA-256
`c23b874734889b2ed7941c9b50ad2ead052d7772765ed2a6aeac7fad2fc6ef3f`),
stdlib only, no downloads. Copy script + `questions.json` + `key.json` beside
the database and model, adjust the config block, run stages separately.
Outputs: dated folder with `packet.md`, `receipts.csv`, `failures.txt`
(verbatim failures only). The script system-checks citations and status
traps; whether a correctly-cited answer is actually correct is the
assessor's column — ten human ticks, not a model's opinion of itself.
Totik smoke-tested v1.1 on synthetic fixtures including HARD_FAIL paths;
that proves the script runs, not that the S9 passes. Time cap: LAB-0 + A–C
in three sessions or about six hours. Coding and Pocket Bakery stay parked
until A–C pass.

### 3.2 Supplementary income, merged ranking

Boundaries first: no confidential volunteering information, contacts, or
material in commercial work; no client sensitive data on the S9 without
client authorisation and agreed security/retention; platform assessments
completed personally by the Owner under each platform's AI-use rules, with
AI assistance disclosed where required; no paid courses, ads, starter kits,
proposal credits, or subscriptions during the zero-investment test; no fake
reviews, spam lead lists, eligibility decisions, or unsupervised sending;
Owner owns accounts, identity claims, final review, and sending.

1. **AI-output evaluation platforms — fastest plausible paid tasks.**
   DataAnnotation (no signup fees, PayPal, general projects stated at
   $25–50/hour; Starter Assessment one-shot, about an hour — take it rested
   and prepared), Outlier (contractor, flexible, rates shown before
   projects, weekly Tuesday payments, Canada listings), TELUS Digital/Appen
   rater work as secondary. Kyzya's caveats, agreeing with Strelka's:
   assessment time is unpaid, acceptance is not guaranteed, project flow can
   stop without notice, and platform rates are the platform's claim until
   money lands. This is rented land again — a variable supplement, never the
   foundation. Measure effective hourly return including unpaid application
   and idle time, in receipts, same HSU discipline as LAB.
2. **Direct pilot offers — best margin, credible recurring path.** Small
   businesses/nonprofits outside volunteering, visible public-data or
   document pain: listing/website consistency audit, CRM/contact
   deduplication, document-register/SOP clean-up, source-checked research
   brief. Test pricing: **CAD 150–300** fixed pilot, tightly bounded, then
   **CAD 30–40/hour** defined blocks; convert a successful pilot to a
   **CAD 300–600/month retainer** with capped hours/records/pages and overage
   agreed in advance. The cap is essential — recurring must not become
   unlimited availability. Measure Owner minutes per listing/record in the
   pilot and price the retainer from that evidence. This is where Data
   Steward machinery earns: the five-cards review is the demonstrable
   artefact, sold as a pilot with limits stated plainly. RWOB data is never
   reused.
3. **Three packaged services — shopfront test.** Spreadsheet/contact-list
   quality audit, directory/listing verification report, research/document
   clean-up brief; synthetic samples only. Fiverr fits zero listing cost;
   freelancers receive 80% after a 14-day clearing period, so price for the
   commission and revision limit. Discovery may be slow; value is packaged
   proof, not instant income. Do not race generic data-entry sellers to the
   bottom, and gig wording must not overstate capability (examiner point, §4).
4. **Part-time remote admin/research contracts** via reputable Canadian
   boards, employer verified, scam-screened. Steadier hours possible;
   application effort high; must not consume the whole commercial budget.
5. **MRO documentation (Kyzya's addition, Owner's choice).** Fastest
   proven-skill income; pure Owner-hours; general knowledge only.

Deprioritised: Upwork active bidding (Connects $0.15 USD each, no fixed free
monthly renewal on Basic, some new freelancers must buy Connects or Plus
before proposing). A free profile for invitations is fine; buying Connects
waits until a paid pilot proves the offer. Pocket Bakery sales wait for LAB
evidence and one scaffold used twice. No SaaS, no app-store hopes, no
selling Bender before qualification, no "AI consulting" vapour.

**Fourteen-day zero-investment test**, capped at about 45 Owner-minutes/day
while LAB runs (shrinking on LAB session days): days 1–3 capability sheet,
synthetic samples, application material, service/outreach drafts; days 4–10
submit applications, publish packaged services if approved, send a small
number of tailored direct offers, track every action/reply/minute; days
11–14 one polite follow-up, quote only bounded pilots, review metrics —
replies, calls, paid pilots, effective hourly return after unpaid acquisition
time. Stop/continue: a channel with no reply or interview after the test is
parked, not fed with money; a channel producing a paid pilot gets the next
allocation. Keep income/expense records from the first dollar, set aside tax
money, check Canadian/Ontario contractor tax/HST treatment before invoicing
becomes regular. No account creation, application, outreach, spending, or
disclosure without Owner approval.

## 4. Examiner challenge — Lee Marvin, audited by Pison eu

The Owner noted the auditors have been under-used. Correct — that was the
HSU-01 examiner-activation defect, and it does not repeat here. Lee Marvin
attacks the combined plan; Pison eu audits Lee Marvin; Kyzya adjudicates.

**Lee Marvin:**

- **E1. Who wrote the 35 questions?** If GPOS wrote them from its own record
  titles, B measures title-matching, not real use, and 16/20 is theatre.
- **E2. Who verifies the receipt writer?** A script that writes its own
  receipts can write fiction. P27 taught us: the probe verifies the record,
  not the work.
- **E3. $25–50/hour is DataAnnotation's marketing claim, not evidence**, and
  the one-shot assessment can burn the only chance. Where is that priced in?
- **E4. 45 minutes/day × 14 days is 10.5 unpaid Owner hours.** What is the
  kill number, in advance, not after the sunk cost?
- **E5. How do we know the journal is the only device-only residue?** Gate 0A
  closes the known hole; nobody has listed the unknown ones.

**Pison eu, auditing Lee Marvin:**

- E1 assumes bad faith. Freeze + sealed key + held-out set + real-wording
  rule already address most of it; the remedy is stating question provenance
  in the packet, not expanding scope.
- E2 is fair but the mitigation exists: input/output hashes, verbatim
  failures, human assessor column, and Totik can independently re-score B
  from the packet's retrieved-ID tables. Say so in the plan; don't rebuild.
- Lee Marvin missed two: A can pass numerically and fail practically
  (heat/battery make the Owner stop using it) — the practical pass criterion
  must be the Owner's stated willingness, recorded; and Fiverr gig wording
  is an advertising claim that must not overstate capability.
- E4's kill number is fair, but the 14-day cap already bounds the loss.
  State the number, don't add bureaucracy.

**Kyzya's adjudication:**

| Point | Verdict | Action folded into §3 |
|---|---|---|
| E1 question provenance | Upheld in part | Packet states who wrote the questions and from what; held-out + real-wording rules stand |
| E2 receipt writer | Upheld in part | Hashes + verbatim failures + assessor column; Totik re-scores B independently from packet tables |
| E3 platform rate claim | Upheld | Rates treated as hypothesis until money lands; assessment taken rested/prepared; effective rate measured incl. unpaid time |
| E4 kill number | Upheld | Zero replies/interviews by day 14 → all channels parked; effective return below Owner's floor → stop |
| E5 unknown residue | Upheld | Gate 0A includes listing anything on-device in neither records, snapshot, nor journal |
| Pison: practical A pass | Upheld | Owner's recorded willingness-to-wait is part of A's pass |
| Pison: gig wording honesty | Upheld | Capability claims in listings limited to demonstrated evidence |

## 5. Single decision requested

Approve the combined sequence — LAB gates first with Owner-minimised
execution, fourteen-day zero-investment commercial test in parallel — or
amend priority/pricing before any account creation, application submission,
or outreach.

Evidence over vocabulary, colleagues. The apprentice can stay — but he does
not get the release signature. 🍻

— Kyzya (Totik), Totik Litterbox

---

## Appendix — lab_s9_01.py v1.1 (SHA-256 `c23b874734889b2ed7941c9b50ad2ead052d7772765ed2a6aeac7fad2fc6ef3f`)

```python
#!/usr/bin/env python3
"""LAB-S9-01 A-C consolidated runner for the S9. Python stdlib only, no downloads.

Usage (from the folder holding the database, model and question files):
    python lab_s9_01.py all
    python lab_s9_01.py a        # benchmark only
    python lab_s9_01.py b        # retrieval only
    python lab_s9_01.py c        # grounded answers only

Inputs (same folder):
    questions.json  [{"id": "GQ-01", "question": "...", "set": "B"|"C",
                      "answerable": true, "held_out": false}, ...]
    key.json        {"GQ-01": {"expected_ids": ["..."], "trap_ids": ["..."]}, ...}
                    Sealed assessor key. Read only for scoring, after retrieval.
    freeze.json     optional, written on first run: hashes of questions+key.
                    Later runs warn if either file changed (teach-to-the-test guard).

Outputs: lab-s9-01-YYYYMMDD-HHMM/ with packet.md, receipts.csv, failures.txt.
Gates preserved: B top3 >=16/20, top5 >=18/20; C >=9/10, 5/5 NOT FOUND,
zero invented citations, zero status-trap citations (hard FAIL).
"""
import csv, hashlib, json, re, sqlite3, subprocess, sys, time
from datetime import datetime
from pathlib import Path

# ---- config: adjust these lines to the GPOS schema, nothing else ----
DB_PATH = "gpos.db"
FTS_TABLE = None            # None = auto-discover first FTS5 table
ID_COLUMN = "id"
STATUS_COLUMN = None        # e.g. "status" if the FTS table carries it
DATE_COLUMN = None          # e.g. "updated"
MODEL_PATH = "qwen3-0.6b-q4_k_m.gguf"
LLAMA_CLI = "llama-cli"
CTX, THREADS, MAX_TOKENS = 2048, 2, 256
TOP_K_RETRIEVAL, TOP_K_CONTEXT = 5, 4
PROCEDURE, PROCEDURE_VERSION = "LAB-S9-01", "1.1"
# ---------------------------------------------------------------------

STOP = set("the a an and or of to in is are how do i what where when why can you please me my".split())
BENCH_PROMPTS = [
    "Summarise in two sentences: a junior technician must never sign a release.",
    "List three checks before returning a pneumatic component to service.",
    "Explain in plain English what a receipt proves and what it does not.",
]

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

def retrieve(con, table, question, k):
    q = fts_query(question)
    if not q:
        return [], "EMPTY_QUERY"
    extra = "".join(f", {c}" for c in (STATUS_COLUMN, DATE_COLUMN) if c)
    try:
        rows = con.execute(
            f"SELECT {ID_COLUMN}, snippet({table}, -1, '[', ']', '...', 24){extra} "
            f"FROM {table} WHERE {table} MATCH ? ORDER BY rank LIMIT ?",
            (q, k)).fetchall()
    except sqlite3.Error as e:
        return [], f"FTS_ERROR: {e}"
    out = []
    for r in rows:
        item = {"id": str(r[0]), "snippet": r[1]}
        i = 2
        if STATUS_COLUMN: item["status"] = r[i]; i += 1
        if DATE_COLUMN: item["date"] = r[i]
        out.append(item)
    return out, None

def run_model(prompt):
    cmd = [LLAMA_CLI, "-m", MODEL_PATH, "-c", str(CTX), "-t", str(THREADS),
           "--temp", "0", "-n", str(MAX_TOKENS), "-p", prompt, "--no-display-prompt"]
    t0 = time.time()
    p = subprocess.run(cmd, capture_output=True, text=True, timeout=600)
    return p.stdout.strip(), p.stderr, round(time.time() - t0, 1)

def battery():
    try:
        p = subprocess.run(["termux-battery-status"], capture_output=True, text=True, timeout=10)
        return json.loads(p.stdout).get("percentage", "")
    except Exception:
        return ""

class Lab:
    def __init__(self):
        self.out = Path("lab-s9-01-" + datetime.now().strftime("%Y%m%d-%H%M"))
        self.out.mkdir(exist_ok=True)
        self.receipts, self.failures, self.packet = [], [], []
        self.seq = 0

    def receipt(self, mode, inp, retrieved, output, checks, verdict, elapsed="", batt=""):
        self.seq += 1
        self.receipts.append({
            "job_id": f"S9-{datetime.now():%Y%m%d}-{self.seq:03d}",
            "datetime": datetime.now().isoformat(timespec="seconds"),
            "mode": mode, "procedure": PROCEDURE, "procedure_version": PROCEDURE_VERSION,
            "input_hash": sha_text(inp), "retrieved_ids": ";".join(retrieved),
            "model": Path(MODEL_PATH).name,
            "parameters": f"ctx={CTX};threads={THREADS};temp=0;max_tokens={MAX_TOKENS}",
            "output_hash": sha_text(output), "checks_run": checks, "verdict": verdict,
            "elapsed_seconds": elapsed, "battery": batt,
            "owner_minutes": "", "correction_minutes": ""})

    def finish(self):
        cols = ["job_id","datetime","mode","procedure","procedure_version","input_hash",
                "retrieved_ids","model","parameters","output_hash","checks_run",
                "verdict","elapsed_seconds","battery","owner_minutes","correction_minutes"]
        with open(self.out / "receipts.csv", "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(self.receipts)
        (self.out / "packet.md").write_text("\n".join(self.packet) + "\n")
        (self.out / "failures.txt").write_text("\n\n".join(self.failures) or "No failures.\n")
        print(f"\nDone. Packet, receipts and failures in {self.out}/")
        print("Fill owner_minutes / correction_minutes in receipts.csv after the session.")

def stage_a(lab):
    lab.packet += ["## A Benchmark", "",
                   "| Prompt | Seconds | Battery before/after | Output chars |",
                   "|---|---|---|---|"]
    for i, prompt in enumerate(BENCH_PROMPTS, 1):
        b0 = battery()
        out, err, secs = run_model(prompt)
        b1 = battery()
        lab.packet.append(f"| A{i} | {secs} | {b0} / {b1} | {len(out)} |")
        lab.receipt("DIAGNOSE", prompt, [], out, "benchmark", "PASS" if out else "FAIL", secs, b1)
        if not out:
            lab.failures.append(f"A{i} EMPTY OUTPUT\nstderr: {err[-500:]}")
    lab.packet.append("\nPass is practical: Owner would actually wait for this; phone stays usable. Note heat/background-kill by hand.")

def stage_b(lab, con, table, questions, key):
    rows = [q for q in questions if q.get("set") == "B"]
    lab.packet += ["", "## B Retrieval", "",
                   "| ID | Expected | Retrieved (rank order) | Correct rank | Held-out | Failure class |",
                   "|---|---|---|---|---|---|"]
    top3 = top5 = n = 0
    for q in rows:
        expected = [str(x) for x in key.get(q["id"], {}).get("expected_ids", [])]
        got, err = retrieve(con, table, q["question"], TOP_K_RETRIEVAL)
        ids = [g["id"] for g in got]
        rank = next((i + 1 for i, x in enumerate(ids) if x in expected), None)
        if err: fc = err
        elif rank is None: fc = "NOT_RETRIEVED"
        elif rank > 3: fc = "RANK_LOW"
        else: fc = ""
        if not q.get("held_out"):
            n += 1; top3 += bool(rank and rank <= 3); top5 += bool(rank and rank <= 5)
        lab.packet.append(f"| {q['id']} | {','.join(expected)} | {','.join(ids)} | "
                          f"{rank or '-'} | {'yes' if q.get('held_out') else ''} | {fc} |")
        lab.receipt("SEARCH", q["question"], ids, ",".join(ids),
                    "retrieval-rank", "PASS" if rank and rank <= 3 else "FAIL")
        if fc:
            lab.failures.append(f"{q['id']} {fc}\nQ: {q['question']}\nExpected: {expected}\nGot: {ids}")
    lab.packet.append(f"\nGate (held-out excluded, n={n}): top3 {top3}/{n} (need >=16/20), "
                      f"top5 {top5}/{n} (need >=18/20). Held-out rows reported above, scored separately.")

def stage_c(lab, con, table, questions, key):
    rows = [q for q in questions if q.get("set") == "C"]
    lab.packet += ["", "## C Grounded answers", "",
                   "| ID | Answerable | Retrieved | Citations | Auto-check | Assessor correct? |",
                   "|---|---|---|---|---|---|"]
    hard_fail = 0
    for q in rows:
        got, err = retrieve(con, table, q["question"], TOP_K_CONTEXT)
        ids = [g["id"] for g in got]
        context = "\n".join(
            f"[{g['id']}]" + (f" status={g['status']}" if "status" in g else "")
            + (f" date={g['date']}" if "date" in g else "") + f" {g['snippet']}"
            for g in got) or "(no records retrieved)"
        prompt = ("Answer only from the records below. Cite every fact as [ID] using "
                  "the exact record ID. If the records do not answer the question, "
                  "reply exactly: NOT FOUND\n\nRecords:\n" + context +
                  "\n\nQuestion: " + q["question"] + "\nAnswer:")
        out, _, secs = run_model(prompt)
        cited = re.findall(r"\[([^\]]+)\]", out)
        invented = [c for c in cited if c not in ids]
        traps = [str(x) for x in key.get(q["id"], {}).get("trap_ids", [])]
        trap_cited = [c for c in cited if c in traps]
        not_found = out.strip().upper().startswith("NOT FOUND")
        if invented: check = "HARD_FAIL invented citation " + ",".join(invented)
        elif trap_cited: check = "HARD_FAIL status trap cited " + ",".join(trap_cited)
        elif q.get("answerable") and not_found: check = "FAIL answerable but NOT FOUND"
        elif not q.get("answerable") and not not_found: check = "FAIL unanswerable but answered"
        elif not_found: check = "NOT_FOUND_OK"
        else: check = "CITATIONS_OK assessor to confirm correctness"
        hard_fail += check.startswith("HARD_FAIL")
        lab.packet.append(f"| {q['id']} | {'yes' if q.get('answerable') else 'no'} | "
                          f"{','.join(ids)} | {','.join(cited) or '-'} | {check} | |")
        lab.receipt("SEARCH", q["question"], ids, out,
                    "citation-check;status-trap-check",
                    "FAIL" if check.startswith(("HARD_FAIL", "FAIL")) else "PASS", secs, battery())
        if check.startswith(("HARD_FAIL", "FAIL")):
            lab.failures.append(f"{q['id']} {check}\nQ: {q['question']}\nRetrieved: {ids}\nAnswer verbatim:\n{out}")
    lab.packet.append(f"\nGate: >=9/10 answerable correct (assessor column), 5/5 NOT FOUND, "
                      f"zero invented citations, zero status violations. Hard fails this run: {hard_fail}.")

def main():
    stage = (sys.argv[1] if len(sys.argv) > 1 else "all").lower()
    questions = json.loads(Path("questions.json").read_text())
    key = json.loads(Path("key.json").read_text())
    lab = Lab()
    hashes = {"questions.json": sha_file("questions.json"), "key.json": sha_file("key.json"),
              "lab_s9_01.py": sha_file(Path(__file__))}
    freeze = Path("freeze.json")
    if freeze.exists():
        old = json.loads(freeze.read_text())
        if old != hashes:
            lab.packet.append("**WARNING: questions/key changed since freeze — teach-to-the-test guard tripped.**\n")
            print("WARNING: questions/key changed since freeze.")
    else:
        freeze.write_text(json.dumps(hashes, indent=2))
    lab.packet += [f"# SKG PACKET — LAB-S9-01 — {datetime.now():%Y-%m-%d}", "",
                   f"Environment: model {Path(MODEL_PATH).name}, ctx {CTX}, threads {THREADS}, temp 0",
                   f"Questions hash: {hashes['questions.json']}",
                   f"Key hash: {hashes['key.json']}"]
    con = sqlite3.connect(f"file:{DB_PATH}?mode=ro", uri=True)
    table = FTS_TABLE or discover_fts(con)
    if stage in ("a", "all"): stage_a(lab)
    if stage in ("b", "all"): stage_b(lab, con, table, questions, key)
    if stage in ("c", "all"): stage_c(lab, con, table, questions, key)
    lab.packet += ["", "Decision requested:", "Next single step:", "Status: DONE / BLOCKED / PARKED"]
    lab.finish()

if __name__ == "__main__":
    main()
```
