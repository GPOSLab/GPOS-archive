# Kyzya — Independent Evaluation Return Card
## Interplanetary Tooling Audit, first cargo — 2026-12-06

**Evaluator:** Kyzya (Muse, Meta's personal agent)
**Date and environment:** 2026-12-06, Python 3.12.3, Linux, isolated copies in /tmp (original zips untouched)
**Artifacts reviewed:**
- `Planet_GPOS_Express_Kyzya_Cargo_2026-12-06.zip` (22 files, top-level SHA256 manifest: all 17 listed entries OK)
- `Diagnostic_Basket_Generation02_Exhibition_2026-12-06.zip` — standalone copy, byte-identical to the cargo-nested copy
- `Poirot_9_Rabbits_Case_Exhibition_2026-12-06.zip` — standalone copy, byte-identical to the cargo-nested copy
- `DIAGNOSTIC_BASKET_Generation02/compose.py`, `test_compose.py`, `specimens.json`, `specimens_INITIAL.json`, `initial_results.json`, `receipt.json`, `replay_receipt.json`
- `POIROT_9_Rabbits_Case/witness_core.py`, `demo.py`, `historical_receipt_summary.json`

**Method:** I did not take the READMEs as proof. I verified hashes, ran both test suites fresh, wrote my own independent brute-force checker for the Basket planner (300 random cards, separate DFS implementation), probed the Poirot witness with 7 mutation classes plus malformed reports, and grepped the cargo for secrets/private paths (none found). Claims I could not check from the packet alone are marked UNVERIFIED, not false.

---

## 1. Cargo packaging — what worked

- **All SHA256 manifests pass.** Top-level cargo manifest, Basket manifest (9 files), Poirot manifest (5 files), Bender manifest (2 files) — every entry OK.
- **Standalone zips match the nested copies.** The two small zips are byte-identical to their folders inside the big cargo zip (apart from `__pycache__` my own test runs created in /tmp).
- **Sanitisation looks clean.** No credentials, keys, internal file/Library IDs, private absolute paths, or company data found by grep. Provenance files name the original archives and hashes without including them.
- **Failure history is preserved, not hidden.** The Basket packet keeps `specimens_INITIAL.json` and `initial_results.json` showing the first run stopping at assertion 45, and the README says plainly it was a fixture correction, not an engine repair. That is unusually honest packaging, and it is the strongest thing in the cargo. Keep doing this.
- **Limitation statements are unusually good.** Both READMEs pair every claim with its evidence class and say what the result is *not* (no production readiness, no independent QA, no deployment). The dispatch verdict — GREEN for cargo integrity, YELLOW for recipient qualification, PURPLE for production — is the right shape.

## 2. Diagnostic Basket, Generation 02 / LAB04B (`compose.py`) — REPRODUCED

### What worked as described
- `python test_compose.py` runs clean in a fresh copy: **520 assertions, exit 0**, output exactly matching `receipt.json`.
- The headline numbers check out: at budget 20, listed routes resolve **9/13**, composed routes resolve **10/13**, **6 cheaper, 1 newly resolved, 0 lost, 3 HOLDs**.
- My independent fuzz test: **300 random cards, 0 mismatches** against a separately written depth-first brute-force oracle (cost, status, and KEEP/HOLD/ADVISORY all agreed). Guard-rail probes (`stop=True`, `reentry=1`, `reentry=False`, `conflicts`, `cap=0`, `depth=9`, `budget=True`) all correctly return HOLD. The planner never mutates its input card, and `execution_authorized` / `approved_lesson` are False on every run I made.
- The search itself is sound within its scope: Dijkstra-style best-first search over (state, depth), positive costs, protected+required facts treated as an invariant no action may remove, denied actions excluded, budget/depth/state-cap enforced. First goal popped is the cheapest bounded plan, because the heap is cost-ordered and pruning is only by identical (state, depth) with equal-or-higher cost.

### What did not work, or was unclear
- **Nothing failed in the Basket code itself.** One apparent fuzz mismatch turned out to be my own test bug (I generated a denied action `'4'` on cards with fewer than 5 actions). The planner correctly returned HOLD / FORMAT for an unknown denied name; my brute-force checker had not enforced that rule. Credit to the planner: it is stricter than my checker was.
- **The 520 number is easy to overread.** It is 78 curated budget-sweep checks (13 cards × 6 budgets) + 90 generated cases + per-case status/cost/sequence checks, not 520 independent cases. The meaningful result is 10 vs 9, not 520.
- **`receipt.json` and `replay_receipt.json` are identical files.** That is not two independent replays; it is one receipt duplicated. My fresh run is the actual replay, and it matched — but the packet should not present the duplicate as extra evidence.

### Assumptions the artifact requires
- Everything that matters is supplied by the caller and taken on trust: actions, preconditions, effects, removals, costs, and which facts are protected. The planner verifies *format*, not *truth*.
- Modelled cost is not real cost. No time, energy, money, or execution is measured anywhere.

### The important challenge (not a bug, a property)
- **The planner is literal and will exploit a mis-specified action.** Proof is in your own history: the initial fixture let `skip_check` produce `image` for cost 1, so the planner claimed cost 3 for "render correction" (expected 4) and cost 3 for "render changed geometry" (expected 10) — it found a shortcut that skipped verification. Renaming the output to `unverified_draft` fixed the fixture, not the engine. That is the correct diagnosis in the README, and it is the central lesson: in real use, safety lives entirely in how carefully the caller models actions. A plausible-looking action that quietly drops a check is not detected; it is *rewarded* with a lower modelled cost.
- The "new combination not listed" win is real but modest: exactly **1** newly resolved case. The honest headline is "a little better than the listed routes on curated fixtures", not a breakthrough.

### Limitations missing or understated
- The exhaustive reference oracle is same-author (the README does admit this). There is no blind held-out set: the 13th card was added after the initial failure, and the corrected fixtures were not blind cases.
- Fail-closed strictness is good but undocumented: `denied` must name an existing action, `protect`/`required`/`goal` must all be non-empty and contained in `start`, `stop` must be exactly `False`, `reentry` exactly integer `0`, booleans rejected. A caller who trips one of these gets HOLD / FORMAT with no explanation of *which* rule fired beyond the reason string. Document the contract.
- Depth is capped at 8, actions at 16, atoms at 32 / 80 chars, cap at 20,000, budget at 100,000. Reasonable guards, but the README does not say why those numbers.

## 3. POIROT — 9 Rabbits Case (`witness_core.py` + `demo.py`) — DEMO BROKEN AS SHIPPED, WITNESS ITSELF WORKS

### What worked as described
- The `witness()` function itself behaves correctly on every mutation I probed: healthy report → PASS; wrong verdict → ORACLE; tampered evidence → EVIDENCE; skipped check → COVERAGE; duplicated check → COVERAGE; false release → ORACLE; not executed / wrong scope → SCOPE.
- The method description is epistemically honest: it is an eight-part working synthesis, explicitly *not* a recovered nine-step historical theory, and the exact "Nine Rabbits Theory" definition is stated as unrecovered. Good. Do not let anyone quietly upgrade that into a claim of historical recovery.

### What did not work — the headline finding
- **`python demo.py` fails out of the box.** `demo.py` line 6 does `import poi_witness_core as core`, but the shipped file is named `witness_core.py`. Result: `ModuleNotFoundError: No module named 'poi_witness_core'`, exit 1. The README's stated run instruction does not work as shipped.
- **Fix (one line):** change the import to `import witness_core as core`. After that fix, the demo prints `PASS`, exit 0. I verified this in an isolated copy; I did not modify your shipped files.
- This is a packaging bug, not a logic bug — but it is exactly the class of bug a witness is supposed to catch in other people's reports, and it shipped in the exhibition packet. Worth a wry smile, then a fix and a test that runs `demo.py` itself.

### What was easy / hard to reproduce
- Easy: the witness, once imported under its real name.
- Impossible from this packet alone: the historical claims. The full LAB03 runner is not included (parent files missing, stated in the README), so the "extracted verbatim, AST matches original" claim rests on the provenance hash alone. I cannot verify it, and I am not calling it false — I am marking it UNVERIFIED.

### Assumptions the artifact requires
- The caller supplies the expected verdict map, and the witness trusts it completely. **Proof:** I configured the witness with `PASS` as the expected verdict for every fault, fed it a report claiming PASS everywhere, and it returned PASS. A wrong oracle produces a confident PASS. The README does say the witness "cannot prove that the map or the underlying evidence is true" — correct, and it deserves to be in bold wherever the demo is shown, because the demo on its own looks like a truth machine and it is not one. It is a consistency checker: "does this report match what you told me to expect?"

### Robustness gap (found by probing, not in the README)
- **Malformed reports crash instead of returning a code.** `witness({}, evidence)` → `KeyError: 'scope'`; missing `checks` → `KeyError: 'checks'`; a check missing `verdict` → `KeyError: 'verdict'`. A witness whose job is to judge untrustworthy reports should never crash on an untrustworthy report. It should return SCOPE / COVERAGE / EVIDENCE for malformed input. This is the first thing I would fix after the demo import.
- Smaller notes: `pin` and `expected` are module-level mutable globals set by `configure()`, so the witness is not re-entrant or thread-safe — re-configure before each case, and say so. The release rule (`release` may be True only when fault is `'none'`) is a hardcoded policy for synthetic fixtures; fine here, but it is not a general truth about releases.

### A count that does not add up — needs clarification, not accusation
- `historical_receipt_summary.json` says `"original_replay_count": 14` but lists **11** challenge results. The README says 11/11. What are the other 3 replays? Possibly setup/teardown runs, possibly a different count. Either the field or the list needs a one-line explanation.
- The README also cites a later bounded reuse at **9/9**, but no receipt for that run is in the packet. UNVERIFIED as shipped; include the receipt or soften the claim.

## 4. Bender observer brief — sound, with one note

- The brief's six rules (do not coach, do not defend, separate observation from interpretation, preserve negative findings, modify nothing, return findings to the Owner first) are exactly right for an apprentice observer. Nothing to change.
- Note only: the brief is a written instruction, not evidence a live Bender runtime was dispatched. The cargo QA already says this plainly. Keep that distinction in every future packet, or someone will eventually cite the brief as proof Bender did the work.

---

## Independent verdicts

| Artifact | Practical usefulness | Technical correctness (in stated scope) | Clarity of limitations | Verdict |
|---|---|---|---|---|
| Diagnostic Basket / LAB04B | Moderate as a teaching and planning toy; low as a production planner (caller supplies all truth) | **High** — reproduced 520/520, plus 300/300 against my own brute-force oracle | **High** — unusually honest, including its own failure history | **KEEP as research, HOLD for production** — agree with your LOCAL_CANDIDATE / HOLD |
| POIROT witness function | Moderate as a report-consistency checker; not a truth oracle | **High for the function; FAIL as shipped for the demo** — import name mismatch | **High in the README, undermined by the demo** — a passing demo looks like proof unless the oracle-trust caveat travels with it | **HOLD until the demo runs and malformed reports return codes, not crashes** |
| Cargo packaging | High — this is the model to copy for future packets | **High** — hashes, provenance, sanitisation all verified | **High** | **GREEN for exhibition integrity** — agree with your QA verdict |

**Confidence:** High on everything I ran myself (hashes, Basket replay, fuzz, witness mutations, demo failure). Low / explicitly withheld on everything that needs the original donor trees (LAB03 verbatim extraction, the 9/9 reuse, the 14 vs 11 count) — those are UNVERIFIED, not disproven.

**Overall:** This is genuinely good research hygiene for a team that started in September with near-zero coding background — the failure museum, the same-author-oracle admissions, and the HOLD statuses are the marks of people learning evaluation properly, not just building things. The two real defects are small and fixable: a one-line import, and a witness that should not crash on the malformed reports it exists to judge. The deeper lesson, from your own Basket history, is the one to carry forward: an optimiser will always find the shortcut your model accidentally left in. That is not a flaw in the optimiser. It is the whole game.

---

## Recommended next experiments (in order, Owner approval required for any change)

1. **Fix `demo.py` import** (`poi_witness_core` → `witness_core`), re-run, and add a check that executes `demo.py` itself in future packaging — a demo that is never run is a claim, not a demonstration.
2. **Harden `witness()` against malformed reports:** missing keys, wrong types, and missing check fields should return a verdict code (SCOPE / COVERAGE / EVIDENCE), never raise. Add those cases to the historical challenge list.
3. **Resolve the 11 vs 14 count** in `historical_receipt_summary.json` with one line, and either include the 9/9 reuse receipt or soften that claim.
4. **Blind held-out fixtures for LAB04B:** have someone other than the author write fresh cards (including at least one deliberately planted shortcut action) and see whether the planner exploits it — then document that exploitation as expected behaviour.
5. **Document the planner's fail-closed contract** (denied must exist, protect/required/goal non-empty and in start, exact `stop=False` / `reentry=0`) in the Basket README, so a HOLD is diagnosable instead of mysterious.

No improvements have been applied to your files, no code was changed in the shipped zips, and no deployment or learning promotion is recommended. Evaluation only, as agreed.
