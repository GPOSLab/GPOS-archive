# GPOS ACTOR FACTORY — QA & RELEASE PACK CURRENT

**Date:** 2026-10-02
**State:** 🟢 MANDATORY FOR EVERY NEW ACTOR
**Canonical home:** `/GPOS/Donkeys_Laboratory/ACTOR_QA_RELEASE_HARNESS_CURRENT.md`
**Scope:** Reusable Donkey Lab QA machinery for every future Actor moving from BUILD toward deployment/publication. Actor Factory inherits this harness automatically; individual Actors do not maintain private competing copies.

## Canonical production lane
HUMAN PROBLEM → PULSE CHECK → COMPETITION GAP → GPOS REUSE → SPEC/FREEZE → BUILD → TECHNICAL TEST → QA → SECURITY/ADVERSARIAL → REAL-WORLD VALIDATION → PRIVATE DEPLOY → RELEASE GATE → PUBLICATION → POST-RELEASE CHECK → GPOS BONE SALVAGE → CURRENT UPDATE


## Donkey Lab inheritance rule
- This harness belongs to **Donkey Laboratory** as reusable proving machinery.
- Every future Actor automatically inherits the current harness before any WORKING/PUBLIC promotion.
- Per-Actor tests may add product-specific specimens, but they may not weaken or bypass this baseline.
- A later improved harness supersedes this one through Donkey Lab currentness; Actor projects should point here rather than fork the QA standard.

## Required gates
1. **Spec / frozen baseline** — exact human problem, inputs, outputs, limits, failure behavior, pricing intent, reusable GPOS bones.
2. **Technical test** — normal, edge, negative, malformed, timeout/network, duplicate, empty-result, and cost-bounded cases where applicable.
3. **Data-quality QA** — correctness, dedupe, normalization, evidence/source fields, timestamps, stable IDs, deterministic fields where promised.
4. **Fresh-eyes usability QA** — input schema clarity, defaults, error messages, README, example input/output, mobile-readable Store copy.
5. **Security + adversarial QA** — secrets, SSRF/open-redirect/input abuse, unsafe URL handling, rate/loop/cost abuse, excessive permissions, privacy/data-minimization, platform/TOS boundary.
6. **Proof-layer QA** — BUILD ≠ TESTED ≠ DEPLOYED ≠ RUNTIME-PROVEN ≠ PUBLIC. Keep receipts separate.
7. **Real-world validation** — at least one realistic live specimen before public promotion where feasible; preserve failures and fixes.
8. **Private deploy / smoke** — deploy privately first when supported; verify startup, input, output, dataset/event behavior and cost envelope.
9. **Release gate** — Store title/description, pricing/event model, categories/tags, README, support text, example, version, rollback point, security state.
10. **Post-release check** — public visibility, one bounded live run when appropriate, output proof, error/log review, unexpected cost check.
11. **Support/recovery** — preserve current source/version, rollback/LKG, known limitations, support path, defect log.
12. **GPOS salvage** — extract only proven reusable components; do not contaminate Core with platform-specific junk.
13. **Marusya closeout** — update per-Actor CURRENT, Factory roster/queue, task state, receipts, next action.

## Release crew — smallest useful set, automatically fired
- 🐭 **Jerry** — fresh-eyes usability, seams, confusing inputs/outputs, missing second-step value.
- 🏺 **Gertruda** — provenance, current market/platform rules, source/currentness.
- 🧦 **Dobby** — artifacts, tests, receipts, release files, rollback evidence.
- 🔬 **NDT Guy** — proof-layer separation and interface boundaries.
- 😈 **Scammer** — adversarial/security/abuse cases.
- 🩺 **Maya/Reanimator** — support/recovery/rollback readiness when materially applicable.
- 😏 **Bone Smuggler** — reusable-value appraisal; reject false treasure.
- 📝 **Marusya** — durable CURRENT / handoff / queue / release state.

## Stop conditions
- Weak Pulse Check → HOLD.
- Unresolved security/privacy issue → HOLD.
- Technical tests fail → HOLD.
- Real-world behavior contradicts claimed value → REPAIR or DROP.
- Deployment succeeds but runtime proof is absent → DEPLOYED only, not WORKING.
- Public page exists but live function is unproven → PUBLIC only, not RUNTIME-PROVEN.

## Standard receipt
Every Actor release should leave: source/version identity; Pulse evidence date; test summary; QA summary; security/adversarial summary; deploy receipt; runtime proof; publication proof; cost note; rollback/LKG; GPOS bones salvaged; open defects; next action.

## BONE WATCH
**NO ACTOR LEAVES THE FACTORY NAKED.** Every release carries QA, security, proof receipts, rollback, CURRENT, and a deliberate GPOS-payback decision.

## Bone Watch — Archaeological crew lock
Whenever Actor QA, release work, or post-release review produces a potentially reusable finding, Bone Watch automatically fires the archaeological crew:
- 🏺 Gertruda — provenance, lineage, currentness, and source truth.
- 🐭 Jerry — continuity seams, hidden relationships, and usability/reuse gaps.
- 🧦 Dobby — artifact/evidence retrieval and proof handling.
- 😏 Bone Smuggler — dedupe, reuse-value appraisal, and false-treasure rejection.
- 📝 Marusya joins whenever the finding changes a durable CURRENT, checkpoint, queue, or handoff.

Rule: archaeology supports Bone Watch "just in case" without forcing promotion. A finding may end as reusable Bone, project-local learning, duplicate, contaminated/junk, or `Nothing learned.`

---

## 2026-10-02 — COMMERCIAL FOUNDRY UPSTREAM POINTER
For commercial Actor work, the cross-project commercial home is `/GPOS/Commercial Foundry/`. Actor QA remains owned here in Donkey Laboratory. When QA/release materially changes product proof, publishability, supportability, usage readiness, or reusable bones, propagate the result back to the Actor CURRENT/Factory and then to the Commercial Foundry Product Registry and Market/Money ledger as applicable.


## 2026-10-02 — PARALLEL-MUTATOR / BUILD-DRIFT CHECK
Live Actor #5 validation exposed a real race: two GPOS execution lanes advanced the same working tree during one repair cycle. This is now a standing Actor QA check.

Before source mutation and again immediately before push/release:
1. verify exact project/source target and current local state;
2. verify latest remote Actor build/tag/current receipt;
3. if either changed since the lane began, **HOLD and reconcile** before writing or pushing;
4. one active mutator per source tree; other lanes may inspect/read but must not silently advance the same target;
5. a newer build is not automatically better—qualify its delta before making it LKG.

This is currentness/reliability machinery, not a new department or authority layer.


## 2026-10-02 — METERED DEPENDENCY / BILLING SETTLEMENT CHECK
Actor #5 source replacement adds a standing QA check for future commercial Actors that call paid APIs/Actors:

1. qualify the dependency on the smallest useful real specimen before integration;
2. cap workload in the dependency input and use a platform-level maximum charge when available;
3. record the exact child run ID so cost can be reconciled later;
4. do not trust an immediate `SUCCEEDED` response to mean event billing counters are settled;
5. if the settled receipt is not yet available, expose cost as `PENDING/UNKNOWN`, never as a provisional low number;
6. verify the final child receipt separately during release evidence review;
7. a cheaper dependency still requires provenance/reliability/support review before public release.

This check is now part of Actor QA in Donkey Laboratory. It does not authorize paid expansion beyond the bounded product/release gate.
