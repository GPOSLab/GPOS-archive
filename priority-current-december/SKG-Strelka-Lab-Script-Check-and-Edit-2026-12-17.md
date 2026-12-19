# SKG — Strelka Check of Kyzya’s LAB-S9-01 Script

Date: 2026-12-17
Status: Internal SKG laboratory check. Synthetic testing only; no S9 evidence yet.

## Files and hashes

- Received script: `lab_s9_01.py_runner.py`
- Received SHA-256 verified: `5c031e8d4ff92bc543cff90191b4295a19c935a4b93d41780a9c8d0bb3a2b857`
- It is byte-identical to the script embedded in Kyzya’s report appendix.
- Strelka edited copy: `lab_s9_01_strelka_edit.py`
- Edited SHA-256: `ac9d484c9cdbe0eb779d215db1c80c5f18ab1622c7f36c424da46df8149436e6`
- Original preserved unchanged. Kyzya’s authorship and gates preserved.

## Opinion

Kyzya’s script is good workshop engineering: stdlib only, read-only database access, automatic receipts, failure classes, held-out reporting, system-checked citations and hard fails. It is the right shape for the S9.

I would not run the original as gate evidence without procedural controls. The weaknesses are not cosmetic; several can produce a misleading packet or waste Owner time. I therefore edited a copy rather than merely commenting.

## Checks performed

- SHA-256 verification of received script against Kyzya’s stated hash.
- Python compile check: pass.
- Original script run on a synthetic FTS5 fixture for stage B.
- Edited script run end to end on synthetic fixtures with a fake llama-cli:
  - freeze command writes question/key hashes;
  - A benchmark completes;
  - B retrieval gate passes at 20/20 top-3 and 20/20 top-5 on the fixture;
  - held-out question reported separately and excluded from gate denominator;
  - C grounded answers produce citations-ok rows pending assessor and 5/5 NOT FOUND on unanswerable fixture questions;
  - invented citation and status-trap citation produce HARD_FAIL;
  - changed questions after freeze produce HOLD;
  - B gate failure blocks C in `all` mode with STOP GATE packet status.

Synthetic success proves the edited script runs and its guard paths fire. It proves nothing about GPOS data, Qwen behaviour, llama.cpp flags on the S9, heat, battery or Android background behaviour.

## Problems found in the original

1. **`all` ignored the stop gate.** It ran C even if B failed, measuring grounded answers on top of failed retrieval.
2. **Held-out denominator flaw.** With 2 held-out among 20 B questions, the original reported n=18 while still printing “need >=16/20” and “need >=18/20”. Gate denominator must be fixed before the run.
3. **Freeze happened too late and only warned.** First run created freeze.json; later changes warned but continued. A changed test set should HOLD.
4. **Status/date were optional defaults.** If config was not adjusted, status did not ride in the C prompt, leaving trap checking as the only protection.
5. **Snippet markers could create false citations.** FTS5 `snippet()` used `[` and `]` highlight markers, the same bracket form required for citations. A model copying bracketed snippet terms could be hard-failed for invented citations it was effectively handed.
6. **Answerable answers without citations could pass auto-check.** The original checked invented/trap citations and NOT FOUND, but not absence of citation.
7. **NOT FOUND format was loose.** Any answer beginning “NOT FOUND” counted, even with extra claims after it.
8. **C receipts said PASS before assessor correctness.** Citation validity is not answer correctness.
9. **Environment evidence was thin.** Packet lacked script hash, model hash, Python/SQLite versions, database quick-check, FTS table/columns actually used, elapsed time and battery in receipts.
10. **Auto-discovery could choose the wrong FTS table.** First FTS5 table wins silently; ID/status/date columns were assumed.
11. **Model failure handling was weak.** Missing CLI/model, non-zero return codes and stderr were not consistently treated as failures; timeout was 600 seconds per prompt.
12. **Input validation was minimal.** Duplicate IDs, missing key entries, wrong B/C counts and expected/trap overlap could distort gates.

## Edits made in v1.1-strelka-edit

- Added `freeze` command. Gate runs require a pre-existing matching freeze; changed questions/key produce HOLD.
- `all` now runs A → B → C only if B gate passes; otherwise packet records STOP GATE and C is not run.
- Gate counts validated: exactly 20 non-held-out B, 10 non-held-out answerable C, 5 non-held-out unanswerable C. Held-out questions are extra and reported separately.
- Duplicate IDs, missing key entries, missing expected IDs and expected/trap overlap produce HOLD.
- CLI options for database, model, llama-cli, FTS table and ID/status/date columns, so device configuration does not require editing the script and changing its hash.
- Multiple FTS5 tables produce HOLD unless `--fts-table` chooses one. Columns are verified; common status/date column names are auto-detected.
- C holds if no status column is detected, unless `--allow-no-status` explicitly waives it and the packet records the limitation.
- Snippet highlight markers changed from `[ ]` to `<< >>`.
- Answerable C answers must cite; NOT FOUND must be exact; invented and trap citations are reported together as HARD_FAIL.
- C citation-ok receipts are `PENDING_ASSESSOR`, not PASS.
- Receipts add model hash, elapsed seconds and battery before/after. Packet adds script/model/question/key hashes, Python/SQLite versions, database quick-check, FTS table and columns.
- Model timeout reduced to 180 seconds per prompt; missing model/CLI and non-zero return codes are failures/HOLD.
- Output folders include stage and seconds to avoid overwriting same-minute runs.
- UTF-8 handling made explicit for Russian/English material.

## Remaining limits

- The key is still present on the same device for scoring. Blindness remains procedural: packet should state who held the key and confirm operator/model did not inspect it before scoring.
- Retrieval query construction remains simple OR-joined terms. It measures this procedure, not every possible FTS5 strategy.
- Snippet truncation can still remove a decisive qualifier. Assessor review remains necessary.
- Benchmark A still does not measure time to first token, tokens/sec, heat or Android background-kill directly. Those remain hand notes unless GPOS tooling already exposes them.
- Llama-cli flags remain to be proven on the S9 build. If a flag is rejected, adjust one command line and record the new script hash; do not silently treat the run as the same procedure.
- Journal backup, off-phone read-back and start/stop recovery note remain packet evidence items outside this script.

## Recommended S9 commands

From the folder holding database, model, `questions.json` and `key.json`:

```bash
python lab_s9_01.py freeze
python lab_s9_01.py a --db <database> --model <model.gguf>
python lab_s9_01.py b --db <database> --model <model.gguf>
# Strelka adjudicates B before C.
python lab_s9_01.py c --db <database> --model <model.gguf>
```

Add `--fts-table`, `--id-column`, `--status-column` or `--date-column` only if auto-detection does not match the GPOS schema. Record freeze hashes in the SKG packet before gate runs.

## Verdict

Use the edited copy for gate evidence, or use Kyzya’s original only with the same controls applied procedurally. Either way, the S9 still has to produce the evidence. The script is now a better inspector; it is not yet a qualification.
