# GPOS Donkey Laboratory — Cellar Test 002: Original Learning v0.5 + TOOL003 Pumpkin

**Owner mission:** “Next” following Donkey Cellar Test 001 (breaker). **Experiment local date:** 2026-10-21 America/Toronto. **Laboratory:** established Donkey Laboratory, **Test #1 GPOS machinery** (not a new Test #2 product idea). **Scope:** read-only original Learning v0.5 and Pumpkin sources, disposable copies, replay and adversarial experiments. **No** Grandpa/phone/network/Android/KeyGen/CI/signing/release/mission-control production edits. **Original R-014F/R-014D stays OPEN.**

## 1. Truth and original source identity

Three EXISTING authentic Library packages were materialized (never edited) and ZIP CRC tested:

| Existing source | Library home | Exact SHA256 |
|---|---|---|
| Seven-expedition v0.5 lab packet | `/GPOS/Donkeys_Laboratory/GPOS_LEARNING_V05_SEVEN_EXPEDITIONS_LAB_2026-10-21.zip` | `84fd98c87226cd8050a69631814c9befec74d15beae6833c32d88216d92840e0` |
| Pumpkin v1.2 CANDIDATE | `/GPOS/Tool Room/TOOL-003 Pumpkin Loop Breaker/TOOL003_Pumpkin_Loop_Breaker_v1.2_CANDIDATE.zip` | `10775dfb9bd5f1fb80bc5f621cb03ef37b19d83c6869fc4c892f9ed1d7bb0203` |
| Pumpkin v2.0 ISOLATED CANDIDATE | `/GPOS/Tool Room/TOOL-003 Pumpkin Loop Breaker/TOOL003_PUMPKIN_v2.0_GUARDED_EXECUTION_ISOLATED_CANDIDATE.zip` | `f0213bbbbe965f5eb639df9ae50bda142b6ff6c1604aeb22a0dfcbc417f0f17c` |

Original nested Learning Runtime v0.5 ZIP SHA256 `edaf72c3f47351bb388763d7e5e60fe79e0c1be1ba313f7ff1a0a13249e53adc`. Original previously imported 7-expedition DB SHA256 `435276dc5a28f59d366bed41fd60281453d046ad90cbde95f0f49a8da04a1b8d` (172,032 bytes). Actual v0.5 engine was used, not an imitation. Its database was used as a disposable copy and preserved byte-identical. Seven lessons PENDING, zero approvals, zero pattern trials. Package manifest 18/18 member sizes and hashes pass; archive CRC passes.

## 2. Pre-action original Learning Runtime call — recorded, including unsuccessful search

**Before inspecting Pumpkin internals:** original `LearningRuntime.mission_brief()` was called on the existing 7-expedition lab DB, with project `GPOS Donkey Laboratory`, query about recovery, repeated failures, stale information and resource budget, and `mission_type="QA"`. It returned **zero experiences** and no lessons. This initial miss is retained in `predecision_original_v05_brief.json` (no retrospective false credit).

The second, focused retrieval pass removed `mission_type` and asked four scoped engineering questions. Original v0.5 returned candidate experience matches. A controlled factorial check then held the **same query and project constant** while changing only `mission_type`:

- `mission_type="QA"`: **0** similar experiences.
- `mission_type=""`: **7** similar experiences for the exact same self-healing query (Point 2 ranked first).
- Original source `mission_brief()` delegates to type-scoped `similar_experiences()`, so this is **expected strict category filtering, but a cross-domain workflow gap** when expedition discoveries need to inform a QA/production mission. Broad search phrasing was **not** established as the cause; the initially tempting interpretation was corrected by experiment.
- Focused source evidence remained candidate-only; 0 Owner approvals, 0 pattern-trial promotions. Do NOT change the engine's documented semantics or remove safety/project/currentness filters. A later integration would need an explicit **bounded global-candidate retrieval alongside task-local retrieval**, with provenance, dedupe, relevance and Owner-pending state.

## 3. Original tool executable regression (real code, not invented benchmark)

| Tool actually run in disposable directory | Executed baseline suite | Result |
|---|---|---|
| Original Learning Runtime v0.5 | `python -m unittest discover -s tests -p test_*.py -v` | **44/44 PASS** |
| Exact preserved Pumpkin v1.2 candidate | `python self_test.py` | **18/18 PASS** |
| Exact preserved Pumpkin v2.0 isolated candidate | `python -m unittest discover -s tests -p test_*.py -v` | **43/43 PASS** |
| Independently written adversarial assertions against original APIs | `python independent_test002.py` | **15/15 PASS** |

The last 15 include deliberate detection of *unsafe acceptance*, not 15 production improvements. All original test logs and the independent reproducible script are in the evidence ZIP. v2 uses synthetic in-memory signing keys inside its own tests; they are NOT Owner keys or production authorization.

## 4. Independent Pumpkin effect / loop challenges

- **v1.2 missing learning/effect receipts:** returns `HOLD_RECOVER`. **PASS.**
- **v1.2 only one of two required effects present:** returns `HOLD_RECOVER`. **PASS.**
- **v1.2 two completely fabricated but nonblank receipt strings:** returns `PASS`. **OBSERVED LIMIT**, not an acceptable independent postcondition! v1.2 README explicitly distinguishes the receipt text assertion from verification of execution.
- **v1.2 unchanged retry of previously failed work:** `HOLD_RECOVER`. **PASS.**
- **v2.0 original preserved v1.2 implementation:** byte-identical. **PASS.**
- **v2.0 absent trusted host:** HOLD. **PASS.**
- **v2.0 fake signature / missing Owner trust:** HOLD. **PASS.**
- **v2.0 missing trusted HOLD flags:** HOLD. **PASS.**
- v2's 43 original isolated regression checks further cover guarded exact-action dispatch, replay reservation and synthetic postcondition tests, but no independent real TOOL006 integration is installed or proven.

## 5. Independent Jerry / Farnsworth / Shaun interpretation

**Jerry — missed-trigger seam:** A recorded lesson may be invisible to a different mission type, even when its content is relevant. A manually supplied assertion receipt can still let v1.2 say PASS. Names, success strings and existence of candidate ZIPs are not evidence of action.

**Farnsworth — checker-of-checker:** The 15-case independent suite validates expected tool behaviour *and reveals a deliberately bad acceptance case*. `15/15 PASS` means the tests detected anticipated outcomes, NOT that the system is safe globally. Original v2 tests are code-level fixtures, not a physical bypass check of an installed dispatcher. No counterfactual production improvement demonstrated.

**Shaun — R-014F:** Retrieving lessons only after this Owner-commanded test is **manual invocation**, not natural unprompted cross-chat recall. No actual ChatGPT startup hook, live GPOS event stream, Grandpa install, Owner identity signer, trusted deployed adapter, or production postcondition observer is proven. RED/OPEN.

**Marusya / Gertruda / Dobby:** Original sources and seven lessons untouched; all previous source paths and exact hashes preserved; work confined to new disposable evidence and this supplementary dated Laboratory receipt.

## 6. Honest verdict / next bounded integration gate

**🟢 LAB-QUALIFIED:** Original Learning v0.5 retrieval and regression, strict-type failure reproduced/correctly explained; v1.2 hold-on-missing receipts and repeat-loop HOLD; v2 guard fail-closed in isolated API tests. Independent 15/15 expectations.

**🟠 MATERIAL SEAMS:** Mission-type filter can suppress useful cross-domain candidate experiences; v1.2 receipt presence is not genuine effect proof. These are well-grounded improvement targets, not authorizations to weaken provenance/approval, deploy a new system or create a new gate.

**🔴 OPEN:** Automatic ChatGPT cross-chat GPOS preflight/learned activation / no bypass, trusted host signer and live production postcondition enforcement; source-only tests cannot establish them. Existing Shaun R-014F remains RED/OPEN.

**🟣 PRESERVE:** Both Pumpkin versions candidates in existing Tool Room, Learning Runtime seven lessons PENDING, original Donkey Cellar Test 001 and its breaker Purple classification, all KeyGen and Owner gates. New gate 0, approved lessons 0, Bone promotions 0, original-source changes 0.

**Smallest next proof:** During a future ordinary authorized GPOS job, retrieve exact project CURRENT first; obtain relevant **task-local plus global/cross-type candidate** learning before material work; verify exact source and evidence; then check whether original Pumpkin actually sees missing required effects rather than trusting a string. Record actual independent postcondition and distinguish explicit/manual trigger from spontaneous natural activation. If no connected runtime can fire automatically, keep R-014F OPEN and use a transparent manual fallback — do not certify cross-chat repair.

**BONE WATCH:** `FOUND BY: Donkey/GPOS` for experimental type-filter diagnosis and spoofed-receipt proof; prior general missing-trigger problem and assertion-vs-effect distinction already exist in R-014F and v1.2 docs. **REUSE/TIGHTEN existing Learning-to-Mission and FIRED-effect disciplines. No new Bone/XP/gate.**

*This is a real isolated test and preserved result, not an installation/automation or release claim.*
