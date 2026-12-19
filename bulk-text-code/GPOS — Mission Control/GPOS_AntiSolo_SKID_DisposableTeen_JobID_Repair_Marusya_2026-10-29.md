# GPOS — Anti-Solo SKID / existing TOOL006 job-ID receipt collision
**Date:** 2026-10-29 America/Toronto  
**Owner instruction:** `GO` following Owner's Teen-first routing direction in the established Anti-Solo SKID chat.  
**Classification:** Existing TOOL006 A05/A06/A07 and Donkey Laboratory Test #1; disposable source-only candidate and observed worker evidence. No second department, new engine, native chat hook or production activation.

## 🍺 Practical finding
The brewery accepted two inspection slips with the **same job number**. A subsequent successful card could have replaced an older receipt under the same ID. That makes it harder to know which worker actually completed what. The original A07 `check_card(card, predecessors)` checked job-ID format but **not** that the ID was unused. The existing `work` path assigns `predecessors[card['job_id']]=entry`, which would overwrite a matching prior entry if that card reached the worker.

The targeted Disposable Teen reproduced **`BUG_CONFIRMED_COLLISION_ACCEPTED`** against the original, unmodified `gpos_tool006_link_slice01.py` with a harmless root job card and an already-present predecessor. This does not prove a live past overwrite happened; it proves the pre-work admission weakness.

## Exact repair — protected original retained
- Existing source: `TOOL006_LOCAL_DISPOSABLE/gpos_tool006_link_slice01.py`, SHA-256 `c701eb288018b16d001af688eefcebac88478a16976ed788063a3fac6af464b3`.
- Previous protected integrated offline archive SHA-256 `74c4a29579ba9950d914d697914a9d7e72fab61f014d5de0599a73a1dfadb966`.
- Source-only **disposable candidate** SHA-256 `93a14f1c66afa159a7014850b84716665cf2666c5d0bfb3db982a391bda03b72`.
- The only change is two added lines immediately after the existing job-ID syntax admission: a comment, then `need(card['job_id'] not in predecessors, 'HOLD_DUPLICATE_JOB_ID')`.
- This reuses the existing A07 hold before any worker call. No original source, worker executable, cloud function or other project source was modified.

## Real disposable evidence
| Stage | What happened | Honest result |
| --- | --- | --- |
| Pre-action Chef scope | Frozen acceptance and protected-original boundaries in `CHEF_SCOPE.md` | Prepared before reproduction |
| Original baseline negative | Invoked the **actual original** `check_card` with a repeated root ID | **BUG CONFIRMED**: erroneous admission, no worker invoked |
| Candidate Teen gate tests | Eight tests: new root/new ID accepted; 3 duplicate-ID variations refused; bad supervisor, missing approval, wrong project refused | **8/8 PASS**, offline Python invoking original existing module semantics with two-line candidate |
| Fresh worker integration | One extracted, disposable copy of the previously qualified batch, applying only candidate A07 file | **4 actual LAB06 native Go worker actions FIRED**: source/evidence/archive/delivery; TOOL006 Slice03 returned `VERIFIED_EXPLICIT_LOCAL_ENTRYPOINT`; Sanity `LOCAL_SANITY_VERIFIED` |
| Prior Evidence Fairy receipts | Prior two exactly pinned records consumed | Verified as **prior** attestations; Evidence Fairy not falsely reported as freshly invoked in this run |
| Independent receipt inspection | Separately reopened **Slice03 and Slice02** JSON results, checked 4 unique job IDs, all FIRED, source hashes, frozen-currentness and no global hook | **14/14 PASS** in same container; not an external independent human or service |
| Checker error | First checker selected both receipt types in a loop and erroneously ended on Slice02's different `decision` schema | First checker **failed**, saved in `TEEN_INITIAL_CHECKER_FAILURE.json`; corrected the *checker only*, without rerunning LAB06 |

**Test-count honesty:** 8 small gate assertions + 14 receipt/source assertions + 1 fresh local four-worker chain. Do not call this 22 independent product tests. The actual four-worker job was executed once. No native Android/Windows/ChatGPT cross-chat proof.

## Crew application — method evidence, not independent character instances
- **Marge/Jenny / Mission Control:** kept a single actionable A07 identity weakness within the Owner's Anti-Solo SKID scope, no KeyGen production.
- **Gertruda/Dobby:** recovered original known-good ZIP and source SHA; preserved it unmodified.
- **Mario / A05–A07 wiring:** identified duplicate receipt-key overwrite risk, chose the existing `check_card` pre-API admission point, no new dispatcher.
- **Donkey / Disposable Teen:** actually executed the gate reproduction, eight candidate cases and one real four-action LAB06 worker chain in an isolated Linux child. Not a standalone autonomous Teen entity.
- **Farnsworth / Evidence-checking method:** separately inspected source/worker receipts, caught that a passing process exit alone wasn't enough; repaired a receipt **checker** selection error without re-running the workers. Same sandbox, not separate agent.
- **Jerry / Sanity:** preserved distinction between admitted source-only gate, executed local workers and authenticated native ChatGPT call. No fake global PASS.
- **Shaun / R-014F:** remains OPEN for unprompted natural crew application in ordinary different jobs. This prompted Teen execution does not close it.
- **Marusya:** additive handoff/pack in existing durable homes, no overwrite of governing CURRENT.
- **Fairies:** existing LAB06 **source/evidence/archive/delivery worker methods executed** once in the integration test; prior separate Evidence Fairy *file attestations* were merely read. No new Fairy, XP or department.

## Verdict / next owner
**GPOS 🟢 GREEN:** a real TOOL006 pre-worker identity collision was reproduced and blocked in isolated source-only candidate; one native Linux LAB06 chain completed with truthful receipts. **🟡 YELLOW:** not activated in the canonical runtime; only the exact offline A07 candidate is tested. **🟠 ORANGE:** ChatGPT-native authenticated project ingress remains unproven, R-014F OPEN. **🟣 PURPLE:** protected original/production replacement and device/host deployment HOLD.

**Independent DM 🟡 YELLOW:** This is a useful scoped repair with actual negative-first evidence. It prevents an ordinary reused ID at the pre-API gate, but doesn't prove safety against a malicious or compromised worker, an authenticated project callback or cross-chat solo drift.

**GPOS STAGE:** Completed this disposable candidate and evidence preservation. Next authorized product use can reuse the candidate/receipt; no immediate repeat of this test. On a genuinely unrelated ordinary work order, perform qualified crew selection and show attributable effects without prompting. **OWNER STAGE:** None now; only a future exact activation/release request would need approval. Do not ask for Grandma tests or downloads.

## 🦴 BONE WATCH / MINING FINDINGS
Candidate: enforce unique job identity **before** write/worker action, and keep output receipt provenance keyed to a stable mission-specific identity. Fits existing R-014F receipt/effect and A07 accountability doctrine. No new numbered Bone, lesson approval, stats or Fairy XP.
