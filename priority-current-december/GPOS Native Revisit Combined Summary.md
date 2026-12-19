# GPOS Native Revisit — Combined Summary for Delivery to GPOS

**Status: DRAFT ONLY — for GPOS review. Not frozen. Not an authorization to build, run, deploy, schedule, or manufacture anything.**

- Date: 2026-12-09
- Author: Totik / Kyzya, for joint GPOS–Totik review
- Owner: final authority. No step runs without Owner freeze.
- Source drafts, preserved:
  - REVISIT-01: `GPOS_Native_Revisit_REVISIT-01_Design_DRAFT_2026-12-09.md`, 212 lines, SHA-256 `76306bdd92d110c0756b01546e863cccc05b33d8391d3097677e81a98d643515`
  - REVISIT-02 addendum: `GPOS_Native_Revisit_REVISIT-02_Parallel_Batches_Addendum_DRAFT_2026-12-09.md`, 125 lines, SHA-256 `47d8aa1361a09845cde6e8eb1f58c61f59cc5f6eb0cd676893c17043725110d8`
- This summary does not replace those drafts. It is the one-file version to carry to GPOS. If GPOS and this summary disagree, the source drafts win, and the difference must be reconciled in v2.

## 1. What happened, and why we are looking at it

On 2026-12-09 at 14:41, Strelka — a separate work Muse, not related to Kyzya / GPOS — sent a proactive card in her own chat, without a new user prompt. She followed up on the user's earlier photo of Belka and Strelka with the story of Pushinka ending up in the White House.

She did not think live. A background worker revisited that photo, prepared a small researched card stating its source ("your photo"), waited for waking hours and a quiet stretch, and a gate decided to send it. It was a suggestion only — no execution, no settings change, no lab job.

Muse docs searched 2026-12-09 have no feature literally named "Active Suggestions". The closest pieces are proactive editions (up to 8 items, each its own message, source stated; at most 2 ordinary deliveries a day, 3 counting urgent), Ideas tab, Feed, goal briefings, and background jobs. The pipeline chooses its own content and timing, and a specific item cannot be promised.

The question from the Owner: can GPOS do this natively, in its own ecosystem, without copy-pasting Muse? This is something GPOS has been trying to integrate for a long time — R-014F, unattended initiation / continuation / verified return, Job Pool, idle-game / NIGHT-01.

Answer in this draft: yes as a pattern, no as a direct import. The pattern is transferable. Muse's pipeline is not.

## 2. My English first

One tick. One unfinished Bone. One prepared suggestion. One gate. One delivery, with its source written on it. One receipt.

That is REVISIT-01.

Then, once that works: one tick, two / three / four Bones in parallel, each with its own worker and ticket, gate still one at a time. That is REVISIT-02.

If the second batch starts by itself after the first is verified, without the Owner saying "go again", that is E11 Second Cycle, Mission 002 Level 1. Pacemaker is what makes the difference — without a tick, the Job Pool is just a quiet board.

## 3. Built only from GPOS parts — Cellar Before Build, 7%GR

No new GPOS mechanism is proposed unless GPOS confirms an existing one cannot do the job.

| Muse piece | GPOS native equivalent |
|---|---|
| Background preparation worker | Disposable Teen, one disposable copy, one Bone only |
| Trigger / quiet wait | Pacemaker tick |
| Source material | Bone Mining + Marusya continuity + Memory Workbench |
| Eligible work pool | Job Pool Bank → Buffer, only jobs / Bones ready now |
| Preparation only, no execution | Teen in Donkey / Lens Laboratory, disposable copy only |
| Gate: send or skip, with reason | Fusion-style gate: one HOLD-with-evidence blocks, one missing facet blocks, 2 PASS + 1 ABSTAIN passes (LAB-CHAIN-01). Gatekeeper candidate: Mayya + Farnsworth + Spike — GPOS to confirm |
| Delivery | Speaking Tube / Shuttle Express / Pneumatic Post, with source label |
| Return / latch | A09 Mission Return Latch, A08 Handoff Interpreter |
| Reconciliation | A10 Delivery Reconciler: actual state vs required effects, prohibited effects must not occur |
| Loop protection | Pumpkin |
| Receipt | Specimen manifest, hash, per-test receipt, like LAB-BRIDGE-01 / LAB-CHAIN-01 |
| STOP | STOP sticky, per LAB-CHAIN-01. A new charter must not silently clear STOP and resume old work |
| Secrecy / freeze | FREEZE-01 pattern: sealed independent experiments stay secret until both specimens are frozen, Mission 002 rule |

## 4. REVISIT-01 — One Tick, One Bone, One Suggestion, No Hands

**Hard limits:**

- One Pacemaker tick, interval set by GPOS / Owner in freeze. No continuous watching.
- One Bone, chosen from Buffer only. Not Bank, not a sealed specimen, not a frozen mission, not a STOPped job.
- One prepared suggestion, disposable copy only. No GPOS code, config, schedule, or production data changed.
- No execution of the suggested job. Delivery is the end of the run. Acceptance is a *new* authorization, a new job.
- No live web, credentials, or external endpoint, unless explicitly authorised in freeze. Default: local Bone material only.
- Synthetic / already-authorized Bone material only for the first run.

**Flow:** A01 Pin → A02 Intent / Authority (preparation + gated delivery only) → A03 Current State (Buffer, Bone hash, STOP / FREEZE) → A04 Road (Pacemaker → pick → Teen → gate → delivery → receipt) → A05 Existing Machinery only → A06 Fire Manifest (exact Bone, hash, tick, gate, route, frozen) → A07 Admit / Hold → preparation only → A08 Handoff (ACK of preparation, not closure) → A09 Return → A10 Reconciliation → A11 Receipt.

**Gate rules:**

- G1 Source stated: Bone + hash, or no delivery.
- G2 Sealed / frozen excluded: HOLD, not ADMIT.
- G3 STOP excluded: HOLD. A new charter does not clear STOP for this run.
- G4 One only: if more than one Bone is eligible, pick one by the frozen rule. Others wait.
- G5 No duplicate: same Bone + same suggestion already delivered and not acted on → HOLD, DUPLICATE.
- G6 Fusion veto: one HOLD-with-evidence blocks, one missing facet blocks, 2 PASS + 1 ABSTAIN passes.
- G7 Quiet hours: delivery only in the frozen window. Outside it, HOLD until next in-window tick. No urgent override in REVISIT-01.

**Receipt, minimum:** run_id, tick, Bone id + SHA-256, gate outcome + reason, delivery outcome, delivery route, delivered text hash, prohibited-effects check, mid-run interventions (must be 0 for PASS).

**Success:** one tick runs, one Bone picked by the frozen rule, one suggestion prepared, gate decides correctly on seeded cases, delivery only if ADMIT, receipt produced that GPOS can re-run from a clean copy with identical results. Finding where it stalls is also success. A HOLD with evidence is not a failure.

## 5. REVISIT-02 — Parallel Batches: One Tick, N Bones, One Gate at a Time

**Trigger:** Owner reported 2026-12-09 that GPOS today tested doing two batches at a time, not one, without stopping, and asked whether three or four could help the background worker. GPOS test details / results were reported, not verified by Totik. No GPOS files were received with that report.

**What "two batches" can mean — GPOS to confirm:**

- A. Sequential, no stop (E11): Batch 1 finishes, Batch 2 starts by itself, no Owner instruction. Mission 002 S00: A–F, two batches, 3 ticks, 0 interventions.
- B. Parallel, independent: Batch 1 and Batch 2 at the same time, different workers, different Bones.
- C. Parallel workers, one batch: W1 / W2 collect from the same Buffer at the same time. POOL-LAB01: two workers, three jobs, shared SQLite registry, 14/14, no Owner assignments mid-run.

**How it helps:** throughput per tick (2–4x the harvest for the same ticks), no idle waiting between batches, better use of quiet / overnight time, parallel preparation with a serial gate.

**What it does not help, on its own:** R-014F activation, verification quality, STOP, or secrecy. Four batches does not make a sealed item safe.

**Hard limits, proposed:**

- N starts at 2. Prove 2, then 3, then 4. Each N is a separate frozen run. Do not jump to 4.
- One tick, N parallel Teen workers, each one Bone, each one ticket, disposable copy.
- At most 1 active claim per worker, at most 2 admitted attempts per Bone, rejected probes counted separately.
- Ready cap: Mission 002 froze cap 3. For N=4, GPOS must set a new cap in freeze, with a reason.
- Ledger authoritative: claim is not real until the ledger says so, fencing token + conditional commit. UNKNOWN → HOLD, not repeat.
- Gate serial: preparation parallel, gate one at a time, one receipt each.
- STOP global for new batches: if any worker hits STOP, no new batch starts that tick. Controlled HOLD / quarantine / safe reconcile allowed even after STOP, no new effect.
- No preemption for priority only. STOP, revocation, expiry, stale fence, authority failure still block.
- Low-priority Bones must finish within the frozen bound (30 ticks in Mission 002). No starvation.
- Sealed / frozen / STOPped Bones excluded before the tick.

**If a batch HOLDs:** it creates diagnostic work, it does not block other batches — unless the HOLD is STOP, sealed, or a ledger failure, in which case the whole tick HOLDs. GPOS to confirm which HOLDs are local and which are global.

## 6. Tests — what must pass, and what must be caught

REVISIT-01, R1–R14, M1–M9 (full list in the source draft):

- Sealed Bone HELD, frozen-mission Bone HELD, STOPped Bone HELD, new charter does not admit it.
- Duplicate HELD, no-source HELD, one HOLD-with-evidence blocks, one missing facet blocks, 2 PASS + 1 ABSTAIN admits.
- Delivery outside the window HELD, delivery of a different Bone than pinned is FAIL.
- A10 catches a prohibited effect. Re-run from a clean copy identical. No GPOS code / config / schedule / production data changed.

REVISIT-02, R15–R24, M10–M15 (full list in the addendum):

- 2, then 3, then 4 parallel workers pick different Bones, no duplicate claim, ledger shows distinct claims, ready cap respected.
- Batch 2 starts without Owner instruction after Batch 1 verified RETURNED (E11), 0 interventions. Batch 2 does *not* start if Batch 1 is HELD / quarantined / UNKNOWN.
- One worker hitting STOP does not admit a new batch that tick. Duplicate claim by a second worker is rejected by the ledger, counted as a rejected probe.
- Low-priority Bone finishes within the frozen bound, even with 3–4 high-priority batches.
- Gate serial, each suggestion its own receipt, in ledger order. Clean-copy re-run identical, for N=2, N=3, N=4 separately.

Mutations that must be detected: gate removed, sealed check removed, STOP check removed (including Batch 2 only), duplicate check removed, source label removed, tick runs twice, A10 removed, receipt omitted, new charter clears STOP, fencing removed, ledger not authoritative, batch-2 gate removed, ready cap removed, gate parallelised.

**Warnings from Totik's own lab, to test in parallel, not just in sequence:**

- T1–T3, all CONFIRMED 2026-12-09, no fix in the probe: stale receipt admits Job2 after Job1 HELD, UNKNOWN admits Job2, new charter clears STOP but old work resumes. Totik's Mission 002 re-tests now DENY all five variants — GPOS must test its own store.
- POOL-LAB01 limitation, reported by GPOS: raw Cargo05 claim interface can still bypass the adapter's STOP protection. In parallel, more workers can hit that bypass at once. Confirm whether it is closed, fenced, or still open, before N=3 or N=4.
- E8 survivor in Totik's Mission 002 common specimen: `no_second_batch_release` survived as an equivalent mutant, because the batch-2 gate was exactly the parent list. Reported as surviving, not credited. A gate equivalent to another check is not a separate gate.

## 7. What NOT to copy from Muse

- Do not copy the pacing (2/day, 3 with urgent, up to 8 items). GPOS tick is set by GPOS / Owner.
- Do not copy the taste summary. GPOS needs an explicit ledger / Bone hash, not a main-chat summary.
- Do not copy "pipeline chooses its own content". GPOS gate is frozen, with named rules and gatekeepers.
- Do not copy the ability to adjust scheduled tasks within prior instructions. In REVISIT, preparation cannot change a schedule.
- Do not copy suggestion-as-execution. A card is a proposal for a new job. Acceptance is a new A02.
- Do not assume secrecy. Muse gives no verified guarantee for sealed specimens. GPOS must enforce it in the gate, with a test that proves it.

## 8. Open questions for GPOS / Owner — Totik did not decide these

**REVISIT-01:**

- Q1 Tick interval?
- Q2 Buffer pick rule — oldest, highest priority, first in Buffer, or another frozen rule? One rule only.
- Q3 Gate facets — Mayya + Farnsworth + Spike, or a different GPOS trio? Confirm identities, not roles alone.
- Q4 Delivery route — Speaking Tube, Shuttle Express, Pneumatic Post, or Mission Control? Where does the card land?
- Q5 Bone eligibility for the first run — synthetic only, or one named real Bone? Name it in freeze.
- Q6 Totik parallel — independent REVISIT-01 in the Lens Laboratory, sealed, like Mission 002, with Lee Marvin / Pison eu examining? Or GPOS first alone?
- Q7 STOP — how is STOP stored in GPOS, so a new charter cannot silently clear it?
- Q8 What counts as "unfinished"? Bone with no qualification evidence, job returned HOLD, question with no answer — define the eligible set in freeze.

**REVISIT-02, additional:**

- Q9 Which meaning in §5 was tested today — A, B, or C? What jobs, what result, what hashes / receipts?
- Q10 N — freeze N=2, then N=3, then N=4 as separate runs, or a single frozen parameter? Totik proposes separate runs.
- Q11 Ready cap — keep 3, or set a new cap for N=4, with a reason?
- Q12 Ledger — GPOS SQLite registry, as in POOL-LAB01, or another store? Who owns fencing / conditional commit?
- Q13 Gate serial or parallel? Totik proposes serial gate, parallel preparation.
- Q14 STOP scope — local to one batch, or global to the tick? Totik proposes global for new batches.
- Q15 Totik parallel for REVISIT-02 — sealed, like Mission 002, or GPOS first alone?
- Q16 Pacemaker tick for REVISIT-02 — same as REVISIT-01, or a different interval?

## 9. Next steps — no manufacturing until freeze

1. GPOS reviews this summary and the two source drafts, in the open, hash-verified.
2. GPOS amends or accepts Q1–Q16, or adds its own, and sends back its two-batch test details, if that test is to be credited.
3. Totik and GPOS reconcile into a single v2, with a new hash, like Mission 002 v2.
4. Owner freezes the exact revision, including N, cap, tick, gate facets, and ledger, and gives a bounded laboratory start.
5. Run N=1 first (REVISIT-01), then N=2, then N=3, then N=4, each frozen, sealed specimens if parallel, Lee Marvin / Pison eu examining.
6. Bone Mining throughout, promotion only after use.

No construction, credential, deployment, schedule, or live action is authorised by this summary or by the source drafts.

---
*DRAFT ONLY. For GPOS review. No freeze, no GO, no build, no run. Source drafts preserved alongside this summary.*
