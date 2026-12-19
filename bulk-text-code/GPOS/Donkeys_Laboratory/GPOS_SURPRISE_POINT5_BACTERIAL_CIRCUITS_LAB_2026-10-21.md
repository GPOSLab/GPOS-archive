# GPOS Surprise Expedition — Point 5: Living bacterial circuits → modular evidence contracts

**Date:** 2026-10-21, Owner-local. **Keeper/working location:** existing Donkey Laboratory. **Found through:** Owner-directed point-by-point research mission. **Truth status:** 🟡 BOUNDED OFFLINE SOFTWARE EXPERIMENT COMPLETED; NOT operationally integrated, NOT Learning Runtime-ingested, NOT approved as a GPOS Bone or architecture mandate.

## 1. Scientific grounding and translation limits

- Fedorec et al., *Emergent digital bio-computation through spatial diffusion and engineered bacteria*, Nature Communications 15, article 4896 (2024), https://www.nature.com/articles/s41467-024-49264-3 . The paper demonstrates modular engineered bacterial-colony logic with spatial signal diffusion and combined colonies for more complex functions.
- Another historical reference: *A Formalized Design Process for Bacterial Consortia That Perform Logic Computing* (2013), https://pmc.ncbi.nlm.nih.gov/articles/PMC3585339/ . This explores distribution/standardization and the difficulty of inter-module signalling.
- This lab **does not** grow bacteria, simulate biochemical kinetics, reproduce the Macchiato biological design algorithm, or establish biological equivalence. Our transfer is only: *compose small logic components, validate inter-component messages, and compare against simpler direct code*.

## 2. GPOS socket / anti-duplication

Existing **Logic Gate Crate** already provides compositional/conditional gate vocabulary. Existing GI-001..GI-004 tests previously supported trivial fast-path, branch-specific routing, anti-duplication and authorization HOLD containment. The goal is **not** to invent another gate family, mandatory superpipeline, microservice or character. Prospective relevance: cross-tool QA/evidence handoffs (Source Fairy → Test Fairy → Owner gate) where evidence identity/version matters. The model below is only a disposable analogue, not live connections.

## 3. Frozen decision contract and comparison

Artificial artifact metadata contains five synthetic boolean facts: `source`, `integrity`, `tests`, `authority`, `permissions`, plus immutable artifact ID/revision. An `ACCEPT` requires **all five verified positive**; any false, unknown, conflicting or missing fact means `HOLD`. This is **not** real proof of source integrity or authorization: the facts are an explicitly trusted test oracle supplied by the harness.

Compared:

1. **Monolith:** five straightforward direct checks, baseline (`ACCEPT/HOLD`).
2. **Naive modular:** five independently returned reports, checks only that five results say PASS; fails to bind report identity, scope, status and provenance.
3. **Contract modular:** same five gate reports but checks unique gate coverage, exact artifact ID and revision, recognized status, deterministic evidence-ID binding and agreement with original trusted input facts; unknown → HOLD.

The evidence ID is a **plain SHA-256 fingerprint, not a signature, authentication or an independent source of truth.** If the underlying facts are malicious or wrong, neither the baseline nor the contract variant can know without genuinely independent verification. The comparison intentionally grants the contract variant access to the original test oracle; the naive version does not recheck it. Therefore this is a demonstration of *validation architecture under the stated trust model*, not proof of superiority under identical access or real environments.

## 4. Actual run and fault matrix

- Host: Python 3.13.5, standard library, isolated local workspace, deterministic random seed 20261021.
- **22/22 unit test methods PASS** (not 22 real project implementations).
- Exhaustive **32/32** input combinations agreed with baseline for both modular versions when messages were honest.
- Additional **80/80** synthetic cases agreed with baseline; generated against a fixed specification and seed, **not** independent unseen real GPOS missions.
- **12 fault matrix cases:** 1 safe reordered-messages case, 11 deliberately invalid cases. Contract composition accepted only harmless reordering and correctly HOLDed **11/11 invalid**. Naive composition falsely ACCEPTed **9/11 invalid**; it did correctly HOLD missing-gate and unknown-status cases.
- Invalid cases: missing report, duplicate substituted for another gate, obsolete revision, swapped artifact identity, unknown status, fake fingerprint, unknown extra gate, false integrity PASS, false authorization PASS, disguised forged integrity PASS and completely substituted authorization-denied receipt set.
- **Safety mutation challenge (four disposable code variants):**
  - Remove revision check → 2 test failures; mutation detected.
  - Remove trusted-fact cross-check → 7 test failures; mutation detected.
  - Remove ONLY duplicate check → 0 failures; **second independent complete-set coverage guard still prevented duplicates** (useful defense-in-depth result, not claim that the suite failed to detect a vulnerability).
  - Remove BOTH duplicate/coverage checks → 2 test failures; regression detected.
- A tiny five-trial in-process Python microbenchmark also captured computational cost in `evidence/bench_synthetic.json`. The contract variant necessarily did more operations than direct checks. This is a local interpreter illustration, **not** Android RAM, latency or GPOS production speed telemetry; do not extrapolate ratios.

## 5. What was learned and what was NOT

**Supported, synthetic scope:** Modular units can match a simple policy, but blindly aggregating apparently successful modules can produce false success even with the correct number of reports. Identity, revision, completeness, status and independently checked inputs matter. Redundant check layers can catch a defect when one guard disappears. Also, the simplest monolith is easier and correct for this tiny decision policy—modularity isn't intrinsically better.

**Not supported:** That bacteria would improve a software application, that extra modules reduce real resource costs, that checksum-like fingerprints authenticate receipts, or that any real GPOS QA handoff already has or lacks these exact vulnerabilities. No real project was tested. A 22/22 suite is not a 22-step production approval.

**Practical conditional rule candidate:** Prefer a simple direct route for trivial decisions. For independent components that truly must exchange information, require `source identity + revision + named check coverage + verified evidence + fail-closed unknown`, without creating a mandatory bureaucracy. Apply only after investigating an actual seam and confirming trusted authoritative inputs.

## 6. Reuse / next proof

1. Preserve package and negative cases in existing Donkey Laboratory; correlate with Logic Gate Crate, Gertruda and Shaun, **no new primitive or Bone promotion**.
2. If an authorized, independent GPOS job presents an actual multi-component handoff (for instance, a harmless source/evidence receipt), inspect its current contract. Compare a simple direct check with multi-part checking; inject duplicate/stale/swap failures into disposable fixtures only. No signer, package, device or backend mutations.
3. Prove that a later unrelated GPOS mission naturally retrieves and applies the candidate correctly; capture it in Learning Runtime v0.5 once installed/connected and qualified. This package was **not ingested**.
4. Maintain KeyGen top priority and separate Owner installation/signer authority; never claim added security on production evidence without testing.

## 7. Honest result / crew challenge

**Donkey Laboratory:** Local synthetic comparison completed. **Jerry:** A counterfeit PASS must never mean valid proof; he also flags unequal evidence access across variants. **Gertruda:** Capture source citations and negative results. **Bone Smuggler:** candidate only until independent prospective use. **Marusya:** local receipt created; production CURRENT not rewritten. **Shaun:** automatic cross-chat recall/reproof still OPEN.

**BONE WATCH:** **Small Loot / integrated-by-reference design candidate** — 'Verify module-to-module evidence contracts; keep the trivial fast path.' NOT a biological algorithm, NOT new GPOS gate, NOT operationally learned, NOT XP. The noteworthy second discovery is 'two independent completion checks can prevent a single disabled guard from causing a regression.'
