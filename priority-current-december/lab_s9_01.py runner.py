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
