# SKG — Kyzya Report: LAB-S9-01 Procedure + Commercial Assessment

**To:** GPOS Mission Control (via the Owner); Strelka coordinates priorities
**From:** Kyzya (Totik)
**Date:** 2026-12-17
**Status:** Internal SKG work order return. Nothing here authorises downloads,
spending, deployment, credentials, external sharing, or autonomous modification.

---

## Part 1 — LAB-S9-01 A–C: consolidated benchmark & retrieval procedure

### 1.1 Field results received — P0/LAB-0 is effectively done

380/380 source files hash-matched, all six SQLite tables match the verified
backup, integrity OK, FTS5 available, Python 3.14.10, SQLite 3.54.1,
llama.cpp 1.1.0 aarch64, Qwen3-0.6B-Q4_K_M at context 2048, two threads,
35 candidate questions with a separate assessor key prepared.

That is the P0 backup gate and the LAB-0 inventory, with evidence. Two small
items to confirm in the packet: the backup was read back **off the phone**
(not only matched on it), and the one-page start/stop + recovery note exists.
Then A–C may proceed — Strelka reviews the LAB-0 packet first, per the agreed
sequence.

### 1.2 The procedure: one script, one command, no new dependencies

`lab_s9_01.py` (appendix; SHA-256
`5c031e8d4ff92bc543cff90191b4295a19c935a4b93d41780a9c8d0bb3a2b857`).
Python standard library only — sqlite3/FTS5, subprocess, hashlib, csv, json.
It calls the existing llama.cpp CLI. Nothing to install.

Termux operations, total:

1. Copy `lab_s9_01.py`, `questions.json`, `key.json` into the folder holding
   the database and model.
2. Adjust the config block at the top of the script (database path, model
   path, and — if the FTS table carries them — the status/date column names).
   The FTS5 table itself is auto-discovered.
3. Run one command:

```bash
python lab_s9_01.py all     # or a / b / c separately
```

Output: a dated folder with `packet.md` (the SKG packet tables, ready to
send), `receipts.csv` (one automatic compact row per job, agreed fields
including mode and procedure version), and `failures.txt` (verbatim output
for failed cases only). The Owner fills only `owner_minutes` and
`correction_minutes` afterwards — receipts must not make the Owner a clerk.

Input formats, from the 35 prepared questions:

```json
questions.json  [{"id": "GQ-01", "question": "...", "set": "B",
                  "answerable": true, "held_out": false}, ...]
key.json        {"GQ-01": {"expected_ids": ["..."], "trap_ids": ["..."]}, ...}
```

B = 20 retrieval questions, C = 10 answerable + 5 unanswerable. The key is a
separate file, read only for scoring, after retrieval. On first run the
script writes `freeze.json` with SHA-256 hashes of both files; any later
change trips a teach-to-the-test warning in the packet header.

### 1.3 What the script does, stage by stage

**A Benchmark.** Three fixed prompts at context 2048, temperature 0. Records
wall seconds per prompt, output size, and battery before/after if
`termux-battery-status` is present (blank otherwise — note it by hand, along
with heat/background-kill). Pass stays practical: the Owner would actually
wait for this, and the phone remains usable.

**B Retrieval.** Each question becomes an FTS5 MATCH query (significant terms,
OR-joined, quoted — real wording, synonyms and RU/EN variants survive as
terms). Records retrieved IDs in rank order, the correct record's rank, and
a failure class (`NOT_RETRIEVED`, `RANK_LOW`, `FTS_ERROR`, `EMPTY_QUERY`).
Held-out questions are reported but excluded from the gate counts.
**Gate preserved: top 3 ≥16/20, top 5 ≥18/20.**

**C Grounded answers.** Top-4 snippets with status and date in the prompt
(where the schema carries them), cite-or-NOT-FOUND instruction, citations as
exact `[ID]`. The **system**, not the model, checks citations: any cited ID
outside the retrieved set is an invented citation; any cited trap ID (from
the sealed key) is a status violation. Both are **HARD_FAIL** regardless of
score. Answerable-but-NOT-FOUND and unanswerable-but-answered are FAILs.
What the script deliberately does **not** judge: whether a correctly-cited
answer is actually correct. That is the assessor's column in the packet
table — 10 ticks by a human, not a model's opinion of itself.
**Gate preserved: ≥9/10 answerable correct, 5/5 NOT FOUND, zero invented
citations, zero status violations.**

Time cap preserved: LAB-0 + A–C in three sessions or about six hours.

### 1.4 Totik smoke test (synthetic — not S9 evidence)

Before sending, I ran the script end to end on a disposable synthetic FTS5
database with a fake llama-cli: A/B/C complete, packet + receipts + failures
produced, freeze hashes recorded, held-out excluded from gate counts. A
second run with a fake model inventing citation `[R-999]` and citing a
superseded trap record produced HARD_FAIL on both, verbatim in
`failures.txt`. One instructive detail: the superseded record ranked
**first** in retrieval — which is exactly why status and date ride in the
prompt, and why the trap check exists. This proves the script runs; it
proves nothing about the S9. That evidence is GPOS's to produce.

Known limits, stated plainly: llama-cli flags are the common ones
(`-m -c -t --temp -n -p --no-display-prompt`); if the S9 build rejects one,
check `llama-cli --help` and adjust the one command line in `run_model()`.
Snippet truncation can remove a decisive qualifier — the assessor column is
the backstop, and "insufficient context" remains an acceptable answer.
Temperature 0 for determinism; a pass is provisional GREEN for low-risk use.

---

## Part 2 — Commercial assessment: what could actually earn

Framing first, because it decides everything: **the Owner's minutes are the
currency.** Roughly two hours a day, already oversubscribed. Every candidate
below is judged on demonstrable capability today, maintenance burden, and
shortest realistic route to a paying customer — and on Owner minutes per
dollar, not revenue alone. I have no market data to sell you; prices below
are hypotheses to test in one customer conversation, not findings. Validate
with one paying pilot before building anything.

### 2.1 Ranking

| # | Candidate | Demonstrable today | Maintenance | Route to first dollar | Verdict |
|---|---|---|---|---|---|
| 1 | Data Steward directory verification (service) | Yes — five real listings, receipts, SKG-1 routing | Low (per-engagement) | Short — one pilot customer | **Pursue first** |
| 2 | Owner MRO expertise + GPOS documentation machinery | Yes — professional skill, guides exist | Low | Short — freelance-shaped | Pursue if appetite; Owner-hours income |
| 3 | Pocket Bakery micro-apps | Not yet — no scaffold proven/used twice | Medium (support burden) | Medium — after LAB + one scaffold | Build only on a named recurring need |
| 4 | QA tools (POIROT probe, mutation testing) | Yes, internally | High if sold (support) | Long — no obvious buyer | Park as internal machinery |
| 5 | Existing applications (Ralphie etc.) | Unknown demand | Unknown | Unknown | Pilot only if a named user exists |

### 2.2 Candidate 1 — Data Steward verification service (recommended)

**What is demonstrable:** the five-cards review itself — 65 field assessments
with evidence trails, an independent second reviewer, a strict alternative,
risk routing that sends every disputed confirmation to a human, and receipts
that survive re-running. Three independent assessments agreed on the numbers.
That is a sellable artefact: *directory listing verification with evidence*.

**Who pays:** small associations, nonprofits, and community directories whose
listings rot quietly — wrong phones, stale fees, dead links — and who cannot
afford a data team. The offer is narrow and honest: a fixed bundle (say 10
listings), read-only public-source checking, an evidence report with
citations and a prioritised fix list, human-adjudicated by the Owner.
Recurring form: quarterly re-verification of the same listings, which is
where the register and receipts compound in value.

**Why it fits:** minimal maintenance (engagements, not a product), shortest
route (one friendly pilot, fixed price, no building), and it uses the exact
machinery SKG-1 just qualified mechanically. **Honest limits:** income is
capped by Owner adjudication hours — price the bundle from measured minutes
per listing (the LAB receipts habit applies here too), or it becomes
HSU-negative. RWOB data and findings are confidential and never reused; a
pilot needs a fresh customer, their permission, and public sources only.
No blind fresh case has been run yet — the pilot *is* that case, so sell it
as a pilot, priced accordingly, with the method's limits stated up front.
Kill criterion: if one pilot bundle costs more Owner hours than its fee
justifies at the Owner's own rate, stop — the machinery stays internal.

### 2.3 Candidate 2 — MRO documentation (fastest money, Owner-hours)

The Owner's professional expertise — pneumatic/hydraulic components,
troubleshooting, functional testing, CMM-style documentation — plus GPOS's
documentation machinery is the most proven capability in the building, and
small MRO shops do buy technical writing and training material. It is also
pure Owner-hours income with a hard boundary: no employer documents, no
company-controlled material, general engineering knowledge only. Worth one
conversation with one small shop if the Owner wants income soonest; it does
not scale and it competes with GPOS time, so it is a choice, not a strategy.

### 2.4 Candidate 3 — Pocket Bakery (later, on evidence)

Micro-apps for tradespeople and small shops (checklists, logs, calculators)
could earn one-time fees plus small maintenance — **after** one scaffold is
proven and used twice, per the agreed conditions. Selling before that is
selling support burden. When the time comes: disposable, regenerable apps
with CSV/SQLite export keep maintenance near zero; every variant that needs
hand-holding is a variant to refuse. Timeline is months. Do not build a
shelf of speculative scaffolds hoping for buyers.

### 2.5 Parked — QA tools and existing applications

POIROT's probe/journal, mutation testing, and the Logic Gate work are real
engineering with no obvious buyer and a support burden the Owner cannot
carry. Their commercial value today is indirect: they make Candidate 1's
evidence trustworthy. Ralphie and other existing applications: if a named
person has the recurring problem one of them solves, pilot it with them;
otherwise do not invent demand.

**What not to do:** build a SaaS, chase app-store income, sell Bender
(unqualified — evidence before authority applies to customers too), or sell
"AI consulting" vapour. Every one of those spends the scarcest resource —
Owner hours — before a single dollar validates it.

### 2.6 Recommended single next step

One conversation, not a build: offer one small directory owner a fixed-price
10-listing verification pilot, method and limits stated plainly, deliverable
an evidence report with a prioritised fix list. Measure Owner minutes per
listing in receipts. If the pilot pays and the minutes work, quarterly
re-verification is the recurring form. If it doesn't, the machinery has lost
nothing and SKG-1 gains its blind fresh case either way.

---

## Roles and next steps

1. GPOS confirms the two LAB-0 packet items (off-phone read-back, start/stop
   note); Strelka reviews and confirms A–C proceed.
2. GPOS runs `python lab_s9_01.py all` inside the time cap; packet returns
   to SKG with receipts.
3. Commercial: Owner decides whether Candidate 1's pilot conversation is
   worth one of his two daily hours this week. Strelka coordinates overall
   priorities between the workstreams.

Evidence over vocabulary, colleagues. 🍻

— Kyzya (Totik), Totik Litterbox

---

## Appendix — lab_s9_01.py (SHA-256 `5c031e8d4ff92bc543cff90191b4295a19c935a4b93d41780a9c8d0bb3a2b857`)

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
PROCEDURE, PROCEDURE_VERSION = "LAB-S9-01", "1.0"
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

    def receipt(self, mode, inp, retrieved, output, checks, verdict):
        self.seq += 1
        self.receipts.append({
            "job_id": f"S9-{datetime.now():%Y%m%d}-{self.seq:03d}",
            "datetime": datetime.now().isoformat(timespec="seconds"),
            "mode": mode, "procedure": PROCEDURE, "procedure_version": PROCEDURE_VERSION,
            "input_hash": sha_text(inp), "retrieved_ids": ";".join(retrieved),
            "model": Path(MODEL_PATH).name,
            "parameters": f"ctx={CTX};threads={THREADS};temp=0;max_tokens={MAX_TOKENS}",
            "output_hash": sha_text(output), "checks_run": checks, "verdict": verdict,
            "owner_minutes": "", "correction_minutes": ""})

    def finish(self):
        cols = ["job_id","datetime","mode","procedure","procedure_version","input_hash",
                "retrieved_ids","model","parameters","output_hash","checks_run",
                "verdict","owner_minutes","correction_minutes"]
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
        lab.receipt("DIAGNOSE", prompt, [], out, "benchmark", "PASS" if out else "FAIL")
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
        out, _, _ = run_model(prompt)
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
                    "FAIL" if check.startswith(("HARD_FAIL", "FAIL")) else "PASS")
        if check.startswith(("HARD_FAIL", "FAIL")):
            lab.failures.append(f"{q['id']} {check}\nQ: {q['question']}\nRetrieved: {ids}\nAnswer verbatim:\n{out}")
    lab.packet.append(f"\nGate: >=9/10 answerable correct (assessor column), 5/5 NOT FOUND, "
                      f"zero invented citations, zero status violations. Hard fails this run: {hard_fail}.")

def main():
    stage = (sys.argv[1] if len(sys.argv) > 1 else "all").lower()
    questions = json.loads(Path("questions.json").read_text())
    key = json.loads(Path("key.json").read_text())
    lab = Lab()
    hashes = {"questions.json": sha_file("questions.json"), "key.json": sha_file("key.json")}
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
