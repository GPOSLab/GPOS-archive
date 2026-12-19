# CURRENT — Memory Workbench LAB09 external chat observation retrieval candidate

**Date:** 2026-12-07 (America/Toronto)  
**Home:** Existing `/GPOS/Tool Room/TOOL-006 Mission Control/`  
**Parent:** LAB08 reuse/admission receipt (Library file ID `file_000000006a1c81f590efb3ceeb000f9b`); external bridge diagnostic (Library file ID `file_0000000046c881f5a59dab8a40fb4cf2`).  
**Owner direction:** continue existing memory/database repair; Grandpa remains reserved for Muse, Grandma remains the control interface.

## Plain meaning
Chat Catcher already stores ordinary EXTERNAL chat observations, but the existing Mission Brief searched signals and experiences, not those raw EXTERNAL chat observations. The result was: captured and deduplicated, but not findable through the normal Mission Brief path.

LAB09 tests a small additive repair in a disposable copy of the existing Learning Runtime. It adds a separate read-only candidate list for EXTERNAL chat observations, and passes the exact mission key through the existing CLI and GUI Mission Brief entry points.

## Source-derived defect
- Original `ObservationAdapter.detect_signals` emits `SAMPLE` for supported file/image/etc. evidence, but returns early for non-OWNER actors. An EXTERNAL ordinary chat therefore remains an observation with no Runtime signal.
- Existing `mission_brief` returns `interaction_signals`, `similar_experiences`, approved lessons and other current material, but does not search the `observations` table directly.
- Existing GUI Mission Brief supplied query, mission type and project only. Existing CLI `brief` likewise supplied query, mission type and project only. Even a new engine lookup would not be visible in those ordinary surfaces unless the exact mission key is passed.

## Candidate repair
1. Add `relevant_external_observations(...)` as a read-only lookup.
2. Search only `actor=EXTERNAL` and `source_kind=chat`.
3. Require both exact `mission_key` and exact `project_name`; if either is absent, return no external chat candidates.
4. Apply the existing tokenization/normalization style for a lexical relevance shortlist; this is not semantic retrieval.
5. Preserve observation ID, source, source refs, fingerprint and metadata for provenance.
6. Mark each returned item `UNVERIFIED_EXTERNAL_CANDIDATE` and `promotion_state=NONE`.
7. Do not create signals, experiences, lessons, scores, permissions, or learning promotion during retrieval.
8. Do not trust external metadata (including a claimed `learning_target=BOTH`) to widen project/mission scope.
9. Keep file/SAMPLE retrieval on its existing separate route.
10. Add explicit Mission key input to the existing GUI and `--mission-key` to CLI `brief`.

## Test evidence
<badge color="success">26/26 targeted assertions PASS</badge>

- Exact mission+project candidate returned with original source reference and fingerprint.
- Wrong mission and wrong project do not receive the target observation, even when external metadata claims `BOTH`.
- Missing mission key and unrelated query return no external chat candidate.
- Assistant chat and EXTERNAL file evidence are not misclassified as EXTERNAL chat candidates.
- File/SAMPLE signal path remains intact.
- Exact replay remains deduplicated.
- Retrieval is deterministic and read-only; experience IDs, lesson states and table counts unchanged.
- No new experience, lesson, score or trial; schema remains version 5.
- Fresh process recovers the same source-bound candidate.
- CLI `brief` returns the candidate when both scopes are supplied and returns none without the mission key.
- GUI source compiles and the Mission Brief handler passes the explicit mission key. GUI was **not launched**; visual layout/interaction acceptance remains pending.

Existing regression suites on the disposable candidate copy:
- Learning Runtime v0.5: **44/44 PASS**.
- Hermes cross-scope suite: **5/5 PASS**.

## Important limits
- This is a **LOCAL CANDIDATE ONLY**, not a patch to the installed runtime or any protected original.
- It retrieves observations already captured; it does not create a native all-chat hook or automatic intake.
- Mission/project matching is a relevance boundary, **not an access-control/security boundary**. The application still needs its existing authorized storage/permission controls.
- A source reference proves provenance association, not teacher identity, authority, truth or permission.
- The lexical shortlist can miss paraphrases and can return weak matches; human appraisal remains necessary.
- No actual Kuza/Muse/BENDER output was used. All LAB09 chat content was synthetic.
- No live PostgreSQL writes, device actions, external calls, code deployment, lesson promotion or training qualification occurred.

## Current state and next turn
- 🟢 Explicit shared-Library cross-chat retrieval: one user-triggered source+marker readback is demonstrated in the Owner-provided screenshot. Full handoff-content audit remains partial; unattended retrieval is not proven.
- 🟢 LAB09 local retrieval candidate: 26/26 targeted checks and 49 existing regression tests pass in disposable copies.
- 🟠 Ordinary external chat retrieval: candidate repair exists, but original app/runtime not patched or deployed.
- 🟠 Automatic all-chat intake/activation: still open (R-014F).
- 🟡 GUI visual acceptance and independent code review: pending.
- 🟣 Production source patch, device installation, external platform access, live database write, lesson promotion and BENDER training remain Owner-gated.

**Next turn:** Marge reviews the Mission Brief usability; Kolobok checks the actual rendered UI when an authorized disposable visual run is available. Mario/UFO/Gadget prepare the smallest source patch/diff for Owner review. Donkey retains negative and stale-source checks. Grandpa stays with Muse. No further PostgreSQL registration without a separate explicit GO.

## Jerry / Marusya / Bone Watch
- **Jerry:** Mission key is a required usability handoff; the old CLI/GUI silently omitted it, so an engine-only fix would have remained invisible.
- **Marusya:** this is an additive LAB09 checkpoint; LAB08 and the eight-source registration remain historical source/evidence, not overwritten.
- **Bone-mining candidate:** capture, deduplication, retrieval and lesson promotion are separate acceptance gates; external source role and exact mission scope must survive the handoff. Candidate only; no Bone ID or XP awarded.
