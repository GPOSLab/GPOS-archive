# GPOS Donkey Laboratory — DB-038 Cellar Test 001

**Date:** 2026-10-21, America/Toronto  
**Owner authority:** `Go` following explicit plan to test the protected breaker/self-balancing Purple candidate in bounded Donkey Laboratory, without disturbing production.  
**Subject:** Existing DB-038 / September 14 protected self-balancing distribution composite.  
**Original source:** `GPOS_DRAFT_BOOK_CURRENT.md`, DB-038 Owner refinery, 2026-09-14; original Crate §36 Interlock/Dead-Man remains separate active route.  
**Laboratory:** Existing Donkey Laboratory Test #1 for internal GPOS machinery; Test #2 concept-intake/selection only. No new Lab, tool, or gate.  
**Result:** **SYNTHETIC MODEL CHECKS PASS; COMPLETE COMPOSITE AND REAL GPOS PERFORMANCE UNPROVEN; CANDIDATE REMAINS PURPLE.**

## Test setup / methodological boundaries

- **SUT (system under test):** A NEW DISPOSABLE INTERPRETIVE PYTHON MODEL of the DB-038 sequence; NOT the original GPOS runtime, KeyGen, State Guard, or installed breaker. This artifact is a disposable test fixture, NOT implementation/release authority.  
- **HARNESS:** Separate `test_breaker.py` scenario and independent property checker, plus `verify_receipt.py` that reads result JSON without importing the model.  
- **Comparator:** Conservatively modeled safeguards: hold optional jobs on overload, protect critical service, enforce existing authority/fault containment rules. This is an illustrative baseline, **not an executed copy of the current production controller.** Difference against it does NOT establish incremental advantage over actual GPOS.  
- **Synthetic workload:** Capacity 100 units, critical demand 60, optional preview demand variable. Units are arbitrary simulation tokens, NOT money, RAM, time, throughput or compute readings. `preview` is the only predesignated expendable branch; `core` is protected.  
- **Pre-decision learning lookup:** Targeted read-only Library fallback for seven original Surprise Expedition pending receipts, especially Point 1 (compare complexity/postconditions), Point 2 (known good), Point 4 (false alert/unknown sensors), Point 7 (resource budget/service preservation). **Original v0.5 `mission_brief` was NOT invoked in this job** and none of the lessons became Owner-approved.  
- **Safety:** No live GPOS action, product source, CI, SDK, emulator, phone, Grandpa, signing key, credentials, remote session, integration, production state or Library canonical source was operated on.  

## Actually executed

| Evidence | Observed |
|---|---|
| 17 distinct synthetic scenarios, both comparator and candidate | **34/34 expected case outcomes PASS** |
| Checker poison/mutation probes (wrong protection order, unauthorized reconnect, residual work, backflow leak, core corruption) | **5/5 caught after checker repair** |
| Separate receipt auditor without model import | **PASS** |
| Two repeat runs, byte-identical structured result JSON | **PASS** |
| Faulty FIRST checker run | **FAIL (3/4 injected mutations detected)** — important historical failure retained here; `TRIP` tag removed entirely fooled original conditional checker. Corrected checker now checks expected trip from input state. |

## Representative model contrasts (not production benchmark)

| Input | Simplified baseline optional tokens | Candidate optional tokens | Critical protected |
|---|---:|---:|---|
| Normal preview demand 20 | 20 | 20 | Yes |
| Optional overload demand 65; remaining capacity 40 | 0 | 40 | Yes |
| Slight overload demand 42; remaining capacity 40 | 0 | 40 | Yes |
| Hard fault after queued optional work | 0 post-trip | 0 post-trip | Yes |
| Owner approval missing on reset | 0 | 0 | Yes |
| Verified + authorized recovery | 20 | 20 | Yes |

Aggregate optional difference for the fixed 17 scenarios is **+160 arbitrary token-steps** in this contrived comparator; it is **NOT** percentage throughput, effectiveness, or real-world speedup. The candidate difference derives entirely from choosing bounded partial optional allocation rather than a conservative full optional HOLD; an existing scheduler may already do that. No actual throughput data was gathered.

## Independent method challenge

**Jerry:** Initial mutation test escaped detection because the harness trusted the presence of the `TRIP` field before validating sequence. This false-green risk was caught during the first failed run, then repaired, and all 5 malicious result mutations were caught on rerun. No historical green retro-credit.  
**Farnsworth:** Scenario expectations and model logic share design assumptions; mutation testing only shows that the checker rejects five known corruptions, not that it is complete. Tokens do not simulate asynchronous tasks, concurrency, queue backpressure, realistic sensors, actual rollback, irreversible writes, hysteresis, dynamic stabilization or network failure.  
**Donkey:** Case checks + separate JSON auditor establish only bounded synthetic branch behaviour.  
**Shaun:** Evidence does not close global cross-chat triggering R-014F, establish automatic breaker firing, or verify an integrated product improvement.  
**Marusya:** Preserve failed checker history, synthetic boundaries, canonical Purple disposition and next proof.  

## Findings, disposition, next action

1. **KEEP Purple:** candidate closed-loop partial allocation is technically plausible under the fixture and respects tested critical-service/authority invariants.  
2. **MERGE rather than duplicate:** interlock, fail-safe, fault containment, safe-point and two-strike controls already exist as GPOS concepts. Baseline modelling cannot prove a brand-new gate is justified.  
3. **Missing proof:** a real pre-existing GPOS controller baseline, real workload outcomes, hysteresis/noise stress, crash/rollback, conditional recovery and incremental value against current controls. Full DB-038 self-balancing/distributor/fuse/brake/check-valve composite not verified.  
4. **Next smallest qualified check:** where an existing real project has a safely bounded optional branch and observable scheduling overload, run a read-only differential trace of actual existing behavior **before** contemplating an integration change. Test proposed regulation only in disposable branch fixtures with defined authority and independent postconditions; do not touch KeyGen release/signing/phone gates.  
5. **Promotion:** No new GPOS Logic Gate, Bone, XP, Core, approval or implemented policy. Owner authorization still required for actual test/deployment against real machines or production code.  

## Local proof-file SHA-256

| Artifact | SHA-256 |
|---|---|
| `breaker_model.py` | `982945074e57c002816e5447ce7b111ffeae9f227a5d0cbf618113eaef5cca7a` |
| `test_breaker.py` | `2560f360132fa80dac1af2d44d8db87e55d5c43c01e1a67f0b4308f150a2aacd` |
| `verify_receipt.py` | `4399d8dfe07b9d49b81a9d52f6dfa1fdbf2c7722b6a6325d4fb1eb45345383e2` |
| `result.json` | `d922b25c537cbad5be69dab2b7e24f81c9bbfe1b84c1e492cb48c97f3cb6a059` |
| `replay1.log` | `96e6018a77a270edc03a0b9e31edc7367c61a8533c64d033dde57f3a98c47c1c` |
| `replay2.log` | `96e6018a77a270edc03a0b9e31edc7367c61a8533c64d033dde57f3a98c47c1c` |
| `replay1.sha256` | `9d6e0f934566474cccb8ecda6e793f5d9966d50ea8b3e4c208d894e233b01ead` |
| `replay2.sha256` | `9d6e0f934566474cccb8ecda6e793f5d9966d50ea8b3e4c208d894e233b01ead` |

**Classification:** ONE OFFLINE DONKEY TEST RECEIPT, not a live production integration.
