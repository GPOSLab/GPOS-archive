# GPOS Production Department — Grandma Pacemaker, Every Build and Every Check

**Owner directive:** 2026-10-22.  
**Scope:** All existing GPOS product/build/QA production lanes (including Micrathene, KeyGen, Material Factory, PocketHelm when built, RGC and future existing-factory jobs).  
**Disposition:** OWNER-DIRECTED GLOBAL REPORTING RULE / ADDITIVE TO CANONICAL PRODUCTION CYCLE, §14. No new numbered tool, department, gate, observer service, scheduled task or 16th factory stage.  
**Authority:** Owner → GPOS Mission Control → selected existing production slice; Grandma owns the job-specific progress pulse, Marusya stores current truth; Barrymore challenges cross-line mismatches and stale receipts; Shaun examines genuine stalls/anomalies, not routine status reporting.

## 1. What changes now

Existing §14 originally activated the temporary Grandma Pacemaker predominantly during meaningful or longer multi-step builds. **Owner now requires a Grandma Pacemaker event at EVERY real build and EVERY real check**, regardless of job length, on EVERY GPOS project line. A one-step operation gets a one-line pulse; a long multi-step operation receives a bounded checkpoint sequence. This is *reporting discipline* integrated within existing execution and QA, not another approval stage.

Events in scope: source/build/compile/package runs, automated/manual QA tests, native-device and emulator tests, security checks, integrity/hash verification, artifact download/delivery checks, release-gate checks, failure/blocked verification attempts, and user-requested production-status inspections. Do not claim an event occurred merely because a chat discussed a plan or generated a concept. If a check was impossible, record **HOLD / NOT RUN** with reason, not a PASS.

## 2. Minimum event contract (one compact pulse per check/build)

`LINE | JOB/CHECK | EXACT TARGET + VERSION/BRANCH + RUN/RECEIPT | OUTCOME (PASS/FAIL/HOLD/SKIPPED) + PROOF LEVEL | STAGE + VERIFIED MILESTONES | LAST VERIFIED | CURRENT/NEXT | BLOCKER`

- **Line identity:** Name platform/product and distinguish Android/Windows and isolated branches. Never transfer green evidence, signers, APKs, test totals or completion claims across projects.
- **Proof level:** Distinguish source-only, offline test, CI build, emulator, real Android/Windows device, installed end-to-end use, and release. A CI success does **not** make the device-green or the product shippable.
- **Outcome:** Record real PASS and FAIL, and record HOLD/SKIPPED transparently (with explicit unrun scope). Include evidence reference/hash where available. If unavailable, say `EVIDENCE MISSING`, not `verified`.
- **Milestones:** Reuse the project Pacemaker's predefined denominator and frozen success criteria. Percent is verified checkpoint units / specified units, **never guessed product completeness**. If no predefined meaningful denominator exists (small one-off verification), write `MILESTONES N/A — one-shot check`, not a fictional percentage. Do not reset percentages merely because a new build ran.
- **Last verified:** Exact event time/date if captured; otherwise state the last known date and its provenance. Do not silently update a stale date to the report date.
- **Next/blocker:** State the next smallest qualified action; protect Owner, security, signing, deployment, native-device, release and resource gates.

## 3. Operational behavior

1. **Before the run:** Grandma links the event to the current line/work order and predefined acceptance/check scope. When this is a repeated build, recover last known good state first using existing TOOL005/TOOL006/Pumpkin mechanisms.
2. **During or immediately after every build/check:** Append/update the event pulse using the actual result and receipts; on failed/blocked checks emit FAIL or HOLD immediately. Do not wait until something looks green.
3. **At milestone transition:** Update the job-specific verified-unit numerator only after independent evidence satisfies that exact milestone. Previous verified milestones persist when new checks fail; current work remains incomplete.
4. **At handoff:** Marusya retains one accurate CURRENT status per active line and enough event receipts to reproduce claims. Barrymore can reconcile distinct parallel lines when materially needed. Do not create redundant per-event spam notifications or expensive CI runs just to re-report status.
5. **At stop:** Job-specific Pacemaker is paused/closed as DONE, HOLD/STOPPED or HANDOFF; it is not an autonomous background service. When reporting a stale, paused or historical job, label it accordingly.
6. **At release:** Missing/contradictory pulses make an assertion of proof **EVIDENCE INCOMPLETE** until reconciled. Existing Homer, Team Karren, Farnsworth, Spike and Owner gates remain the sole established release controls. Pacemaker reporting does not authorize any run, install, publication or security bypass.

## 4. Smallest useful rendering

Use a *one-line* pulse after a simple check; consolidate detailed test receipts underneath only when useful. For example:

`MICRATHENE Android LAB | Status inspection (no build) | branch micrathene-browser-v01-isolated-lab; Grandma Pacemaker CURRENT | OUTCOME: CHECKED, historical receipts only | STAGE 5/10; 4/10 verified | LAST VERIFIED: 2026-10-20 | NEXT: independent real Android9 browsing/download QA | BLOCKER: hosted emulator SystemUI ANR, physical S8 gate HOLD`

The example is an illustration of an honest status inspection, **not** a new run or Oct-22 device PASS. Separate factual source identity from simulated character personas.

## 5. Proof and rollout state, 2026-10-22

- **RULE WRITTEN:** This addendum defines the Owner's mandatory EVERY BUILD / EVERY CHECK reporting requirement and supersedes the older §14 *activation-threshold* wording only. All other rules of §14 remain intact.
- **NOT CLAIMED:** Existing GitHub workflows, cloud runners, Android builds, native devices or GPOS character daemons have *not* been patched or proven to emit this automatically by writing this record.
- **MEASURABLE PROOF NEXT:** On the *next naturally occurring authorized GPOS build/check*, emit the pulse with actual run/receipt, confirm stage/denominator stays honest, and preserve the result. Repeat across a second distinct product line to validate portability; no extra build just to create a pulse.

**MARUSYA:** Preserve canonical GPOS 15-stage chain and historical base. This additive current directive overrides only the previous “long jobs when useful” selection rule for Grandma's pulse frequency.  
**PUMPKIN:** No fake percentages; no automatic watcher claims; no new numbered machinery; no owner reconstruction or spam.  
**BONE WATCH:** Count a reporting rule as *implemented in a build road* only when a later real run demonstrably emits the required data, not when this document exists.
