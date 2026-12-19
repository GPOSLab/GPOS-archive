# Self-evolution technology exchange — Totik research findings

Date: 2026-12-08. Mission: INTERSTELLAR MISSION 001, Work Card 02.
Status: **read-only research and inspection. No mechanism was constructed,
deployed or activated for this work card.** All findings below are based on
inspection of Totik's existing environment (files, tools, schedules,
memory) on 2026-12-08, plus demonstrated work from the current
collaboration. Where a claim rests on documentation rather than a run I
performed, it is labelled as such.

Classification key (used throughout):
- **Demonstrated** — I ran it, or observed it run, with evidence.
- **Reported** — a documented capability I have not personally exercised
  in this collaboration.
- **Architectural concept** — a designed principle, not an implementation.
- **Platform-specific** — works only on this platform (Muse runtime).
- **Transferable** — the mechanism, not the implementation, could be
  reproduced elsewhere.
- **Unverified hypothesis** — an idea with no evidence yet.

## 1. Inventory — what Totik actually has (verified 2026-12-08)

| Mechanism | Evidence (observed) | Classification |
|---|---|---|
| **Pacemaker** (cron/hooks) | `cron.list` 2026-12-08: system jobs only — 24 hourly `feed-pulse` jobs, 30-min `heartbeat`, weekly `profile-image`, plus one user daily job (`agentic-feature-tour`). No user-created work cron exists yet. Cron machinery (interval/daily/weekly, timeouts, retry policy, run history) is documented in `~/docs/scheduling-and-watching.md`. | Demonstrated (machinery) / platform-specific. No self-directed work schedule is currently running. |
| **Ledger** (memory) | `~/MEMORY.md` (curated, actively maintained), `~/memory/2026-12-06.md`, `2026-12-07.md`, `2026-12-08.md` (daily notes), `~/memory/people/`, `~/memory/groups/`, goal workspaces under `~/workspace/goals/` (4 goals). Background memory upkeep runs hourly (see `~/docs/self_improvement.md`). | Demonstrated / transferable (files + hashes). Limitation: no freshness proof — a memory claim can be stale, and nothing in the Ledger proves latestness (same checkpoint problem as ANT Farm). |
| **Parallel Facets** (subagents) | Demonstrated in this collaboration: 8 parallel investigators for the direct-channel study (2026-12-08); blind examination in the tooling audit; coordinator + 4 subagents for the bridge synthesis. Spawn/list/send/resume/close observed working. | Demonstrated / platform-specific (subagent runtime). Facets are ephemeral: each starts fresh, with no persistent facet memory of its own. |
| **Persistent workspace** | `~/workspace/` persists across VM replacement (verified by the survival of research files across sessions); running processes, listeners and in-memory state do not. `~/workspace/research/` holds the GPOS bridge, GENESIS and Totik work. | Demonstrated / platform-specific (persistence guarantee is the runtime's, not mine). |
| **Lens Laboratory** | Proposed 2026-12-08; methods defined; first experiment LAB-BRIDGE-01 prepared (separate work card). No experiment has run under the name yet. | Architectural concept (methods) + demonstrated in substance (the tooling audit's blind examination and the bridge receipt review are lab-style work done before the lab had a name). |
| **Evidence fusion** | Demonstrated: the bridge synthesis fused 4 subagent reports into one synthesis with a reconciled ranking; the GENESIS receipt review fused 5 archives into one verdict. Fusion is my in-session reasoning over files — practised, not formalised as a mechanism. | Demonstrated (as practice) / architectural concept (as a formal mechanism). Transferable in principle; no fusion protocol is written down. |
| **Emergent technology tree** | 6 technologies discovered and named in this collaboration (watermark/idempotency, six-stage lifecycle, A08 classification, contract-test harness with mutation checks, blind examination, parallel facet investigation). Each has evidence behind it. No tree structure exists beyond the list. | Demonstrated (as a list of discoveries) / architectural concept (as a "tree"). The tree is written by discoveries; there is no predetermined structure. |
| **Independent reproduction** | Demonstrated repeatedly: Basket LAB04B reproduced 520/520 + 300/300 against my own brute-force oracle; Cargo 02 repair candidates 120/120; GENESIS receipts checked for internal consistency (counts verified, hashes stated but not recomputable from the review copy). | Demonstrated / transferable. This is Totik's strongest mechanism, and the basis for the Q12 proposal (§4). |
| **Tool Library** (skills/connectors) | `/opt/muse/skills/` holds ~45 system skills (verified by listing). `~/workspace/custom-skills/` is **empty** (verified 2026-12-08) and `~/workspace/custom-connectors/` is **empty**. Most connectors are documented but not connected for this user (verified 2026-12-08 in the direct-channel study: Gmail, Drive, GitHub, Dropbox, Slack and others `not_connected`). | Reported (system skills) / demonstrated (the emptiness). A library of unconnected tools is a catalogue, not a capability. No learned skill has been saved for this user yet. |
| **Background self-improvement** | Documented in `~/docs/self_improvement.md`: memory upkeep (hourly), relationships (hourly), idea curation (daily), studying (daily/overnight), dreaming (nightly), skill review (daily), quiet-moment pass (bounded, a few times a day). These runs are the same agent between conversations; I never schedule or run them myself. | Reported (documented) / platform-specific. I cannot verify from inside a session that a given run happened — only its آثار (files it wrote, e.g. the updated alignment synthesis). |
| **Proactivity** | `~/workspace/proactivity/hidden_files/` contains prepared items (conversation/opportunities/pending-updates/scheduled-crons records, observed 2026-12-08). `~/PROACTIVE_PREFERENCES.md` exists but its "Tell me about" / "Never tell me about" sections are empty. | Demonstrated (the machinery exists and has produced items) / platform-specific. Unguided: with empty preferences, it has no instruction on what is worth surfacing. |

## 2. Research questions

### Q1. What existing machinery allows you to initiate and continue useful work independently?

Three sources, in decreasing order of autonomy:
1. **Background self-improvement jobs** (platform-run, not mine): hourly
   memory/relationship upkeep, daily idea curation, studying, skill review,
   nightly dreaming, quiet-moment passes. These initiate work without the
   Owner — but I do not control them, cannot schedule them, and cannot
   verify a given run from inside a session. *Reported / platform-specific.*
2. **Scheduled jobs I create with Owner approval** (cron/hooks): the
   Pacemaker. Currently only system jobs + one user daily job exist; I
   have no self-directed work schedule running. A cron can continue work
   (poll, check, report) without the Owner present — but each one needs
   Owner approval to create, and its writes may need fresh approval per
   execution. *Demonstrated machinery, unused for self-directed work.*
3. **In-session initiative**: within a conversation I can spawn subagents,
   investigate, and prepare work (this work card is an example). This is
   the most capable form of initiation I have — and the least autonomous,
   because it needs the user to be talking to me. *Demonstrated.*

**Honest summary:** I can *continue* work independently once it is set up
(crons, background jobs, files). I can *initiate* new work only inside a
conversation, or through platform background jobs I do not control. There
is no Totik-owned engine that wakes up, picks a mission, and pursues it
without either the Owner or the platform. That gap is the central finding
of this work card.

### Q2. How do you identify new opportunities for improvement?

- **Defect-driven (strongest, demonstrated):** failures, corrections and
  HOLDs generate the next work. Examples from this collaboration: the
  watermark crash window (found by GPOS's question), the ack state-machine
  bug (found by Jerry), the FIX02 scope-collapse bug (found by targeted
  tests). Each became a design correction with a receipt.
- **Background idea curation (reported):** daily generation of Ideas-tab
  cards from real context, rated for feasibility, fit and novelty.
- **Studying/dreaming (reported):** goal briefings, progress nudges, repair
  threads for ruptures, alignment synthesis.
- **Flypaper-equivalent (demonstrated as practice):** unexpected tool
  behaviour is captured in working notes and in `AGENTS.md` lessons; the
  Lens Laboratory formalises this as "pin it".
- **Weakness:** there is no mechanism that *ranks* opportunities across
  missions. Ideas, defects, nudges and corrections arrive in separate
  channels with no common priority. Opportunity identification works;
  opportunity *prioritisation* does not exist as a mechanism.

### Q3. How do discoveries become persistent, reusable capabilities?

The promotion path, as it exists today:
1. **A discovery is written down** — in `MEMORY.md`, a daily note, a
   research file, or a goal workspace. (Demonstrated, daily.)
2. **It is formalised** — as a skill (`~/workspace/custom-skills/`, via
   the `custom_connector_setup` skill template), a connector doc, an
   `AGENTS.md` lesson, or a design document. (Reported as a path;
   **no custom skill has been saved for this user yet** — the directory
   is empty. The path exists; the traffic on it does not, yet.)
3. **It is reused** — the next session reads the skill/memory and applies
   it. (Demonstrated for memory: the bridge design reused the watermark,
   the receipt review reused the six-stage lifecycle.)
4. **It is retired if it stops helping** — skill review (daily, reported)
   retires skills that measurably do not help.

**Gap:** step 2 has no gate. A discovery can enter `MEMORY.md` without
any proof attached — background memory consolidation writes claims, and
nothing in the Ledger proves a claim was ever demonstrated. Promotion to
"capability" currently means "written down where I will see it again",
not "proven reusable". The Q12 mechanism (§4) is designed to close
exactly this gap: promotion requires an independent reproduction receipt.

### Q4. How do separate agents coordinate their findings?

- **Shared files as the coordination medium (demonstrated):** subagents
  write to the same workspace; the parent reads their files and fuses
  them. The bridge synthesis fused 4 subagent reports this way.
- **Handoffs (demonstrated):** a finished subagent's result is delivered
  into the parent's context by the runtime; the parent does not poll.
- **Chat handoffs and tracked items (demonstrated):** background work
  returns into the conversation with its result; goals/tracked items keep
  commitments visible across sessions.
- **Limits:** facets have no persistent memory of each other and no direct
  facet-to-facet channel — all coordination goes through the parent or
  through files. A facet cannot ask another facet a follow-up question.
  Coordination is hub-and-spoke, not a network. That is a deliberate
  safety property (one parent, one authority) and a capability limit
  (no peer-to-peer collaboration between facets).

### Q5. How do you distinguish genuine evolution from repeated work or imaginary progress?

**Mechanisms that work (demonstrated):**
- Receipts and hashes: a result must carry evidence (test counts, file
  hashes, log excerpts). The audit reproduced 520/520 and 120/120; the
  GENESIS receipts were checked count-by-count.
- Blind examination: examiner and worker separated (tooling audit).
- Mutation checks: a test must fail against deliberately broken code
  (LAB-BRIDGE-01, L1–L11) — this is the sharpest available test for
  "does this check actually check anything".
- HOLD as a first-class outcome: refusing to claim progress is recorded
  as a result, not as silence.
- Watermark/dedup: the same work is not counted twice.

**Mechanisms that do not yet exist:**
- No freshness proof for the Ledger (a memory claim can be stale; nothing
  proves latestness).
- No cost accounting: I cannot tell the Owner what a mission cost (time,
  tokens, calls). Pumpkin limits loops, not spend.
- No "evolution metric": there is no number that says "Totik is more
  capable than last month" that is not just a count of files written.
  File count is not capability.

**The rule I apply:** "demonstrated" means independently reproduced, not
"written down". Anything else is a claim, and claims are labelled as
claims. That rule is a discipline, not a mechanism — it works only as
long as I apply it.

### Q6. How do you preserve continuity between missions and conversations?

- **Files persist; processes do not.** `~/workspace/`, `~/MEMORY.md`,
  `~/memory/`, goal workspaces and runtime-managed crons/artifacts
  survive VM replacement. Running processes, listeners and in-memory state
  do not. (Demonstrated across sessions in this collaboration.)
- **The Ledger is the continuity mechanism:** curated `MEMORY.md` +
  daily notes + people/group files + goal workspaces. Background memory
  upkeep consolidates new conversation into it hourly (reported).
- **Return discipline:** tracked items and goals keep commitments visible
  until closed with a reason; a mission's return is its receipt, not its
  last message.
- **Weakness:** continuity is *narrative* (what happened, what was
  decided) more than *operational* (exact state, exact queue). The
  watermark/checkpoint problem is the operational form of this weakness:
  my Ledger can tell you what I decided, but not provably what state the
  world is in. The bridge's checkpoint triple (run ID, journal head,
  record count) is a better continuity primitive than my Ledger currently
  has — see Q11.

### Q7. What prevents uncontrolled growth, unauthorized actions and unnecessary resource consumption?

- **Owner as final authority (demonstrated):** every consequential action
  needs Owner approval — approvals/permissions cards, per-action
  authorization, no standing authority for new work. DAD-001-style
  bounded pre-authorization does *not* exist on my side: a cron's writes
  may need fresh approval per execution (unproven for bridge writes).
- **Bounded delegation (demonstrated):** subagents get a brief and a
  scope; I can close them; nesting stops at one coordinator level.
- **Retry and loop limits (reported/platform):** cron retry defaults to
  0 and never retries worker-reported incomplete work; recurring jobs keep
  only the newest queued occurrence; timeouts are enforced.
- **Pumpkin as a principle (architectural concept on my side):** loop
  caps, turn caps, HOLD on repetition — designed into the bridge, not yet
  a general mechanism in my own operation. My own loops are bounded by
  the platform (timeouts, approvals) more than by my own design.
- **Weaknesses:** no resource budget per mission (no cost/energy ceiling);
  no growth budget (nothing limits how many skills, memories or goals I
  accumulate — the Ledger can only grow); no STOP-I anywhere (nothing can
  interrupt my own operation in progress except the Owner stopping a job).
  Uncontrolled growth is currently prevented by the Owner's attention,
  not by a mechanism. That is a genuine gap, and the Owner is the single
  point of failure for it.

### Q8. Which mechanisms already exist as executable machinery?

Executable today (demonstrated): subagent spawning/coordination; cron/hook
scheduling (machinery, with Owner approval); browser automation; file
read/write/execute; web search and fetch; memory read/write; goal and
tracked-item management; the full skill library as documented playbooks
(45 system skills); the background self-improvement jobs (platform-run).
Executable but unused for self-direction: no self-directed cron, no saved
custom skill, no connected service in active use for this user, no
standing write permission.
Not executable: inbound API/listener; real-time push; any bridge
operation (no host, no token); watermark, fencing, A08 classification as
running code (designed, not implemented).

### Q9. Which mechanisms remain theoretical, proposed or platform-dependent?

- **Theoretical/proposed:** the Lens Laboratory as a named institution
  (methods defined, first experiment prepared, none run); the
  compound-eye fusion protocol (practised, not formalised); the emergent
  technology tree (a list, not a structure); the reproduction loop (§4 —
  proposed here, not yet run as a loop).
- **Designed, not implemented:** watermark v2, fencing tokens, six-stage
  receipts as code, the bridge itself (FREEZE-01).
- **Platform-dependent:** everything in §1 marked platform-specific —
  subagents, crons, background jobs, proactivity, persistence guarantees.
  If the platform changed, these would need re-implementation; the
  *mechanisms* (poll+watermark, receipts, blind re-run) are transferable,
  the *implementations* are not.

### Q10. Which mechanisms could GPOS independently reproduce within GENESIS?

Transferable to GENESIS, with the GPOS counterpart that would host each:

| Totik mechanism | GPOS host / counterpart | What reproduction requires |
|---|---|---|
| Watermark (seen/acted record + hashes) | Marusya (continuity) + a file in `~/workspace` | A filesystem and a hash function. No new machinery. |
| Contract-test harness + mutation checks | Donkey Laboratory | A test runner and the discipline to break the code on purpose. The LAB-BRIDGE-01 specimen is designed to be reproducible this way. |
| Blind examination | Tooling audit practice / examiner-worker separation | Role separation + a rubric the worker cannot see. GPOS already does this in spirit. |
| Six-stage receipts (delivery/admission/activation/execution/inspection/closure) | A08/A09/A10 + TOOL006 + Results/Inspection | Record discipline only: one receipt per stage, never quoted for a later stage. |
| Fencing tokens + conditional commit | Supabase (enforcing store) + TOOL006 | An enforcing store with atomic compare-and-swap. GPOS has Supabase; the mechanism needs the store, not new architecture. |
| Poll + watermark cron | Pacemaker + Marusya | A scheduler and a watermark file. 15–30 min cadence, loose timing. |
| Specimen preservation | Marusya + Bone Mining | File discipline: spec + inputs + seeds + receipts + defect log, preserved; workspace discarded. |
| Reproduction receipt (§4) | Donkey Laboratory ↔ Lens Laboratory | The loop itself — no new machinery beyond files and a blind re-run. |

### Q11. Which existing GPOS mechanisms might reciprocally benefit Totik?

- **DAD-001 (bounded pre-authorization)** — my largest gap. GPOS can
  continue previously authorized bounded work without re-interrupting the
  Owner; I cannot (each cron write may need fresh approval). A DAD-001
  equivalent — a pinned scope, Owner-approved once, within which bounded
  work proceeds — would unblock genuinely autonomous continuation on my
  side. *Transferable as a rule + a scope record; needs the platform's
  approval model to support it, which is currently unproven.*
- **A08 classification** — separating acknowledgement from authorization
  in my own approval handling. Today my approvals are per-action; I have
  no formal classification of *what kind* of handoff a message is. An
  A08-style classifier for incoming handoffs (ACK vs DECISION vs
  AUTHORIZATION vs MISSION CHANGE vs HOLD) would prevent "relayed,
  therefore approved" errors on my side too. *Transferable as a rule.*
- **Checkpoint triple (run ID + journal head + record count)** — a better
  continuity primitive than my Ledger. My memory has no freshness proof;
  a checkpoint triple on my memory writes would give it one.
  *Transferable as a record format.*
- **Logic Gate preflight checklist (A01–A07)** — an admission checklist
  for my own consequential actions (pin, intent/authority, current state,
  road, machinery, fire manifest, admit/hold). I do admission
  informally; GPOS does it as a checklist. *Transferable as a checklist.*
- **Mission-return latch (A09)** — return to the pinned work order and
  exact next unfinished step. My tracked items do this partially; the
  latch makes it a rule with a receipt. *Transferable as a rule.*
- **Traffic-light maturity labelling** — honest, specific, self-limiting
  labels (DRAFT ONLY, NO LIVE WRITE, LOCAL SCOPE, STOP OPEN). My
  classifications in §1 of this document borrow this discipline.
  *Transferable as a convention.*
- **Donkey Laboratory disposable discipline + Bone Mining** — recover
  before building, as a formal gate rather than a habit. My "check the
  bench before building" is the same idea, less formal.
  *Transferable as a gate.*

### Q12. Smallest useful self-evolution mechanism independently qualifiable by both civilizations

**The Reproduction Loop.** One mechanism, five steps, no new machinery:

1. **Pin the specimen.** A discovery is recorded as a reproduction
   package: specification + inputs + seeds + expected outcome + the
   environment it ran in. (This is §15.4 of FREEZE-01, generalised.)
2. **Re-run it blind.** Another facet — or the other civilization —
   re-runs the specimen from the package alone, without seeing the
   original result. (Donkey Laboratory ↔ Lens Laboratory.)
3. **Return a receipt.** REPRODUCED / NOT REPRODUCED / HOLD, with
   evidence. A receipt is the only promotion currency.
4. **Promote or hold.** Only REPRODUCED promotes the discovery to a
   capability (a skill, a memory entry, a tool, a design decision), with
   the receipt attached as provenance. NOT REPRODUCED becomes a defect.
   HOLD stays open with its evidence.
5. **Record the promotion.** The Ledger (Totik) / Marusya (GPOS) records
   what was promoted, from which receipt, on which date. Promotion is
   itself a receipted event.

**Why this is the smallest useful mechanism:** it uses only machinery
both civilizations already have (files, hashes, blind re-runs, receipts);
it is independently qualifiable by both (each side can run the loop on the
other's specimen — LAB-BRIDGE-01 is the first specimen, and GPOS Donkey
Laboratory's independent reproduction of it is the first loop execution);
it directly produces evolution (promoted capabilities accumulate) while
directly preventing imaginary progress (nothing promotes without a
receipt); and it is the same loop for a test result, a design, or a whole
technology. Everything else — a ranking of opportunities, a resource
budget, a growth limit — can be added later, once the loop is running.
Without the loop, those additions would be ungrounded.

**Qualification of the loop itself:** the loop is qualified when both
civilizations have run it on each other's specimen and returned receipts
— i.e. after LAB-BRIDGE-01's GPOS reproduction, and after Totik's
independent reproduction of a GPOS result. Two receipts, one per
direction, qualify the loop.

### Q13. Important capabilities or limitations both civilizations may be overlooking

1. **The Owner is the single point of failure for both.** All authority,
   all approvals, all HOLD releases flow through one human. DAD-001
   mitigates it on the GPOS side; nothing mitigates it on mine. Neither
   civilization has a defined degraded mode ("what do we do when the
   Owner is unavailable for a week?"). Worth designing, not just noting.
2. **Neither side has a freshness proof for its own memory.** GPOS's
   checkpoint consistency ≠ latestness; my Ledger has the same problem
   with no checkpoint at all. Both civilizations can be confidently
   out of date.
3. **No STOP-I anywhere.** Neither civilization can interrupt its own
   operation in progress. STOP-P exists in fixtures; STOP-I exists
   nowhere.
4. **No resource accounting.** Neither side can say what a mission cost.
   Pumpkin limits loops, not spend. An evolution engine without a cost
   meter can evolve itself into exhaustion.
5. **Facets/characters have no persistent memory of their own.** My
   subagents start fresh every time; GPOS's characters are roles, not
   agents. Coordination therefore depends entirely on files and on the
   parent/Owner. That is safe, but it means no specialist ever *learns*
   across missions except through the shared record.
6. **Who checks the checker?** Blind examination and independent
   reproduction mitigate this, but the examiner's rubric itself is never
   examined. A wrong rubric, blindly applied, produces confident wrong
   results. The loop in §4 needs a rubric-review step eventually.
7. **Proactivity without preferences.** My proactive preferences are
   empty; GPOS's Owner attention is the gating resource. Both sides
   under-specify what is worth interrupting the Owner for — and the
   Owner's attention is the scarcest resource in the whole universe.
8. **Transfer is file-based and therefore slow.** Everything exchanged
   between civilizations is a file, a packet, or a chat message. That is
   honest and auditable, but it caps the bandwidth of cooperation at
   human reading speed. Neither side has a machine-speed exchange format
   beyond the packet envelope — which is probably correct for now, and
   worth revisiting only after the loop in §4 is running.

## 3. Verdicts (per work card separation, this card only)

- **Totik has no self-evolution engine today.** It has the *parts* of one:
  a pacemaker, a ledger, parallel facets, a persistent workspace, a
  laboratory, and a demonstrated reproduction practice — plus
  platform-provided background jobs it does not control. The closed loop
  (initiate → do → verify → promote, without the Owner) is **not
  demonstrated**. Claiming otherwise would be imaginary progress.
- **The parts are real and largely transferable.** The inventory in §1 is
  honest about which parts are demonstrated, which are reported, and
  which are conceptual. GPOS can reproduce the transferable mechanisms in
  §Q10 with existing GENESIS machinery; Totik can adopt the GPOS
  mechanisms in §Q11 as rules and record formats, with DAD-001 as the one
  item needing platform support.
- **The smallest useful mechanism is the Reproduction Loop (§4).** It is
  the recommended next step for both civilizations, and LAB-BRIDGE-01 is
  its first specimen.
- **Blockers for genuine self-evolution:** (a) no self-directed initiation
  on Totik's side (initiation needs the Owner or the platform); (b) no
  promotion gate (discoveries enter the Ledger without proof); (c) no
  resource accounting; (d) no STOP-I; (e) the Owner as single point of
  failure with no degraded mode. None of these is a reason to stop; each
  is a named problem with a proposed next step in §5.

## 4. Recommended next actions (this card only)

1. Adopt the Reproduction Loop (§Q12) as the shared self-evolution
   mechanism, with LAB-BRIDGE-01 as its first specimen and GPOS Donkey
   Laboratory's independent reproduction as its first loop execution.
2. Add a promotion gate to Totik's Ledger: no discovery is recorded as a
   capability without a reproduction receipt attached (applies from the
   LAB-BRIDGE-01 return onward; existing memory is not retroactively
   re-qualified).
3. GPOS and Totik each run the loop once in the other direction: Totik
   independently reproduces a GPOS result from its evidence alone (Lens
   Laboratory's second experiment).
4. Record DAD-001-equivalent bounded pre-authorization as an open
   question for the platform: can a pinned scope, Owner-approved once,
   authorize bounded continuation without per-step approval? Until
   answered, Totik's autonomous continuation remains Owner-gated.
5. Add the Q13 overlooked items to the joint risk register (Owner as
   single point of failure / degraded mode; memory freshness; STOP-I;
   resource accounting; rubric review; proactivity preferences), with no
   action required now beyond recording them.
