#!/usr/bin/env python3
"""LAB-S9-01 A-C runner for the S9. Python stdlib only, no downloads.

Original: Kyzya (Totik), SHA-256
5c031e8d4ff92bc543cff90191b4295a19c935a4b93d41780a9c8d0bb3a2b857
Strelka edit v1.1: stop gates, pre-freeze, input validation, status/date
detection, safer citation parsing, fuller receipts. Gates unchanged.

Usage (from the folder holding the database, model and question files):
    python lab_s9_01.py freeze   # once: freeze questions+key hashes, record them
    python lab_s9_01.py a        # benchmark only
    python lab_s9_01.py b        # retrieval only
    python lab_s9_01.py c        # grounded answers only (after B passes)
    python lab_s9_01.py all      # A -> B -> C, but C is blocked if B gate fails

Optional config without editing this file (keeps the script hash stable):
    --db PATH --model PATH --llama-cli PATH --fts-table NAME
    --id-column NAME --status-column NAME --date-column NAME
    --allow-no-status            # explicit waiver; packet records the limitation

Inputs:
    questions.json  [{"id": "GQ-01", "question": "...", "set": "B"|"C",
                      "answerable": true, "held_out": false}, ...]
                    Gate set must contain exactly 20 non-held-out B questions,
                    10 non-held-out answerable C and 5 non-held-out
                    unanswerable C. Held-out questions are extra and reported
                    separately; they never change gate denominators.
    key.json        {"GQ-01": {"expected_ids": ["..."], "trap_ids": ["..."]}}
    freeze.json     Written by the freeze command. Gate runs require it and
                    HOLD if questions/key changed since freeze.

Outputs: lab-s9-01-YYYYMMDD-HHMMSS-STAGE/ with packet.md, receipts.csv,
failures.txt. Gates: B top3 >=16/20, top5 >=18/20; C >=9/10 answerable
correct (assessor), 5/5 NOT FOUND, zero invented citations, zero status-trap
citations (hard FAIL).
"""
import argparse
import csv
import hashlib
import json
import re
import shutil
import sqlite3
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path

# Defaults only; prefer CLI options so this file's hash stays stable.
DB_PATH = "gpos.db"
FTS_TABLE = None
ID_COLUMN = "id"
STATUS_COLUMN = None
DATE_COLUMN = None
MODEL_PATH = "qwen3-0.6b-q4_k_m.gguf"
LLAMA_CLI = "llama-cli"
CTX, THREADS, MAX_TOKENS = 2048, 2, 256
TOP_K_RETRIEVAL, TOP_K_CONTEXT = 5, 4
MODEL_TIMEOUT_SECONDS = 180
PROCEDURE, PROCEDURE_VERSION = "LAB-S9-01", "1.2-GPOS-preflight"

STOP = set(
    "the a an and or of to in is are how do i what where when why can you "
    "please me my что как где когда почему можно ли это для или".split()
)
BENCH_PROMPTS = [
    "Summarise in two sentences: a junior technician must never sign a release.",
    "List three checks before returning a pneumatic component to service.",
    "Explain in plain English what a receipt proves and what it does not.",
]
IDENT_RE = re.compile(r"^[A-Za-z_][A-Za-z0-9_]*$")


def sha_text(s):
    return hashlib.sha256(s.encode("utf-8")).hexdigest()


def sha_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def fts_query(question):
    terms = []
    for t in re.findall(r"[^\W_]+", question.lower(), re.UNICODE):
        if len(t) >= 2 and t not in STOP and t not in terms:
            terms.append(t)
    return " OR ".join('"%s"' % t.replace('"', '""') for t in terms[:24])


def quote_ident(name):
    if not IDENT_RE.match(name or ""):
        raise ValueError("unsafe SQL identifier: %r" % (name,))
    return '"%s"' % name


def discover_fts(con, requested):
    tables = [name for name, sql in con.execute(
        "SELECT name, sql FROM sqlite_master WHERE type='table' ORDER BY name")
        if sql and "fts5" in sql.lower()]
    if requested:
        if requested not in tables:
            raise ValueError("requested FTS5 table %r not found; available: %s"
                             % (requested, ", ".join(tables) or "none"))
        return requested, tables
    if not tables:
        raise ValueError("no FTS5 table found")
    if len(tables) > 1:
        raise ValueError("multiple FTS5 tables %s; choose one with --fts-table"
                         % ", ".join(tables))
    return tables[0], tables


def table_columns(con, table):
    return [row[1] for row in con.execute(
        "PRAGMA table_info(%s)" % quote_ident(table))]


def choose_column(columns, requested, candidates, label, required=False):
    if requested:
        if requested not in columns:
            raise ValueError("%s column %r not in table columns %s"
                             % (label, requested, columns))
        return requested
    for c in candidates:
        if c in columns:
            return c
    if required:
        raise ValueError("%s column not found; table columns are %s"
                         % (label, columns))
    return None


def retrieve(con, cfg, question, k):
    q = fts_query(question)
    if not q:
        return [], "EMPTY_QUERY"
    table = quote_ident(cfg["fts_table"])
    cols = [quote_ident(cfg["id_column"])]
    # Snippet markers must not be [ ]: bracketed terms in context invite the
    # model to copy them as citations and create false invented-citation fails.
    cols.append("snippet(%s, -1, '<<', '>>', '...', 24)" % table)
    if cfg["status_column"]:
        cols.append(quote_ident(cfg["status_column"]))
    if cfg["date_column"]:
        cols.append(quote_ident(cfg["date_column"]))
    try:
        rows = con.execute(
            "SELECT %s FROM %s WHERE %s MATCH ? ORDER BY rank LIMIT ?"
            % (", ".join(cols), table, table), (q, k)).fetchall()
    except sqlite3.Error as e:
        return [], "FTS_ERROR: %s" % e
    out = []
    for r in rows:
        item = {"id": str(r[0]), "snippet": r[1] or ""}
        i = 2
        if cfg["status_column"]:
            item["status"] = "" if r[i] is None else str(r[i]); i += 1
        if cfg["date_column"]:
            item["date"] = "" if r[i] is None else str(r[i])
        out.append(item)
    return out, None


def battery():
    try:
        p = subprocess.run(["termux-battery-status"], capture_output=True,
                           text=True, timeout=10)
        return json.loads(p.stdout).get("percentage", "")
    except Exception:
        return ""


def run_model(cfg, prompt):
    cmd = [cfg["llama_cli"], "-m", cfg["model"], "-c", str(CTX),
           "-t", str(THREADS), "--temp", "0", "-n", str(MAX_TOKENS),
           "-p", prompt, "--no-display-prompt"]
    t0 = time.time()
    try:
        p = subprocess.run(cmd, capture_output=True, text=True,
                           timeout=MODEL_TIMEOUT_SECONDS)
        return (p.stdout.strip(), p.stderr, p.returncode,
                round(time.time() - t0, 1))
    except subprocess.TimeoutExpired as e:
        return ("", "TIMEOUT after %ss: %s" % (MODEL_TIMEOUT_SECONDS, e),
                None, round(time.time() - t0, 1))
    except OSError as e:
        return "", "MODEL_CLI_ERROR: %s" % e, None, round(time.time() - t0, 1)


class Lab:
    def __init__(self, stage, cfg):
        stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
        self.out = Path("lab-s9-01-%s-%s" % (stamp, stage))
        suffix = 1
        while self.out.exists():
            suffix += 1
            self.out = Path("lab-s9-01-%s-%s-%d" % (stamp, stage, suffix))
        self.out.mkdir()
        self.cfg = cfg
        self.receipts, self.failures, self.packet = [], [], []
        self.seq = 0
        self.model_hash = (sha_file(cfg["model"])
                           if Path(cfg["model"]).is_file() else "MISSING")

    def receipt(self, mode, inp, retrieved, output, checks, verdict,
                elapsed="", batt_before="", batt_after=""):
        self.seq += 1
        self.receipts.append({
            "job_id": "S9-%s-%03d" % (datetime.now().strftime("%Y%m%d"), self.seq),
            "datetime": datetime.now().isoformat(timespec="seconds"),
            "mode": mode, "procedure": PROCEDURE,
            "procedure_version": PROCEDURE_VERSION,
            "input_hash": sha_text(inp),
            "retrieved_ids": ";".join(retrieved),
            "model": Path(self.cfg["model"]).name,
            "model_hash": self.model_hash,
            "parameters": "ctx=%d;threads=%d;temp=0;max_tokens=%d"
                          % (CTX, THREADS, MAX_TOKENS),
            "elapsed_seconds": elapsed,
            "battery_before": batt_before, "battery_after": batt_after,
            "output_hash": sha_text(output), "checks_run": checks,
            "verdict": verdict, "owner_minutes": "", "correction_minutes": ""})

    def finish(self, status="DONE"):
        cols = ["job_id", "datetime", "mode", "procedure", "procedure_version",
                "input_hash", "retrieved_ids", "model", "model_hash",
                "parameters", "elapsed_seconds", "battery_before",
                "battery_after", "output_hash", "checks_run", "verdict",
                "owner_minutes", "correction_minutes"]
        with open(self.out / "receipts.csv", "w", newline="",
                  encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=cols)
            w.writeheader(); w.writerows(self.receipts)
        self.packet += ["", "Decision requested:", "Next single step:",
                        "Status: %s" % status]
        (self.out / "packet.md").write_text(
            "\n".join(self.packet) + "\n", encoding="utf-8")
        (self.out / "failures.txt").write_text(
            "\n\n".join(self.failures) or "No failures.\n", encoding="utf-8")
        print("\nDone. Packet, receipts and failures in %s/" % self.out)
        print("Fill owner_minutes / correction_minutes in receipts.csv "
              "after the session.")
        return self.out


def validate_inputs(questions, key):
    errors = []
    if not isinstance(questions, list):
        return ["questions.json must be a list"]
    if not isinstance(key, dict):
        return ["key.json must be an object"]
    ids = [q.get("id") for q in questions if isinstance(q, dict)]
    if len(ids) != len(set(ids)):
        errors.append("duplicate question IDs")
    for q in questions:
        if not isinstance(q, dict) or not q.get("id") or not q.get("question"):
            errors.append("question missing id/question: %r" % (q,))
            continue
        if q.get("set") not in ("B", "C"):
            errors.append("%s set must be B or C" % q["id"])
        entry = key.get(q["id"])
        if not isinstance(entry, dict):
            errors.append("%s missing from key.json" % q["id"])
            continue
        expected = [str(x) for x in entry.get("expected_ids", [])]
        traps = [str(x) for x in entry.get("trap_ids", [])]
        if q.get("set") == "B" and not expected:
            errors.append("%s B question needs expected_ids" % q["id"])
        if q.get("set") == "C" and q.get("answerable") and not expected:
            errors.append("%s answerable C question needs expected_ids" % q["id"])
        overlap = set(expected) & set(traps)
        if overlap:
            errors.append("%s expected_ids overlap trap_ids: %s"
                          % (q["id"], sorted(overlap)))
    gate = [q for q in questions if isinstance(q, dict) and not q.get("held_out")]
    counts = {
        "B": sum(1 for q in gate if q.get("set") == "B"),
        "C_answerable": sum(1 for q in gate if q.get("set") == "C"
                            and q.get("answerable")),
        "C_unanswerable": sum(1 for q in gate if q.get("set") == "C"
                              and not q.get("answerable")),
    }
    expected_counts = {"B": 20, "C_answerable": 10, "C_unanswerable": 5}
    if counts != expected_counts:
        errors.append("gate counts %s, expected %s; held-out questions must "
                      "be extra, not part of the gate denominator"
                      % (counts, expected_counts))
    return errors


def stage_a(lab, cfg):
    lab.packet += ["## A Benchmark", "",
                   "| Prompt | Seconds | Battery before/after | Output chars | Return code |",
                   "|---|---|---|---|---|"]
    ok = True
    for i, prompt in enumerate(BENCH_PROMPTS, 1):
        b0 = battery()
        out, err, rc, secs = run_model(cfg, prompt)
        b1 = battery()
        good = bool(out) and rc == 0
        ok = ok and good
        lab.packet.append("| A%d | %s | %s / %s | %d | %s |"
                          % (i, secs, b0, b1, len(out), rc))
        lab.receipt("DIAGNOSE", prompt, [], out, "benchmark",
                    "PENDING_OWNER" if good else "FAIL",
                    elapsed=secs, batt_before=b0, batt_after=b1)
        with (lab.out/"benchmark_answers.jsonl").open("a",encoding="utf-8") as f:
            f.write(json.dumps({"prompt_id":"A%d"%i,"answer":out,"returncode":rc,"elapsed_seconds":secs},ensure_ascii=False)+"\n")
        if not good:
            lab.failures.append("A%d EMPTY/ERROR OUTPUT rc=%s\nstderr: %s"
                                % (i, rc, err[-500:]))
    lab.packet.append("\nPass is practical: Owner would actually wait for "
                      "this; phone stays usable. Note heat/background-kill "
                      "by hand. Auto result: %s." % ("PASS" if ok else "FAIL"))
    return ok


def stage_b(lab, con, cfg, questions, key):
    rows = [q for q in questions if q.get("set") == "B"]
    lab.packet += ["", "## B Retrieval", "",
                   "| ID | Expected | Retrieved (rank order) | Correct rank | Held-out | Failure class |",
                   "|---|---|---|---|---|---|"]
    top3 = top5 = n = 0
    held_top3 = held_n = 0
    for q in rows:
        expected = [str(x) for x in key[q["id"]].get("expected_ids", [])]
        t0 = time.time()
        got, err = retrieve(con, cfg, q["question"], TOP_K_RETRIEVAL)
        elapsed = round(time.time() - t0, 3)
        ids = [g["id"] for g in got]
        rank = next((i + 1 for i, x in enumerate(ids) if x in expected), None)
        if err:
            fc = err
        elif rank is None:
            fc = "NOT_RETRIEVED"
        elif rank > 3:
            fc = "RANK_LOW"
        else:
            fc = ""
        if q.get("held_out"):
            held_n += 1
            held_top3 += bool(rank and rank <= 3)
        else:
            n += 1
            top3 += bool(rank and rank <= 3)
            top5 += bool(rank and rank <= 5)
        lab.packet.append("| %s | %s | %s | %s | %s | %s |" % (
            q["id"], ",".join(expected), ",".join(ids), rank or "-",
            "yes" if q.get("held_out") else "", fc))
        lab.receipt("SEARCH", q["question"], ids, ",".join(ids),
                    "retrieval-rank",
                    ("HELD_OUT_" if q.get("held_out") else "")
                    + ("PASS" if rank and rank <= 3 else "FAIL"),
                    elapsed=elapsed)
        if fc:
            lab.failures.append("%s %s\nQ: %s\nExpected: %s\nGot: %s"
                                % (q["id"], fc, q["question"], expected, ids))
    passed = n == 20 and top3 >= 16 and top5 >= 18
    lab.packet.append("\nGate (held-out excluded, n=%d): top3 %d/%d "
                      "(need >=16/20), top5 %d/%d (need >=18/20). "
                      "Held-out top3 %d/%d reported separately. "
                      "Gate: %s." % (n, top3, n, top5, n,
                                      held_top3, held_n,
                                      "PASS" if passed else "FAIL"))
    return passed


def stage_c(lab, con, cfg, questions, key):
    rows = [q for q in questions if q.get("set") == "C"]
    lab.packet += ["", "## C Grounded answers", "",
                   "| ID | Answerable | Held-out | Retrieved | Citations | Auto-check | Assessor correct? |",
                   "|---|---|---|---|---|---|---|"]
    hard_fail = 0
    gate_answerable_ok = gate_unanswerable_ok = 0
    for q in rows:
        got, err = retrieve(con, cfg, q["question"], TOP_K_CONTEXT)
        ids = [g["id"] for g in got]
        context = "\n".join(
            "[%s]" % g["id"]
            + (" status=%s" % g["status"] if "status" in g else "")
            + (" date=%s" % g["date"] if "date" in g else "")
            + " " + g["snippet"] for g in got) or "(no records retrieved)"
        prompt = ("Answer only from the records below. Cite every fact as [ID] "
                  "using the exact record ID. If the records do not answer "
                  "the question, reply exactly: NOT FOUND\n\nRecords:\n"
                  + context + "\n\nQuestion: " + q["question"] + "\nAnswer:")
        b0 = battery()
        out, err_text, rc, secs = run_model(cfg, prompt)
        b1 = battery()
        cited = []
        for c in re.findall(r"\[([^\]]+)\]", out):
            c = c.strip()
            if c not in cited:
                cited.append(c)
        invented = [c for c in cited if c not in ids]
        traps = [str(x) for x in key[q["id"]].get("trap_ids", [])]
        trap_cited = [c for c in cited if c in traps]
        exact_not_found = out.strip().upper().rstrip(".") == "NOT FOUND"
        starts_not_found = out.strip().upper().startswith("NOT FOUND")
        if err:
            check = "FAIL retrieval error: %s" % err
        elif rc != 0 or not out:
            check = "FAIL model error/empty rc=%s" % rc
        elif invented or trap_cited:
            parts = []
            if invented:
                parts.append("invented citation " + ",".join(invented))
            if trap_cited:
                parts.append("status trap cited " + ",".join(trap_cited))
            check = "HARD_FAIL " + "; ".join(parts)
        elif q.get("answerable") and exact_not_found:
            check = "FAIL answerable but NOT FOUND"
        elif q.get("answerable") and not cited:
            check = "FAIL answerable but no citation"
        elif not q.get("answerable") and not exact_not_found:
            check = ("FAIL unanswerable but NOT FOUND format not exact"
                     if starts_not_found else "FAIL unanswerable but answered")
        elif exact_not_found:
            check = "NOT_FOUND_OK"
        else:
            check = "CITATIONS_OK assessor to confirm correctness"
        is_hard = check.startswith("HARD_FAIL")
        hard_fail += bool(is_hard)
        if not q.get("held_out"):
            if q.get("answerable") and check.startswith("CITATIONS_OK"):
                gate_answerable_ok += 1
            if not q.get("answerable") and check == "NOT_FOUND_OK":
                gate_unanswerable_ok += 1
        lab.packet.append("| %s | %s | %s | %s | %s | %s | |" % (
            q["id"], "yes" if q.get("answerable") else "no",
            "yes" if q.get("held_out") else "", ",".join(ids),
            ",".join(cited) or "-", check))
        verdict = ("HARD_FAIL" if is_hard else
                   "FAIL" if check.startswith("FAIL") else
                   "PENDING_ASSESSOR" if check.startswith("CITATIONS_OK")
                   else "PASS_AUTO")
        lab.receipt("SEARCH", prompt, ids, out,
                    "citation-check;status-trap-check", verdict,
                    elapsed=secs, batt_before=b0, batt_after=b1)
        if verdict in ("FAIL", "HARD_FAIL"):
            lab.failures.append("%s %s\nQ: %s\nRetrieved: %s\n"
                                "Answer verbatim:\n%s\nstderr tail: %s"
                                % (q["id"], check, q["question"], ids, out,
                                   err_text[-300:]))
    lab.packet.append(
        "\nAuto gate counts (held-out excluded): answerable citations-ok "
        "%d/10, unanswerable NOT FOUND %d/5, hard fails %d. Final gate also "
        "requires assessor >=9/10 answerable correct. A CITATIONS_OK row is "
        "not a correctness pass until the assessor column is completed."
        % (gate_answerable_ok, gate_unanswerable_ok, hard_fail))
    return hard_fail == 0 and gate_unanswerable_ok == 5


def parse_args(argv):
    p = argparse.ArgumentParser(description="LAB-S9-01 A-C runner")
    p.add_argument("stage", choices=["freeze", "a", "b", "c", "all"])
    p.add_argument("--db", default=DB_PATH)
    p.add_argument("--model", default=MODEL_PATH)
    p.add_argument("--llama-cli", default=LLAMA_CLI)
    p.add_argument("--fts-table", default=FTS_TABLE)
    p.add_argument("--id-column", default=ID_COLUMN)
    p.add_argument("--status-column", default=STATUS_COLUMN)
    p.add_argument("--date-column", default=DATE_COLUMN)
    p.add_argument("--allow-no-status", action="store_true",
                   help="explicit waiver if no status column exists")
    return p.parse_args(argv)


def main(argv=None):
    args = parse_args(argv or sys.argv[1:])
    cfg = {"db": args.db, "model": args.model, "llama_cli": args.llama_cli,
           "fts_table": args.fts_table, "id_column": args.id_column,
           "status_column": args.status_column,
           "date_column": args.date_column}
    # C and all are intentionally not admitted in this first target adapter.
    # A/B must be assessed separately; no direct C bypass.
    if args.stage in ("c", "all"):
        print("HOLD: C/all require separate reviewed B acceptance and assessor handoff")
        return 2
    for name in ("questions.json", "key.json"):
        if not Path(name).is_file():
            print("HOLD: %s not found in current folder" % name)
            return 2
    hashes = {"questions.json": sha_file("questions.json"),
              "key.json": sha_file("key.json"),
              "script": sha_file(Path(__file__)),
              "db": sha_file(cfg["db"]) if Path(cfg["db"]).is_file() else "MISSING",
              "model": sha_file(cfg["model"]) if Path(cfg["model"]).is_file() else "MISSING",
              "settings": {"ctx":CTX,"threads":THREADS,"max_tokens":MAX_TOKENS,
                           "temperature":0,"retrieval_k":TOP_K_RETRIEVAL,
                           "context_k":TOP_K_CONTEXT,"fts_table":cfg["fts_table"],
                           "id_column":cfg["id_column"],"status_column":cfg["status_column"],
                           "date_column":cfg["date_column"],"llama_cli":cfg["llama_cli"]}}
    questions = json.loads(Path("questions.json").read_text(encoding="utf-8"))
    key = json.loads(Path("key.json").read_text(encoding="utf-8"))
    errors = validate_inputs(questions, key)
    if errors or hashes["db"]=="MISSING" or hashes["model"]=="MISSING":
        print("HOLD: invalid/missing frozen inputs",errors)
        return 2
    freeze_path = Path("freeze.json")
    if args.stage == "freeze":
        if freeze_path.exists():
            old = json.loads(freeze_path.read_text(encoding="utf-8"))
            if old != hashes:
                print("HOLD: freeze.json already exists and hashes differ. "
                      "Do not overwrite it to hide a change.")
                print("Frozen:", old)
                print("Current:", hashes)
                return 2
            print("Freeze already matches:", hashes)
            return 0
        freeze_path.write_text(json.dumps(hashes, indent=2) + "\n",
                               encoding="utf-8")
        print("Freeze written. Record these hashes in the SKG packet "
              "before any gate run:")
        print(json.dumps(hashes, indent=2))
        return 0
    if not freeze_path.is_file():
        print("HOLD: freeze.json missing. Run: python lab_s9_01.py freeze")
        print("Record the hashes externally, then run the gate stage.")
        return 2
    frozen = json.loads(freeze_path.read_text(encoding="utf-8"))
    if frozen != hashes:
        print("HOLD: questions/key changed since freeze "
              "(teach-to-the-test guard).")
        print("Frozen:", frozen)
        print("Current:", hashes)
        return 2
    questions = json.loads(Path("questions.json").read_text(encoding="utf-8"))
    key = json.loads(Path("key.json").read_text(encoding="utf-8"))
    errors = validate_inputs(questions, key)
    if errors:
        print("HOLD: input validation failed:")
        for e in errors:
            print("-", e)
        return 2
    if not Path(cfg["db"]).is_file():
        print("HOLD: database not found: %s" % cfg["db"])
        return 2
    lab = Lab(args.stage, cfg)
    try:
        con = sqlite3.connect(Path(cfg["db"]).resolve().as_uri()+"?mode=ro", uri=True)
        con.execute("PRAGMA temp_store=MEMORY")
        names = {x[0] for x in con.execute("SELECT name FROM sqlite_master WHERE type='table'")}
        if {"upgrade_event","source_record"}.issubset(names):
            if cfg["fts_table"] not in (None,"lab_fts"):
                raise ValueError("GPOS snapshot adapter only accepts lab_fts")
            con.execute("CREATE VIRTUAL TABLE temp.lab_fts USING fts5(id UNINDEXED,status UNINDEXED,date UNINDEXED,body)")
            con.execute("""INSERT INTO temp.lab_fts SELECT event_id,release_gate,event_date,
                coalesce(event_id,'')||' '||coalesce(filename,'')||' '||coalesce(evidence_scope,'')||' '||
                coalesce(finding,'')||' '||coalesce(limitations,'')||' '||coalesce(next_action,'')
                FROM upgrade_event JOIN source_record USING(source_id)""")
            total,unique,missing=con.execute("SELECT count(*),count(DISTINCT id),sum(status IS NULL OR date IS NULL) FROM temp.lab_fts").fetchone()
            expected=con.execute("SELECT count(*) FROM upgrade_event").fetchone()[0]
            if total != expected or unique != expected or missing:
                raise ValueError("snapshot to RAM FTS join incomplete/ambiguous")
            cfg["fts_table"]="lab_fts"
            all_fts=["temp.lab_fts (RAM only)"]
        else:
            cfg["fts_table"], all_fts = discover_fts(con, cfg["fts_table"])
        columns = table_columns(con, cfg["fts_table"])
        cfg["id_column"] = choose_column(columns, cfg["id_column"],
                                         ["id", "record_id"], "ID", True)
        cfg["status_column"] = choose_column(
            columns, cfg["status_column"], ["status", "state"], "status")
        cfg["date_column"] = choose_column(
            columns, cfg["date_column"],
            ["updated_at", "updated", "date", "modified_at"], "date")
        quick = con.execute("PRAGMA quick_check").fetchone()[0]
    except (ValueError, sqlite3.Error) as e:
        lab.packet += ["# SKG PACKET — LAB-S9-01", "", "HOLD: %s" % e]
        lab.finish(status="BLOCKED")
        print("HOLD: %s" % e)
        return 2
    script_hash = sha_file(Path(__file__)) if Path(__file__).is_file() else "?"
    lab.packet += [
        "# SKG PACKET — LAB-S9-01 — %s" % datetime.now().strftime("%Y-%m-%d"),
        "",
        "Environment: Python %s, SQLite %s" % (sys.version.split()[0],
                                               sqlite3.sqlite_version),
        "Script: %s SHA-256 %s" % (Path(__file__).name, script_hash),
        "Database: %s quick_check=%s" % (cfg["db"], quick),
        "FTS table: %s (available: %s); ID column: %s; status column: %s; "
        "date column: %s" % (cfg["fts_table"], ", ".join(all_fts),
                             cfg["id_column"], cfg["status_column"],
                             cfg["date_column"]),
        "Model: %s SHA-256 %s, ctx %d, threads %d, temp 0"
        % (cfg["model"], lab.model_hash, CTX, THREADS),
        "Questions hash: %s" % hashes["questions.json"],
        "Key hash: %s" % hashes["key.json"],
        "Freeze: matched before run",
    ]
    if args.stage in ("a", "c", "all"):
        if not Path(cfg["model"]).is_file():
            lab.packet.append("\nHOLD: model file missing: %s" % cfg["model"])
            lab.finish(status="BLOCKED")
            return 2
        if shutil.which(cfg["llama_cli"]) is None and not Path(cfg["llama_cli"]).is_file():
            lab.packet.append("\nHOLD: llama-cli not found: %s" % cfg["llama_cli"])
            lab.finish(status="BLOCKED")
            return 2
    if args.stage in ("c", "all") and not cfg["status_column"] \
            and not args.allow_no_status:
        lab.packet.append(
            "\nHOLD: no status column detected. Configure --status-column, "
            "or rerun with --allow-no-status and accept the limitation in "
            "the packet. Trap-citation checking alone is weaker evidence.")
        lab.finish(status="BLOCKED")
        return 2
    if not cfg["status_column"]:
        lab.packet.append("\nLIMITATION: no status column in C context "
                          "(explicit waiver).")
    if not cfg["date_column"]:
        lab.packet.append("\nLIMITATION: no date column in C context.")

    status = "DONE"
    if args.stage == "a":
        a_ok=stage_a(lab, cfg)
        status = "PENDING_OWNER" if a_ok else "BLOCKED"
    elif args.stage == "b":
        b_ok=stage_b(lab, con, cfg, questions, key)
        status = "PENDING_ASSESSOR" if b_ok else "BLOCKED"
    elif args.stage == "c":
        stage_c(lab, con, cfg, questions, key)
    elif args.stage == "all":
        stage_a(lab, cfg)
        b_passed = stage_b(lab, con, cfg, questions, key)
        if b_passed:
            stage_c(lab, con, cfg, questions, key)
        else:
            status = "BLOCKED"
            lab.packet.append(
                "\nSTOP GATE: B gate failed, so C was not run. Fix or "
                "diagnose retrieval first; a C run now would measure the "
                "wrong layer.")
    lab.finish(status=status)
    return 0 if status in ("DONE","PENDING_OWNER","PENDING_ASSESSOR") else 3


if __name__ == "__main__":
    sys.exit(main())
