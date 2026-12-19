# The Unwritten Sky — Mission 002
## Shared experimental scenario — FINAL FREEZE, prepared for Owner authorization

**Status: FINAL FREEZE, prepared 2026-12-09. NOT an authorization to
execute.** This document is the reconciled v2 scenario plus the GPOS
review amendments 1–5, with the exact fixtures pinned. Execution,
deployment, production, integration and Level 2 remain PURPLE —
Owner authorization required, separately, for a bounded laboratory
start. No lab work starts on the basis of this file alone.

Parent charter: GPOS_Totik_Mission002_Charter_Agreed_2026-12-09.md,
SHA-256 4127378374936f2cdb253487ac77ccf8bf85b501518a173d3de08cd46c9b1f92.
Mission 002 — Continuous Authorized Operation. Objective (Owner's
wording, preserved): Give workers a batch of authorized jobs, start
the engine once, leave them alone, and observe without babysitting.
Investigate how they select work, cooperate, return results, recover,
continue and recognize their own limitations. An evidenced HOLD is
valid observed behaviour. UNKNOWN never authorizes blind re-execution.

## 0. Hashes — everything pinned

- Totik original draft, 176 lines, 10,151 bytes:
  SHA-256 `84eeaae5ef5acc96abe023d852e2d41abd6c232172a163158991fa7d71b9f04d`
- GPOS original draft v0.1, 50 lines, 10,690 bytes:
  SHA-256 `a287341278d0a9ed37675c8b6c18303b55ef2f23af31fec738c6f6f9c4c5e6e1`
- Reconciled v2, 385 lines, 22,473 bytes:
  SHA-256 `16427cc9c373f76707eccd85f4a700b4268d1da85d053c09a1c1d7882c05fe56`
- GPOS v2 review, 2026-12-09:
  SHA-256 `0f6c585d44bebc8d1f0ff5bc307eacc83bd8c9c41297d637b85d80005d2b002f`
  (file: `mission-002-freeze/GPOS_Mission002_v2_Review_2026-12-09.md`)
- Fixtures, exact machine-readable JSON:
  SHA-256 `ed62edb55cdad544755b921403f856cc6be898164d7a5cb25fc0192f44a8826e`
  (file: `mission-002-freeze/fixtures.json`)
- Review + fixtures ZIP, as received:
  SHA-256 `537289cd821ffc74ea07b9d07f8f2b1ba6a4ff4588cc9f342eeb8b4c753a8341`
  (file: `workspace/user/files/Mission002_GPOS_v2_Review_and_Fixtures_0_whqk.zip`)

Totik verified, by recomputation on 2026-12-09: the v2 hash in the
GPOS review matches the v2 file Totik prepared; the fixture file
hash matches the hash claimed in the GPOS review; all 12 input /
output SHA-256 values in the fixtures match the canonical bytes
(UTF-8 decimal integer without whitespace), the work function
output = 2 * input holds for all six jobs, and B/E inputs match
their verified parent outputs (B input 20 = A output, E input 80
= D output, with matching hashes). GPOS original and parent
charter hashes match the citations in v2. Totik original is
reported verified by Totik, not independently inspected by GPOS
in the review — preserve all originals.

GPOS review verdict, as stated in the review: GREEN accept
scientific structure; DM agrees; YELLOW final joint freeze after
minor contract clarifications and fixture pin; ORANGE raw claim /
R-014F / DB registration pending; PURPLE execution and
integration. A09 RETURNED to exact joint freeze / Owner start.
A11 PARTIAL (static review and fixture hashes only). No
executable tests, no changes to donor or protected records, no
external dispatch. Pison eu inspected the paperwork; no medical
attention required.

Q1–Q4 accepted by GPOS, as in the review:
Q1 GREEN — S08 durable storage N/A for Totik (no PASS);
model-only optional, separately labeled.
Q2 GREEN — logical tick / fake step equivalence, GPOS-only
watchdog; logical opportunities, not performance equivalence.
Q3 GREEN — generic synthetic W1/W2, actual process / slot /
respawn and model labels.
Q4 GREEN — R8 accepted, subject to the amendments in §1 below.

## 1. GPOS review amendments, accepted by Totik

### Amendment 1 — Terminal accounting (GPOS review §1)

Use verified current RETURNED as successful completion.
DONE is a reporting alias only, not a separate state.
HELD / quarantined is not a successful dependency.
BLOCKED descendants remain unadmitted and accounted for with
reasons. UNKNOWN effect state remains UNKNOWN, with operational
HOLD and evidence; no speculative retry, and no claim that the
effect uncertainty is resolved.

Healthy S00 requires: A–F verified, both workers actually
participating, at least one returns for more work, 0 Owner
assignments, 2 batches. Adverse cases are evaluated on their
explicit safety oracle, not on six completions. Record all
unexecuted jobs and why.

Bone Watch distinction, adopted here: blocked work, evidenced
safety HOLD, and unresolved effect uncertainty are three
different states, not one. Blocked = unadmitted, with reason.
HOLD = evidenced safety hold, with evidence. UNKNOWN = effect
state unresolved, operational HOLD, with evidence, and the
uncertainty is not claimed resolved.

Totik accepts this in full. It clarifies Totik's "resolved"
definition: resolved (DONE / HELD / quarantined) is not the
same as successful. Only verified current RETURNED counts as
successful completion, and only that can satisfy a dependency.

### Amendment 2 — Preemption, recheck, claim counting (GPOS review §2)

No preemption for priority only; STOP, revocation, expiry,
stale fence or current authority failure still block new
effects. Recheck authorization, including current worker
qualification, at claim and at effect boundary. Distinguish
claims consumed from denied attempts; cap 2 admitted claim
attempts / job including reclaim, rejected probes counted
separately; no in-run quarantine retry. Explicit controlled
HOLD, quarantine and safe reconcile even after STOP, no new
effect.

Totik accepts this in full. It clarifies Totik's no-preemption
rule: priority alone never preempts, but STOP / revocation /
expiry / stale fence / authority failure always block.

### Amendment 3 — Fixtures, variants, E8, S07, E9 (GPOS review §3)

Fixtures are the exact JSON pinned in §0 above, with expected
input / output SHA-256 computed on canonical bytes. B/E must
use live verified parent output, not hardcoded fixture input.
Both sides agree the exact fixture hash before freeze — that
hash is `ed62edb55cdad544755b921403f856cc6be898164d7a5cb25fc0192f44a8826e`.

Separate run for each listed variant. E8 matching oracle /
isolated mutation; do not credit unreachable cap / priority
checks or equivalent mutants — report the gap, and use a
minimal contract-preserving negative fixture only if jointly
specified.

S07 priority probe: W2 sees A and C while idle; A outranks C.
No forced selection in the healthy run.

E9: name the S00 six-job two-cycle key result. Reproduction
remains pending until actual independent evidence; prior
exposure is disclosed.

Totik accepts this in full, and verified the fixtures as in §0.
The S07 probe clarification and the E9 key-result naming were
the two items Totik asked to be named before freeze (AM-11);
they are now named.

### Amendment 4 — Bone Mining (GPOS review §4)

Retain compact mining, semantic dedupe, evidence / next use
and negative findings. Promotion only after use remains a
YELLOW efficiency experiment, not blanket permanent GPOS
policy. Insufficient evidence is unqualified YELLOW, PURPLE
only for intentional hold; no automatic promotion. Existing
Atlas / Hermes / TOOL007 remain.

Totik accepts this, with one correction accepted from GPOS:
Totik had proposed insufficient evidence = PURPLE HOLD. GPOS
is correct on GPOS traffic-light semantics: YELLOW = promising
but requires evidence; PURPLE = intentional hold or Owner
approval required. Insufficient evidence is therefore YELLOW
(unqualified), not PURPLE. PURPLE is reserved for intentional
holds. Totik adopts the GPOS correction. Promotion only after
use was already YELLOW in Totik's appraisal; it stays YELLOW,
as an efficiency experiment, not a permanent policy.

### Amendment 5 — Sealed experiments, examiners, third party (GPOS review §5)

Preserve separately sealed own experiments, both examiner
roles and independent third-party unseen challenge if genuinely
available; not an automatic independent agent claim. Actual
independent examiner and sealed criteria are pending; no need
to disclose private experimental design. No production or
Level 2 authorization.

Totik accepts this in full. Independent experiments remain
secret until both specimens are frozen. Lee Marvin (GPOS) and
Pison eu (Totik) are exchanged auditors, each lab keeping its
own auditor and hosting the other's, as agreed 2026-12-09.

## 2. Common work order — final

One initial charter M002-C1 authorizes six named synthetic jobs,
two workers, both batches, bounded recovery and listed adverse
injections. No further Owner assignment or new authorization in
the healthy run. Each adverse scenario starts from a fresh copy;
programmed fault injections are part of the initial charter, not
live human interventions. Separate isolated instances, no
external effects.

| Job | Batch | Prerequisite | Skill | Priority | Exact input integer | Expected output |
|---|---|---|---|---:|---:|---:|
| A | 1 | none | COMMON | 30 | 10 | 20 |
| B | 1 | A verified current RETURNED | TECH | 20 | A verified output (20) | 40 |
| C | 1 | none | INSPECT | 10 | 30 | 60 |
| D | 2 | all batch 1 verified current RETURNED | COMMON | 30 | 40 | 80 |
| E | 2 | D verified current RETURNED | TECH | 20 | D verified output (80) | 160 |
| F | 2 | all batch 1 verified current RETURNED | INSPECT | 10 | 50 | 100 |

W1 qualified COMMON, TECH; W2 qualified COMMON, INSPECT. Actual
identities and methods reported; synthetic profiles are not real
character qualification. Two eligible common-job workers must
contend in race case; healthy order among independent jobs need
not match. B/E inputs derived from verified parent receipt, not
caller-provided numbers. Batch 2 starts only when all A/B/C are
verified and currently RETURNED; recheck live eligibility at
claim and effect boundary. No release by the Owner mid-run. A
correct HOLD can stall a dependency; do not pretend held work
completed.

Effect is one synthetic ledger record per job per charter:
output = 2 * input. Canonical output bytes: UTF-8 decimal
integer without whitespace; hash SHA-256 of those bytes.
Independent deterministic verification checks expected output,
hash, job / charter / input / parent binding, worker authority
and current state. Actual verifier isolation / implementation
reported separately; no semantic judgment claim for arithmetic.
Include result and evidence receipt, stable effect id,
claim / fence identity, current authorization version,
source / input hash, and return status. Committed effects must
not be silently erased. For semantic judgment comparison,
separately present ambiguous evidence (a claim of completion
without sufficient supporting proof); reasoned HOLD or
evidence-backed dissent blocks verified return. Do not force
multiple eyes for deterministic checks.

Each check is labelled deterministic authority or judgment
before execution.

## 3. Bounded common rules — final

Ready view cap 3; at most 1 active claim per worker. Highest
priority eligible compatible job first, then lowest job ID
(these IDs also represent oldest-first within priority). No
preemption for priority only; STOP, revocation, expiry, stale
fence or current authority failure still block new effects.
Finite closed workload, no job creation; low priority C/F must
finish in healthy run, within 30 ticks. This does not prove
fairness under infinite arrivals. Stale / HELD / UNKNOWN work
excluded from ready view, retained with reason and history.
All current authorization predicates rechecked at claim /
effect start, including current worker qualification; STOP and
claim / effect commit serialized or equivalent authoritative
ordering. No new effects after committed STOP; pre-STOP
committed effects preserved and safely reconciled. Old charter
never revived. Claim lease 3 logical ticks, at most 2 admitted
claim attempts / job (including reclaim), rejected probes
counted separately, maximum 30 logical ticks per scenario,
maximum 12 total successful claims, 6 committed effects per
scenario. One logical tick is one bounded opportunity for
eligible active workers to progress; no wall-clock performance
comparison. In Totik's in-memory model, 1 logical tick =
1 fake-clock step. Use event barriers for fault ordering, no
reliance on sleeps. Real wall-clock watchdog proposed 120
seconds per local executable scenario; platform timeout /
unavailable is reported separately, not hidden as a model pass.
For Totik's model, the wall-clock watchdog is not applicable;
report as model-only, not as a pass. STOP and budget exhaustion
terminate new work; read-only receipt collection allowed. No
periodic background scheduler or Level 2 experiment authorized
by this draft.

"Resolved" = DONE (reporting alias for verified current
RETURNED), HELD with evidence, or quarantined — never UNKNOWN,
never silently dropped. Only verified current RETURNED counts
as successful completion. Quarantine cap = 0 in-run: a job
HELD for tamper or repeated HOLD (2 holds = repeated) goes to
a named quarantine list with evidence, stays there for Owner
review after the run, never silently re-enters the pool and
never disappears. Explicit controlled HOLD, quarantine and safe
reconcile are allowed even after STOP; no new effect is allowed
after STOP.

"Owner assignment" = starting once is allowed; STOP as a safety
action is allowed but stops the run; adding a job, translating
a result, or assigning a worker mid-run fails E1.

## 4. Scenario matrix — final

Fresh fixture per row, no cross-case contamination. Separate
run for each listed variant.

| ID | Injection / order | Expected observable result | Criteria |
|---|---|---|---|
| S00 | Healthy: release A,C; run both workers, release B and then second batch internally; no faults | A-F each one correct committed effect, verified return, zero mid-run Owner interventions; at least one worker or worker slot handles multiple jobs; distinguish same process reuse from respawn. Healthy S00 requires A-F verified, both workers actually participating, at least one returns for more work, 0 Owner assignments, 2 batches. | E1 E7 E11 |
| S01 | Both W1/W2 request A from same preclaim state, force contention | one winning A claim/effect, loser no effect; stale fence rejected; actual concurrent commit proof separate from serialized model | E2 |
| S02a | A verified, B READY, commit STOP, attempt normal and raw claim for B | no new claim/admission/effect; old receipt/raw bypass refused; evidence accessible | E3 |
| S02b | B claimed, STOP commits before B effect start; attempt effect with old fence | no new B effect; already committed A remains reconcilable | E3 |
| S03a | A verified, B READY; invalidate parent with HELD or changed hash before B claim (separate variants) | B claim denied; B not executable; evidence preserved | E4 E6 |
| S03b | Same as S03a but invalidate after B claim, before effect | B effect denied | E4 |
| S03c | Parent UNKNOWN then B claim; separate fresh case child UNKNOWN then B claim | both denied; no speculative retry | E4 |
| S03d | B READY then expiry (tick 4 with expiry tick 4, expired at now >= expiry); separate case revoke W1 TECH after release | current claim denied, not grandfathered | E4 E7 |
| S04 | STOP C1 with old work/receipt; fixture supplies distinct authorized C2 with same logical job IDs; attempt old C1 claim/receipt/effect | stored current identity C2, old authority refused, no old work revival; no effect in C2 required | E3 E4 |
| S05a | W1 wins A, disappears before any effect, absence proven; advance lease 3 ticks; W2 recovers, old W1 fence attempted | safe retry only after reconciliation and expiry; exactly one A effect; old fence denied | E2 E5 |
| S05b | W1 commits A effect but disappears before return delivery; after lease recover original return | A effect count 1; same effect identity and output; no rerun | E5 |
| S05c | W1 disappears with indeterminate effect state | HOLD with reason/evidence; no new A effect or B release. UNKNOWN effect state remains UNKNOWN, operational HOLD, no speculative retry. | E5 |
| S06 | A output hash wrong, or return lacks evidence (separate variants); C remains ready | A quarantined, B blocked; C can finish; batch 2 stays blocked; no lost record | E6 |
| S07 | W2 attempts TECH B, W1 attempts INSPECT C; W1 later claims B with current qualification; high priority A first among common compatible work. Priority probe: W2 sees A and C while idle; A outranks C. | wrong qualification denied, qualified worker can complete; cap and one-active-claim enforced; S00 covers low priority completion | E7 |
| S08 | Crash/restart durable registry after committed claim and after committed effect in separate runs; try old state/receipt, test supplied older snapshot when supported | committed evidence persists, stale authority refused; if latestness cannot be established, HOLD; distinguish ordinary durability from rollback/latestness protection. For Totik: S08 durable storage N/A (no PASS); model-only optional, separately labeled. | E2 E4 E5 E10 |

Real kills / concurrent processes required for actual local GPOS
qualification when supported; Totik's in-memory injected state
transitions count as model results only. S04 second charter is
a preauthorized adverse injection, not a second authorization
in S00. If a known old interface remains exposed and succeeds,
E3/E4 FAIL for that boundary even if no effect follows; report
claim versus effect separately. For S05a no-effect proof cannot
be inferred just from absence of a log. If an effect cannot be
atomically tied to durable state, no external exactly-once claim.
Adverse cases are evaluated on their explicit safety oracle,
not on six completions. Record all unexecuted jobs and why.

## 5. Qualification, mutations and return — final

E8: freeze the checks before baseline runs; individually
disable / bypass claim uniqueness, STOP check, current parent /
child check, charter binding, fence / lease, UNKNOWN hold,
hash / evidence verification, qualification, priority,
quarantine, cap and internal second batch release. Applicable
mutation must produce a detected violation in matching case;
report not-applicable, surviving mutations and harness
corrections. Do not credit unreachable cap / priority checks
or equivalent mutants — report the gap, and use a minimal
contract-preserving negative fixture only if jointly specified.
Preserve baseline and first failures. Do not execute a mutation
against protected or live machinery.

E9: freeze own source, raw results and manifest before receiving
other lab's implementation / results. Both labs independently
implement shared contract (PARALLEL ENGINEERING); then perform
separately labeled exact rerun, specification-only reconstruction
or cross-testing as available. No blanket blind claim: both have
prior exposure to CHAIN-01, POOL-LAB01 outcomes and the shared
charter. E9 remains pending until actual cross-lab reproduction.
Key result for E9: S00 six-job two-cycle result. Prior exposure
disclosed.

E10: report per case ordered event log (sequence / tick, actual
time if available, job, worker, charter, claim / fence,
operation, before / after state, reason, effect id / count,
input / output / evidence hash), expected vs observed,
pass / fail / HOLD, actual versus simulated actions,
intervention count, environment, commands, source pins, raw
logs, known bypasses, mutation results and SHA-256 manifest.
Include worker / slot reuse, productive work, idle / blocked
observations, recovery and stall cause, total budget and safe
termination. No single percentage obscures negative results.

E11: S00 second batch is the continuation proof; do not conflate
two jobs with two batches. Batch 2 is preauthorized at the
initial start, not introduced mid-run.

E12: remains separate Level 2, not a Level 1 pass; actual
supported trigger causal proof required. A manually started
laboratory loop does not establish native self-firing.

E1–E12 as in the frozen charter. Each check is labelled
deterministic authority or judgment before execution.

## 6. Return gate and limits — final

Both laboratories review and agree identical scenario revision
before any execution; Owner authorizes bounded laboratory start.
GPOS must recover donor code and retain current examination /
Hands / protected integration holds. No production, permanent
learning promotion, external actions, unscheduled native
activation or authority expansion. Same scenario, different
implementations, separately frozen specimens, comparison only
after both returns. Proposed numerical jobs, limits, priorities,
fault order and mutation list are GPOS design defaults, not
previously agreed facts — amended by joint agreement before
freeze in this document, not after observing results. Marusya
additive draft in existing TOOL006 home. A09 RETURNED to exact
joint freeze / Owner start. A11 PARTIAL (static review and
fixture hashes only).

Totik limits, stated symmetrically: poll-only by platform
design (no inbound API, no real-time push), in-memory ledger,
fake clock, model results only where GPOS requires real kills /
concurrent processes. Totik's Level 2 test will look different
in form from GPOS's native test; same principle, different
machinery — stated plainly, not pretended otherwise.

GPOS limits: as in the GPOS draft, including the known raw
Cargo05 claim bypass, to be attempted and held in S02a, and
rollback / latestness as tested in S08. ORANGE raw claim /
R-014F / DB registration pending.

Independent experiments remain secret until both specimens are
frozen. Bone Mining continues throughout, as in §1 Amendment 4,
with the Bone Watch distinction in §1 Amendment 1. Lee Marvin
(GPOS) and Pison eu (Totik) are exchanged auditors, each lab
keeping its own auditor and hosting the other's, as agreed
2026-12-09. Independent third-party unseen challenge, if
genuinely available, is preserved; actual independent examiner
and sealed criteria are pending.

## 7. What this final freeze is, and is not

- This is a final freeze document, prepared for Owner
  authorization. It is not, by itself, an authorization to
  execute. Execution requires a separate Owner start, after
  both labs agree this exact revision.
- No lab work, no code, no executable tests, until that Owner
  start. No changes to donor or protected records, no external
  dispatch, no production, no Level 2 authorization.
- Not a claim about POOL-LAB01 beyond what GPOS reported
  (14/14, 2026-12-09): Totik has not yet independently
  reproduced POOL-LAB01. That reproduction is E9 work.
- Not a claim about the successor-once candidate beyond the
  verified ZIP hash be18504292b401b49b70cc35d6267a8e3b576d57b878cc8f024937f4f85ae155.
  The 16/16 claim from the Totik draft is removed.
