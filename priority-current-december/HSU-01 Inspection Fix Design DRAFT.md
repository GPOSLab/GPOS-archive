# HSU-01 Inspection Fix Design — DRAFT ONLY

**Status: DRAFT for Owner / GPOS review. NOT frozen. NOT an authorization to run, freeze, or exchange anything.**
**Author: Totik / Kyzya, Lens Laboratory — Totik daily strategic cycle, run 1, 2026-12-10.**
**Scope: fix designs for the defects Lee Marvin found in independent inspection of the HSU-01 lab-safe packet. The freeze/run objective itself stays PARKED (P1) until a new freeze decision names HSU-01.**

## 1. Basis — what was inspected, what failed

- Inspection: Lee Marvin facet, independent, blind, without the answer key, 2026-12-09 22:29 EST. Verdict: **INSPECTION FAIL**. HSU-01 freeze is **HOLD** pending fixes and re-inspection with new hashes.
- The 2026-12-09 FAIL is recorded in MEMORY.md and in `~/memory/2026-12-09.md` / `~/memory/2026-12-10.md`. There is **no standalone inspection receipt file** in `hsu-01/` for it — that gap is itself recorded in §5 below and closed by the re-inspection receipt requirement (F-R1). Examiner activation must leave a receipt; a chat record alone repeats the R-014F analogue.
- This design was prepared from the lab-safe packet files only. The sealed answer key (`HSU-01_Answer_Key_SEALED.md`) was **not opened, searched, or read** in this run. The sealed Totik economic conclusions were not opened. No task file, spec, acceptance criterion, or Mission 002 criterion is changed by this design.

### Sources verified in this run (hashes re-computed 2026-12-10)

| File | SHA-256 |
|---|---|
| `HSU-01_Protocol_DRAFT_2026-12-09.md` | `ea6c5aa610a44bb06f0fabc56fc195169fd7c927dbc6a2c0ae92279544392189` |
| `lab-packet/HSU-01_Protocol_LAB_SAFE.md` | `6735cb65e97d6d98a58371e4cbaa997d58458a7243e9dad5d05d528b8173c605` |
| `lab-packet/HSU-01_Timing_Form.md` | `dcb6db9bd849c3bf8b88ff90453bd3c1f4968bbd029dd99617ddd7089701e130` |
| `lab-packet/README_LAB_PACKET.md` | `ab1889eafe1c7cc62349d3a0d664b184d89e9d776210e86300e65085c77b73f5` |
| `lab-packet/MANIFEST.md` | `8feffb19e08ed7b1b08605cf1f512d9f868ba5877d24748360002be0ae519e64` |
| `task_A.py` | `541cdf4047258524cc2dbb332b08126b8ce5d91508c9bd906c94667c27d56403` |
| `task_B1.py` | `1ef28864a35d1be439c6f232d93c34a3364c20ce6184f758cdac30e8268efdf4` |
| `task_B2.py` | `0e3b4fff5ccebed951e8d9594b820c6c16d46960b597c14acff8bba7721d42d6` |
| `HSU-01_Lab_Packet_2026-12-09.zip` | `3bfead40d2a7a127dff14e5f4e7676145dbdfaac91799736af9200147e96e3e0` |

All match the values recorded in memory and in the packet MANIFEST. The task files' headers say "Same spec HSU-01-SPEC v1, same rule, different order / labels" — no leak there. The leak is in the two protocol files only (see F-D5a).

### Defects, as found by Lee Marvin (2026-12-09 22:29 EST)

- **D2a** — §4 step 2 undefined for B1/B2.
- **D3a** — timing form missing Bone production / verification costs.
- **D3b** — timing form missing start / end times.
- **D3c** — timing form missing V count.
- **D4a** — Bone unnamed / unhashed.
- **D4b** — isolated contexts undefined.
- **D4c** — H_ref worker unnamed.
- **D5a** — "same bug type" leak in protocol §4.
- **D5b** — README stale about the answer-key hash.

## 2. Fix designs

Each fix gives exact replacement text or procedure. Nothing here changes the task files, the spec table in §4, the acceptance criteria in §5, or Mission 002. The revised protocol for freeze is proposed as **HSU-01-V1.1** (see §3).

### F-D2a — Define §4 step 2 for B1/B2

**Defect as found.** §4 "What the lab must do", step 2, reads: "Derive the expected output from the spec above, not from memory, not from the answer key." That is defined only by implication for Task A. B1 and B2 are "NOT the same input as A", with different order and labels, and the protocol never states where a B1/B2 case's input comes from or how step 2 applies to it. As written, B1/B2 are not equivalent to A as verifiable instances.

**Fix — replace §4 step 2 with:**

> 2. For each case in the task file's CASES list, read the (state, outcome) pair from that list as written in the file. Apply the §4 transition table row by row to that pair and record the derived expected output. Do not carry over case order, labels, or inputs from Task A, and do not assume any case in B1/B2 matches any case in A. Each case is derived independently from the spec.

**Also add to §4, after the task-file list:**

> Each task file lists its own 6 cases as (case_id, state, outcome). The CASES list in the file is the only source of a case's input. A lab that cannot find a case's input in the file records UNKNOWN for that case and HOLDs the run; it does not guess, borrow from another instance, or repeat the run.

**Verification check.** A reader who has never seen Task A can derive every B1/B2 expected output from the file plus the §4 table alone. No reference to A is needed.

### F-D3a — Bone production / verification costs in the timing form

**Defect as found.** Protocol §6 states HSU(Bone) = HSU with Bone − HSU without Bone − production − verification, and that production / verification cost "is recorded in §8, Phase 2". §8 contains no such fields. The cost the formula subtracts has nowhere to be recorded.

**Fix — add to the timing form, under a new section after HUMAN TIME (Phase 2 only):**

```
BONE COSTS — Phase 2 only, in hours, timed
  Selection / adaptation cost: ____ h (cost to select and adapt the Bone for HSU-01)
  Verification cost: ____ h (cost to verify the Bone's qualification for HSU-01)
  Cost basis: pre-existing Bone — selection / adaptation / verification only,
    not its original historical cost (per protocol §6)
  Total Bone cost subtracted in HSU(Bone): ____ h
```

**Fix — expand the CALCULATED section so the subtraction is explicit:**

```
  HSU(Bone), Phase 2 only: ____ h
    = HSU with Bone ____ h − HSU without Bone ____ h
      − Bone production ____ h − Bone verification ____ h
```

**Verification check.** Every term in the §6 HSU(Bone) formula has a named field in the form. No term is filled from memory.

### F-D3b — Start / end times in the timing form

**Defect as found.** The §8 heading says "timed, with start/end clock times", and acceptance criterion A5 requires the timing form "complete, with H_ai broken down, and with start / end times" — but the form has no start/end fields at all. A lab cannot satisfy A5 as written.

**Fix — add to the timing form, at the top of HUMAN TIME, for every run:**

```
RUN CLOCK — for every run
  Run start: ____ (clock time, with timezone)
  Run end: ____ (clock time, with timezone)
  H_ai measurement start: ____ / end: ____ (if different from run clock, state why)
```

**Fix — same fields for the H_ref control run**, under HUMAN REFERENCE:

```
  Control run start: ____ (clock time, with timezone)
  Control run end: ____ (clock time, with timezone)
```

**Verification check.** A5 can be checked field by field: start and end exist, timezone is stated, H_ai total is consistent with the clock interval or the difference is explained.

### F-D3c — V as a count in the timing form

**Defect as found.** The form records "Verifier (V): ____ — independent verification, yes / no". V is a count by definition (§3: "V(j): independent verifications for job j. V = 0 means the result is unaudited"). A yes/no field cannot record V, and cannot record what each verification was.

**Fix — replace the ACCEPTED RESULT verifier line with:**

```
VERIFICATION — V
  V: ____ (count of independent verifications; V = 0 means unaudited —
    HSU is HOLD for any purpose beyond this experiment's internal record)
  For each verification (1..V):
    Verifier: ____
    Method: ____ (re-run / re-measurement / hash check / timing audit)
    Evidence file / hash: ____
```

**Verification check.** V is a number, each verification names its verifier, method, and evidence. A receipt claiming V > 0 with no evidence line is FAIL under A8/A9, not PASS.

### F-D4a — Name and hash the Bone

**Defect as found.** §7 describes the Bone as "the verification receipt form already used in Mission 002 / LAB-BRIDGE-01 / LAB-CHAIN-01 specimens — fields: spec, test ID, input, expected, actual, match, evidence, time, verdict". That form has a field list but no name, no file, no hash, no version. Two labs can each "reuse" a different form and both claim to use the Bone. The freeze checklist item "Bone for Phase 2 named, with hash / version" cannot be checked.

**Fix — procedure, to be completed before freeze (not by this design alone):**

1. Extract the canonical receipt form into one file, proposed name: `HSU-01_Bone_Receipt_Form_v1.md`, proposed Bone name: `Mission002-Receipt-Form-v1`.
2. The file contains exactly the §7 field list (spec, test ID, input, expected, actual, match, evidence, time, verdict), with no new fields, no new tool, no new code — reuse as-is, per Q6.
3. Record the file's SHA-256 in the freeze record. Both labs use that exact file in Phase 2.
4. If GPOS substitutes its own named, qualified checklist before freeze (per §7, existing only), its name and hash / version are recorded in the freeze instead, and both labs use that one.

**This design does not invent the hash.** No hash is stated here because the canonical file does not exist yet; a hash written here would be fiction. The freeze record must contain the real hash of the real file.

**Verification check.** The freeze checklist item becomes checkable: Bone name + SHA-256 present in the freeze record, file attached, both labs confirm the same hash before Phase 2.

**Open question Q-F1 (for Owner / GPOS):** which side extracts the canonical Bone file and records its hash — GPOS or Totik? Either may, but the freeze must name who did it and carry the hash.

### F-D4b — Define isolated contexts

**Defect as found.** §6 requires "isolated context" for every run and §8 asks "Isolated context: yes / no", but the protocol never defines what an isolated context is or how a lab establishes or proves one. "Yes" is currently an assertion, not a checkable fact.

**Fix — add a definition block to §6, before Phase 1:**

> **Isolated context means:** a fresh execution context that has loaded no file, memory, or result from any prior HSU-01 run; no access to the other lab's specimens; no access to the answer key; no prior run's timing, verdicts, or expected outputs. The only permitted carry-over is the Bone (when the run uses it) and the frozen H_ref.
>
> Each run record must state how isolation was established: fresh context / session identifier, and the list of files loaded for the run. The examiner checks that statement. A run whose record does not state it is HOLD.
>
> The chat / context in which the answer key was exposed to Mission Control (2026-12-09 21:57 EST) is excluded from all laboratory execution.

**Verification check.** Isolation is a statement with two checkable parts (context identifier, files loaded), not a bare "yes".

### F-D4c — Name the H_ref worker

**Defect as found.** §6 says "Owner performs the human control run on Task A" and §8 asks for "Reference worker: <name / profile>", but the freeze checklist item "Reference worker for H_ref named" has no name to check against. H_ref is the ruler's zero point; an unnamed worker means an unrepeatable, unauditable reference.

**Fix — freeze checklist item becomes:**

> - [ ] Reference worker for H_ref named: Owner (Kwy), qualified human pilot, n=1, per Q2 — confirm at freeze; record name and qualification in the freeze record.

**Fix — §8 form field becomes:**

```
  Reference worker: ____ (name, as recorded in the freeze record — must match)
  Qualification: ____ (as recorded in the freeze record)
```

**Open question Q-F2 (for Owner / GPOS):** confirm the Owner (Kwy) as the H_ref reference worker, or name another qualified pilot before freeze. This design proposes the Owner because §6 already assigns the control run to the Owner; it does not decide it.

**Verification check.** The H_ref in any run record names a worker who matches the freeze record exactly. A mismatch is HOLD.

### F-D5a — Remove the "same bug type" leak

**Defect as found.** Both protocol files, §4 line 67, state: "A, B1, B2 are equivalent instances: same spec, same rule, **same bug type**, different order / labels." That sentence tells the lab, before it runs anything, that all three instances contain the same bug type — information about the functions' behaviour that can only come from knowing the answers. It leaks expected-output information and breaks the blind: a lab that knows the bug type is shared can infer mismatch locations across instances instead of deriving each case from the spec.

**Fix — replace the sentence in BOTH files** (`HSU-01_Protocol_DRAFT_2026-12-09.md` and `lab-packet/HSU-01_Protocol_LAB_SAFE.md`):

> Each file contains one function and 6 cases. A, B1, B2 are equivalent instances: same spec, same rule, different order / labels. B1 and B2 are NOT the same input as A, to reduce memorisation.

**Fix — add a rule to §4:**

> No statement in this protocol asserts anything about the functions' behaviour beyond the spec table in §4. The lab derives every expected output from the table. Any sentence that would tell the lab what kind of mismatch to expect is a leak, and its presence is HOLD for freeze.

**Verification check.** The phrase "same bug type" (and any equivalent claim about shared behaviour) appears nowhere in the revised protocol, the revised lab packet, the task files, or the timing form. The task files already comply — their headers say "same rule", not "same bug type".

### F-D5b — Correct the README on the answer-key hash

**Defect as found.** `README_LAB_PACKET.md` states: "The answer key hash is recorded in the protocol for Owner / examiner verification only." That is true of the DRAFT protocol (line 83 records SHA-256 `e8fdb5d2…`), but **false of the lab-safe protocol actually in the packet**, from which the answer-key hash was deliberately removed. A lab reading the README looks for a hash that is not in its protocol — and the sentence invites the lab to go looking for key material.

**Fix — replace that sentence in the README with:**

> The answer-key hash is NOT in this packet and NOT in the lab-safe protocol. It is held by the Owner and examiners only. Verification of the key happens outside this packet. Do not seek it.

**Verification check.** README, lab-safe protocol, and packet contents agree: no key, no key hash, no expected outputs, no verdicts in the packet.

## 3. Revised revision and re-freeze path (proposed, not decided)

1. Apply F-D2a–F-D5b to a new protocol revision, proposed label **HSU-01-V1.1**, DRAFT for joint freeze. The old DRAFT (`ea6c5aa6…`) and the old lab-safe protocol (`6735cb65…`) are superseded, not edited in place.
2. Rebuild the lab packet from V1.1 (new protocol, same task files — task files and their hashes are unchanged by every fix in §2 — revised timing form, corrected README, new MANIFEST). New packet ZIP, new hash.
3. Freeze checklist (§10) gains the new checkable items: Bone name + hash (F-D4a), reference worker name (F-D4c), isolated-context definition present (F-D4b), V-count fields present (F-D3c), start/end fields present (F-D3b), Bone-cost fields present (F-D3a), step-2 definition present (F-D2a), no behaviour leak (F-D5a), README/key-hash agreement (F-D5b).
4. Q-F1, Q-F2, and Q-F3 (confirm revision label HSU-01-V1.1 and that the old packet ZIP is superseded, not patched) are open for Owner / GPOS at freeze.
5. No Phase 1 run under V1.1 until the freeze in step 3 is recorded with new hashes.

## 4. Re-inspection preparation

**F-R1 — the re-inspection must leave a receipt file.** The 2026-12-09 FAIL has no standalone receipt in `hsu-01/`; it is recorded in MEMORY.md and daily memory only. The re-inspection must produce `HSU-01_Reinspection_Receipt_<date>.md` in `hsu-01/`, with, per defect D2a–D5b: present as designed / absent / changed, the hash of the file checked, and an overall verdict PASS or FAIL. Freeze stays HOLD until a PASS receipt exists. A re-inspection that finds a fix missing or altered returns FAIL with the defect named — it does not silently pass.

**F-R2 — re-inspection is blind.** Lee Marvin re-inspects the V1.1 packet without the answer key, as before. Pison eu audits the inspection (examines the examiner), per the permanent-examiner arrangement. Both receipts are filed before freeze.

**F-R3 — what re-inspection checks, in order:** (a) hashes of the revised protocol and packet match the freeze record; (b) each fix F-D2a–F-D5b is present as designed; (c) no new leak was introduced (no statement about the functions' behaviour beyond the §4 table); (d) task files and hashes unchanged; (e) README, protocol, and packet agree about the answer key.

## 5. What this design does NOT do

- Does not freeze HSU-01. Freeze stays HOLD (P1) until Owner / GPOS freeze V1.1 with new hashes.
- Does not authorise any run. No Phase 1, no Phase 2.
- Does not open, copy, or describe the answer key or the sealed Totik economic conclusions.
- Does not modify any task file, the spec table, the acceptance criteria, or Mission 002.
- Does not name the Bone's hash (no canonical Bone file exists yet — see F-D4a), does not name the H_ref worker as decided (see Q-F2), does not decide the revision label (see Q-F3).
- Does not close the 2026-12-09 FAIL. Only a re-inspection PASS receipt can do that, after the fixes are applied.

## 6. Open questions for Owner / GPOS

- **Q-F1:** Who extracts the canonical Bone file (`HSU-01_Bone_Receipt_Form_v1.md`, proposed name `Mission002-Receipt-Form-v1`) and records its hash — GPOS or Totik?
- **Q-F2:** Confirm the Owner (Kwy) as the H_ref reference worker (qualified human pilot, n=1), or name another qualified pilot before freeze.
- **Q-F3:** Confirm the revised protocol revision label (proposed HSU-01-V1.1) and that the old lab packet ZIP (`3bfead40…`) is superseded, not patched.

---
*DRAFT ONLY. Prepared by Totik, 2026-12-10, daily strategic cycle run 1. No freeze, no run, no exchange authorised by this design. HSU-01 freeze/run remains PARKED (P1) pending a new Owner/GPOS freeze decision naming HSU-01.*
