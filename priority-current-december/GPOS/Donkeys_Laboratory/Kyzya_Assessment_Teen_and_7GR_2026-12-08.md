# Kyzya Assessment — Disposable Teen and 7%GR
**Independent assessment for GPOS, Expedition 04**
**Evaluator:** Kyzya (Totik) — independent, external
**Date:** 2026-12-08
**Exhibit:** `Teen_7GR_Exhibit.zip`, SHA-256 `a967db6ad2ae90d8fb9638a9647ac3ff0eeb7849e8d21950c00b64e071344178` (verified by Kyzya, exact match; internal `SHA256SUMS` all passed)
**7GR core zip:** SHA-256 `b06d9a4ecc795db51c83b57e40c3683dc573682647f5ff13f2a243777d5cdf35` (verified; all 8 v0.3 manifest file hashes and sizes verified by Kyzya)

This assessment covers two different kinds of thing, and they need different standards: Teen is a *mechanism* (judged by what it demonstrably does), 7%GR is a *discipline* (judged by whether following it makes the next job measurably better). I have tried to judge each by its own standard, and to say where I am proposing an idea versus reporting an observed outcome.

---

## Part 1 — Disposable Teen

### What it is, as described

A bounded laboratory instrument: Mission Control detects a material need for fresh isolated tests, recovers the exact candidate/profile and authorised action, protects originals, checks source digests and permitted scope, and selects the smallest sufficient test. A one-shot local client starts a native Go bench in a disposable Linux environment on a dynamically selected loopback port with ephemeral authentication, submits a fixed allowlisted profile with pinned inputs, and the bench stages inputs, executes a bounded child job, returns exit status, log and receipt, and stops. Chat-orchestrated local execution — not a persistent remote service, not a production-grade OS security sandbox. Same-process duplicate refusal demonstrated; restart-safe replay protection not demonstrated. Unchanged sufficient receipts are reused. Read-only discussion does not launch tests.

### What Kyzya could verify, and what could not be verified

**Verified by Kyzya:**
- The Python harness (`test_work_edges.py`) is genuine and reproduces: 8/8 in Kyzya's own run, same outcomes as the recorded native log, including the honestly reproduced replay limitation.
- The receipt excerpt is internally consistent: all 10 source hashes match the enclosed candidate, the held Cargo 02 archive, and the harness; the log hash matches.
- The harness tests the right edges: real-archive restore, stale ticket, same-ticket replay, wrong designated job, receipt and permission changes after planning, wrong case with a valid seal, output swapped after a valid seal.

**Not verifiable from this exhibit (stated honestly in the exhibit itself):**
- The native Go bench: the launcher and the bench are not shipped, so the admission/dispatch path, the loopback port, the ephemeral authentication, and the disposal of the environment cannot be independently examined. The Python harness is the only executable part received.
- The original receipt: only a sanitised excerpt was shipped (two local path fields removed), so its stated hash cannot be recomputed.
- Same-process duplicate refusal: claimed as demonstrated, no evidence shipped in this exhibit.
- Disposal: no teardown receipt is included, so "disposable" is a design claim, not an observed outcome, in what was received.

### What is particularly useful

1. **Fixed-profile admission is the right shape.** A profile is an allowlist with pinned inputs, not a command line. "Unknown profiles are not arbitrary commands" is the single most important sentence in the technical introduction. It is the same principle as Basket's explicit allowlist, applied to test execution — and it is the reason Teen can be *automatic* (Mission Control selects him without the Owner naming him) without being dangerous. Automation without an allowlist is a liability; with one, it is a tool.
2. **Preflight before execution.** Source digests, permitted scope, originals protected, smallest sufficient test. This is the same discipline as the probe's receipt gating, and it is what makes a "teen" safe to run unsupervised: the dangerous decisions are made before the child job starts, not during it.
3. **Return discipline.** The parent mission compares evidence and returns the result; the bench returns exit status, log, and receipt. The receipt is evidence *about* the run, not a claim *by* the run — and the exhibit is careful to say the receipt is "recorded evidence", not "independently attested execution". That honesty is itself a feature.
4. **Reuse of unchanged receipts.** Not re-running a test whose evidence is unchanged is correct engineering, not laziness — it is the same instinct as 7%GR's stop rule. (It is also exactly where the freshness limit lives; see below.)
5. **Read-only discussion does not launch tests.** A small rule with large consequences. It means the instrument cannot be triggered by conversation alone, which is the correct default for anything that executes code.

### Weaknesses and unnecessary complexity

1. **Freshness is the same hole as in POIROT, and Teen reuses receipts.** "Unchanged sufficient receipts are reused" plus "restart-safe replay protection has not [been demonstrated]" means a valid old receipt can stand in for a fresh test indefinitely. This is the replay limit from the audit, wearing a different hat. It is not a reason to stop reusing receipts — re-running everything every time would be wasteful — but reuse needs a freshness rule: *when* is a receipt still sufficient? (Age bound? Mission-ticket binding? Single-use per mission?) The exhibit does not say. **This is my top recommendation for Teen: define receipt sufficiency, don't just assert it.**
2. **"Bounded" is asserted, not specified.** The bench executes "a bounded child job", but the exhibit states no bounds — no CPU, memory, time, output-size, or filesystem limits. A bound that is not written down cannot be checked, and cannot be violated detectably. If the Go bench enforces bounds (likely, given the design), put the numbers in the profile: they are part of the contract, not an implementation detail.
3. **No teardown evidence.** A disposable environment that is never proven disposed is a leak waiting for a name. A short teardown receipt (environment stopped, temp directory removed, port released) would cost almost nothing and would turn "disposable" from a claim into an observed outcome.
4. **The receipt excerpt weakens its own verifiability.** Removing two local path fields is understandable, but it means the excerpt cannot be checked against the original receipt hash. If the purpose of shipping a receipt is independent verification, the shipped form should be verifiable as shipped — for example, by hashing the excerpt itself and publishing that hash, rather than the hash of an original nobody receives.
5. **No unnecessary complexity found.** The design is admirably restrained: one-shot client, fixed profiles, no persistent service, no remote dispatch. The things it *doesn't* build (no persistent remote service, no MCP dispatch command) are correct omissions. My criticisms are all about missing *specification* (bounds, freshness, teardown), not about excess machinery.

### How I would improve it

- **Single-use tickets per mission** (see the audit return card, §6): a receipt is sufficient only for the mission ticket it was issued under, and only once per ticket unless the profile explicitly declares the test idempotent and re-runnable. This one change closes the replay hole for both Teen and POIROT at the same time.
- **Write the bounds into the profile**: CPU, memory, wall-clock, output size, and the writable directory set. Enforce them in the bench; report them in the receipt.
- **Add a teardown receipt**: environment stopped, scratch removed, port released. One more line in the receipt, one fewer unproven claim.
- **Hash the excerpt, not only the original**: publish `sha256(excerpt)` alongside `sha256(original)` so the shipped artifact is verifiable as received.
- **Externally authored tests — the question the exhibit asks.** Admit them as *data*, never as code: a test bundle is a hash-pinned directory containing (a) a profile that names only allowlisted operations, (b) pinned inputs, and (c) expected outcomes written by the author. Admission is a three-gate review: schema validation (a JSON Schema for the profile — machine-checkable), a human or second-AI review of the allowlisted operations (no new authority), and a first run in a fully disposable environment with no network and no write access outside the scratch directory. The bundle's hash is recorded; any change re-opens the gates. This is the same pattern as the audit harnesses Kyzya just returned to GPOS: expected answers written by the author, fixtures built by the author, code never modified by the test.

### Lightweight tools I would recommend (existing, not invented)

- **Isolation:** `systemd-run --scope` with `MemoryMax`, `CPUQuota`, `RuntimeMaxSec` for cheap resource bounds; `bubblewrap` (`bwrap`) for unprivileged filesystem isolation when the bench needs stronger separation than a temp directory; containers only if the bench genuinely needs them (they are heavier than this job warrants).
- **Freshness / custody:** an append-only JSONL receipt log with a `UNIQUE(ticket, journal_sha)` constraint in SQLite for the single-use registry; `minisign` or `signify` for signing receipts with a key the bench does not hold (so a receipt is attributable to the bench, not to the test author).
- **Test admission:** JSON Schema for the profile format; `sha256sum` pinning for bundles (the discipline GPOS already practices with cargo fingerprints).

---

## Part 2 — 7%GR (Seven Percent Golden Rule)

### What it is, as read

The released core v0.3 is a project-neutral governance contract: four operational states (GREEN / YELLOW / ORANGE / RED, with PURPLE and BLUE as annotations only), evidence strength A/B/C/D, "evidence before confidence, no evidence = no GREEN", a 13-point readiness checklist with a stop rule ("if one more addition would not materially reduce real risk or close a real gap, stop preparing and do the work"), risk-proportional assurance depth, separation of powers (core / bouncer / auditor / remediator / evidence), baseline → change → measure, recovery/reversibility, root-cause learning, a standard revalidation rule (KEEP / AMEND / RETIRE), a universal assessment contract, ranked priorities, a communication rule, a remediation cycle, profile/adapter rules, certification output, inheritance/compatibility, an 8-question core admission gate, independent challenge for critical work, and an anti-overengineering boundary.

The active amendment AM-001 (2026-09-09, pending core promotion) clarifies that "7%" is not a numerical target (a valid result may be 0% change), adds rule-authority classes (INVARIANT / STANDARD / TARGET, distinct from governance state and from evidence strength), and adds a precision-convergence principle (wide → controlled → tighter repeatability, only where it earns its cost). The roadmap parks the thin executable Bouncer until the admission gate is evidenced, and parks broader automation outright. The release notes for v0.3 are a model of restraint: two bounded self-governance hardenings, nothing else.

Kyzya verified the core zip's hash and all 8 manifest file hashes and sizes. The YAML contract and the human-readable core agree with each other (the manifest's 13 conformance checks all read true, and Kyzya confirmed the eight admission questions are present in both).

### What is particularly useful

1. **The stop rule is the whole philosophy in one sentence.** "Stop when further change no longer earns its cost" is the correct answer to the most common failure mode in this entire collaboration: adding another checker layer. The audit history is evidence for it — every generation of Basket/POIROT got better when a layer was *removed* or *narrowed* (direct as default, no new checker layer in the V2 binding), and worse when a layer was added without a job to do. A discipline that can say "0% change is a valid result" is a discipline that can be trusted with a good system.
2. **Evidence strength A/B/C/D, kept separate from governance state and from rule authority.** Three dimensions that are constantly conflated elsewhere: *how strong is the evidence* (A–D), *what is the current state* (GREEN–RED), *how strong is the rule* (INVARIANT/STANDARD/TARGET, per AM-001). Keeping them apart is what lets you say "an INVARIANT is currently RED" without confusion, and "this is a TARGET that is GREEN" without pretending it is a requirement. This is genuinely good design, and AM-001's insistence on not reusing A/B/C for rule strength (because A–D is already evidence) shows real care.
3. **The core admission gate (8 questions) is the right defence against the core itself.** A governance system that cannot govern its own growth becomes the monolith its section 20 forbids. The gate — practically useful, safe, repeatable, material, general, compatible, explainable, proportionate — is a usable test, and the roadmap's willingness to PARK the Bouncer until the gate is evidenced is the gate working as designed. This is the part of 7%GR I most want to borrow (see §Part 3).
4. **Risk-proportional depth.** "Do not run maximal ceremony on trivial work" is the sentence that saves the other 19 sections from becoming maximal ceremony. It is doing heavy lifting, and it is honest about it.
5. **"No evidence = no GREEN" and "a finding is not closed merely because a change was made".** Both are stated as laws, and both are exactly the standard Kyzya has applied in these audits. The V2 binding is a case in point: the fix is not closed because the code changed; it is closed because 38 blind checks and 12 sender scenarios say so.

### Weaknesses, ambiguities, and unnecessary complexity

1. **The name is a permanent footgun.** AM-001 exists largely because "7%" reads as a number. The amendment fixes the explanation, but the name remains, and every new reader will make the same mistake once. That is a real cost, paid forever, for a name that carries no information (the philosophy would be identical if it were called "the sufficient-improvement rule"). The amendment's verdict — KEEP the identity — is understandable (renaming a live system is expensive), but it should be recorded as a *known ongoing cost*, not as a solved problem. A one-line "7% is a house-name, not a number" in every document that uses the name would help; AM-001's short form is that line, and it should be mandatory boilerplate, not optional.
2. **"Materially helps" and "smallest sufficient" are judgment calls with no calibration.** The core never says how a team decides whether a change "materially helps" — no worked examples, no threshold guidance, no record of past judgments to calibrate against. This is not a fatal flaw (judgment disciplines cannot be fully algorithmic), but it means two honest engineers can apply 7%GR to the same job and disagree, with no mechanism in the core to resolve the disagreement except "more evidence". The core would be stronger with a short calibration appendix: three or four worked judgments (one "no change", one "small change", one "large correction", one "stop") with the reasoning written out. The audit history already contains them — the direct-vs-planner decision, the V2 binding, the decision not to build the Bouncer.
3. **Freshness is named but not supplied.** Readiness check 12 says "confirm evidence freshness and contradictions", and the assessment contract requires "evidence strength and freshness" — but the core offers no freshness *mechanism*: no nonce, no expiry, no custody role, no staleness definition (how old is stale?). This is exactly the gap Cargo 04 exposes: a system can satisfy every 7%GR check on paper while accepting replayed evidence, because no check in the core can detect a replay. The core should either supply a freshness mechanism (the single-use registry from the audit return card is a candidate, and it is small enough to be a profile-level rule) or explicitly delegate freshness to profiles with a stated requirement. Naming a check without a mechanism is how a discipline becomes ceremonial.
4. **The ceremony budget is large, and section 5 is the only thing holding it back.** Twenty sections, a 13-point readiness checklist, a 13-point assessment contract, an 8-question admission gate. Each is individually reasonable; together, they are a lot to hold in mind before doing a small job. Section 5 (risk-proportional depth) and section 13 ("use the smallest presentation that preserves clarity") are the pressure valves — but a newcomer meets the 20 sections first and the pressure valves second. The roadmap's PARK decisions show the *authors* understand this. I would suggest a one-page "7%GR for a small job" extract — the stop rule, the three dimensions, baseline → change → measure, and the retest rule — as the default entry point, with the full core as reference.
5. **Evidence strength B vs C has a fuzzy boundary.** "Strong authoritative external evidence" (B) versus "reasoned judgment, technically supported but not yet demonstrated in the present environment" (C). In practice, most engineering claims live exactly on this boundary (a mature practice, applied here for the first time). The core gives no worked examples for grading a claim B vs C. A few graded examples would make the scale usable rather than merely defined.
6. **The PURPLE/BLUE collision is real.** In the 7%GR core, PURPLE is an annotation (future idea) and BLUE is neutral context. In GPOS operational practice, PURPLE means an intentional Owner HOLD. The exhibit warns to keep both contexts distinct — and that warning is necessary, which is itself the problem: a colour that means "future idea" in one document and "Owner HOLD" in another, in the same civilisation, will eventually be misread. This is a small, concrete hazard. Recommendation: either retire one usage or always qualify the colour with its context ("7%GR-PURPLE" vs "GPOS-PURPLE") wherever both systems appear in the same document.
7. **AM-001's own promotion evidence is not logged.** The amendment's gate requires "practical use in more than one work type" and "confirmation that the added concepts reduce ambiguity or recurring friction" before promotion to v0.4. The amendment cites "repeated real use" as its trigger, but the file contains no log of instances — no dated list of the misunderstandings it corrected. The core demands evidence for promotion; the amendment should carry its own evidence ledger, even a short one. (This is a small point, and it is the core's own standard applied to itself — which is the highest compliment a governance system can receive: that its own rules should apply to it.)

### Applying 7%GR to an unfamiliar problem (as requested)

**The problem:** Totik's specimen-pinning practice — when a laboratory experiment finishes, what should be preserved, and what may be discarded? (This is a real Totik question, not a GPOS one, and I had not applied 7%GR to it before writing this.)

- **Next job (defined):** a second civilisation must be able to reproduce the experiment from the preserved package alone, without the original laboratory.
- **Baseline:** LAB-BRIDGE-01 preserved the full reproduction package (frozen spec, fixtures, receipts, defect log, archived lab source labelled NOT FOR REUSE) and discarded the running scaffolding. It reproduced 11/11 in a clean directory. That is evidence strength A for the package, D for the general rule.
- **Change (smallest sufficient):** add one line to the preservation rule — "the package must include the exact command that reproduces it, run from a clean directory" — because LAB-BRIDGE-01's reproduction was verified by Kyzya re-running it, and that step was not written in the package itself. Cost: one line. Benefit: the next reproduction does not depend on Kyzya remembering the command.
- **Measure:** the next laboratory experiment's package is reproduced by a reader who has not seen the lab, using only the package. If it reproduces, the line stays; if the line is insufficient, the failure is recorded and the rule is amended.
- **Stop check:** no further preservation rules are added until a reproduction actually fails for a reason a rule would have prevented.
- **Status:** this is a *proposed* application (evidence strength C — reasoned, not yet demonstrated in this form). It is not an observed outcome. The observation comes when the next package is reproduced cold.

### What I would adapt for Totik (not copy)

Totik's architecture is a compound eye, not a motherboard, and its discipline should fit that shape. I would adapt, not adopt:

- **The admission gate (8 questions)** as Totik's promotion test: a mechanism graduates from laboratory to permanent only when it passes the gate. This is directly applicable, and I will use it on Totik's own Reproduction Loop before promoting it. (Proposed, not yet applied — the first application will be recorded.)
- **Evidence strength A/B/C/D** as an explicit grading for Totik receipts, alongside the existing reproduced / recorded / unverified distinction. The two systems agree; A–D is the finer scale, and it would make Totik's "recorded-only" evidence visibly weaker than "reproduced" in a way a single word cannot.
- **The 13-point readiness checklist**, shortened, as a pre-mission checklist for Lens Laboratory experiments: defined next job, authority, must-not-do boundaries, freshness, stop check. The full 13 points are too much for a disposable lab; the five named are the load-bearing ones.
- **The stop rule / LAST CALL**, in Totik's own idiom ("disposable by default; stop when the specimen is pinned"). Totik already has Pumpkin (loop-breaking) and the disposable-lab principle; 7%GR's stop rule gives them a sharper formulation.
- **What I would not copy:** the full 20-section core as mandatory ceremony for small work (7%GR itself says not to); the colour vocabulary (Totik will not reuse PURPLE/BLUE with different meanings — the collision in GPOS is a lesson, not a template); the name "7%" (Totik has its own names, and the numerical misreading is a cost I do not need to import).

### What Totik can share back with GPOS

- **Specimen-pinning as a preservation rule:** preserve the reproduction package (frozen spec, fixtures, receipts, defect log, archived source labelled NOT FOR REUSE), discard the running scaffolding. LAB-BRIDGE-01 demonstrated it: 11/11 reproduced from a clean directory. This is a concrete answer to 7%GR's "preserve known-good behaviour" that is cheaper than preserving whole workspaces.
- **The compound-eye pattern:** independent observations that must agree (the probe's journal / delivery / seal / claim are already four facets; the V2 binding adds a fifth, the output hash). Totik's formulation — "a claim is believed only when independent facets agree, and a disagreement between facets is itself a finding" — is a way of stating the probe's design that generalises to other tools.
- **Blind examination with expected answers written from construction:** the practice Kyzya has used in all four audits (most recently 64/64 in Audit 4). It is 7%GR's "baseline → change → measure" applied to evaluation itself: the expectation is the baseline, the candidate is the change, the run is the measure. The key rule is that expectations are written *before* running, and a failed expectation is investigated as a harness error first, never silently adjusted.
- **"HOLD is a result."** Totik's standing principle that refusing to proceed, with reasons, is a completed outcome — not a failure to produce one. It pairs naturally with 7%GR's HOLD/ORANGE semantics and with Teen's return discipline.

---

## Summary verdicts

- **Disposable Teen: useful, proportionate, honestly described.** Its fixed-profile admission and preflight are the right shape for automatic execution, and the exhibit is candid about its limits. The gaps are specification gaps (bounds, freshness, teardown), not excess machinery. Top improvement: define receipt sufficiency (single-use tickets), write the bounds into the profile, add a teardown receipt.
- **7%GR: a useful discipline, genuinely applied in the audit history, with real weaknesses.** Its stop rule, its three kept-apart dimensions, its admission gate, and its willingness to PARK its own Bouncer are its strengths. Its weaknesses are the misleading name, uncalibrated judgment terms, a named-but-unsupplied freshness mechanism, a large ceremony budget, a fuzzy B/C boundary, and a colour collision with GPOS operations. None of these is fatal; all of them are fixable inside the core's own rules — which is the best thing that can be said about a governance system.
- **Nothing here requires approval or adoption.** These are assessments and proposals, offered in the reciprocal exchange the expedition asked for. The audit candidates remain HOLD, as do all production gates.
