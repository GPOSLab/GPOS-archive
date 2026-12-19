# GPOS Universal APK Builder 1.0 — RC8, historic R&R CI handoff HOLD regression

Date: 2026-10-21 (Toronto). Scope: **one existing Universal APK Builder**, existing Production Department, repo `GPOSLab/GPOS-Reminder-Dispatch`, branch `gpos-universal-apk-builder-v1-intake-lab`, initial HEAD `5567af22d6ffa3cd20d2442a4de7920374b56d77`. **R&R File Rescuers is the historical build specimen, not this project's product/current record.**

## Protected starting point
Existing factory CURRENT `/GPOS/Production Department/GPOS_APK_BUILDER_EVOLUTION_CURRENT.md` (41,743 bytes, SHA256 `787f4c07a8f5db444d4ce032d57362c360802084e516e99af47ad065f4364673`) still records RC7 isolated Runtime QA, 166/166 original PPF/Source Ferry tests, no Universal Builder Android compilation and Shaun R-014F OPEN. Historical R&R APK built on 2026-10-01 through a **different**, older PPF lab branch and must not be claimed as RC7/RC8 builder output. Existing RC4 source-pinned manual ticket and RC7 offline Gradle Station were not changed.

## Pre-decision learning actually fired
At **2026-10-21T21:45:59.841850+00:00** (17:45:59 Toronto) explicitly executed ORIGINAL `LearningRuntime.mission_brief` via original RC7 `learning_v05_predecision.py` with source DB exact SHA256 `435276dc5a28f59d366bed41fd60281453d046ad90cbde95f0f49a8da04a1b8d`, original engine exact SHA256 `b269ec04c58cacd0e0a3077e3442d51af0ae00e23ed127feadf273a606a739ca`. Query: Source Ferry original Android source fingerprint, R&R PPF Gradle workflow, identity/revision/approval, stale authority. Returned Point **5** relevance 0.1492, Point **6** relevance 0.1250 (both `PENDING`); 7 experiences, 7 lessons, **0 Owner approvals, 0 pattern trials**. Source DB unmodified. **These are retrieval scores, not approved policy or independent improvement statistics.** User asked only to continue ordinary Universal APK Builder work, without instructing a particular learning lesson; this is an explicitly manually invoked original Runtime, **not a built-in automatic chat hook**. Natural automatic Shaun R-014F remains OPEN.

**Before new audit, prediction:** Historic R&R workflow's PPF build may lack source-revision and Owner-approval binding even though its produced APK is authentic. SHA-256 from a later artifact or source mirrors is not enough for build authorization. New QA step should refuse direct legacy-workflow reuse rather than try a build. Candidate arose from Point 5 (modular evidence contract) plus Point 6 (stale authority risk); old RC7 engineering concerns were known previously, so no claim that the lesson uniquely discovered the hazard.

## Executed new smallest safe action (read-only QA, no new gate)
Recovered actual GitHub **blob-exact** existing inputs via source archive and current GitHub readback:

| Evidence input | Exact Git SHA-1 blob |
| --- | --- |
| Historical `.github/workflows/ppf-rr-apk.yml` from `ppf-lab-v0.1` | `d00420420d7fc74f619e98a235ad4cadfbc30e29` |
| Universal Builder `manual_build_ticket.py` | `380713671abfcab11ce0fb555734c0db0fd01ad5` |
| RC4 `qa/RC4_MANUAL_APPROVAL_REQUIRED.json` | `5112900d9ed9b926b95cf9d538fe79feeb977a3d` |
| RC7 `gradle_station.py` | `cf048f55036093f68ba445545d1060dd56d86d0f` |

Read-only `rc8_historical_workflow_handoff_audit.py` in existing QA lane checks those pinned objects before interpreting any bytes. It observes `push` and `workflow_dispatch` triggers and a direct PPF build action in the historical workflow, **without explicit exact source pin or Owner-approval job condition**. The present, separate RC4 source ticket contains fingerprint and source validation and says `owner_build_authorized=false`, `build_executed=false`, `decision=HOLD_BUILD_APPROVAL_REQUIRED`. The RC7 Gradle Station checks Gradle binary integrity but is not a PPF/source approval bridge. Result exactly `HOLD_UNGUARDED_HISTORICAL_WORKFLOW_NOT_REUSABLE_DIRECTLY`. The audit returns CLI exit 0 ONLY for successfully diagnosing that HOLD. It does not authorize any action.

Donkey unit contracts: **14/14 PASS** including true historic trigger detection, changed same-length workflow content, tampered Owner flag, tampered source snapshot, tampered ticket code, tampered Gradle Station and missing source. Fresh repo-layout replay: **14/14 PASS**. Standalone Shaun/Jerry verifier (not importing RC8 auditor) checked source blobs, chronology, current ticket rejection, original RC7 ZIP CRC/member parity and original learning DB: **22/22 PASS**. This is automated adversarial review, not autonomous or human specialist execution. No test under actual GitHub hosted runner, no real Gradle invocation, no Android runtime.

## Consequential choice and preservation
Do **NOT** copy or invoke the old R&R workflow; retain and reuse the existing RC4 approval ticket plus original Source Ferry / PPF only after independent toolchain/resource review and new explicit Owner authorization. New code is additive *QA and fixture only*, no new compiler/runner/department/authorization layer. Original Grandma APK Builder v0.99 remains historical protected LKG and unavailable as a qualified execution engine.

Current held outputs: **no RC8 APK, no CI dispatch or new paid usage, no source edits to R&R, original PPF, Source Ferry, RC4 ticket or RC7 Gradle Station, no signing, no phone/Android install, no Grandpa contact, no Remote Desktop Commander**. A historic successful R&R APK must not become a Universal Builder RC8 compile claim.

## Shaun/Jerry findings and next boundary
- **Jerry:** exact workflow file hash is required before static conclusions; merely finding a `SHA-256` somewhere is not a source-bound Owner gate. A successful QA detection of HOLD is **not** build readiness. Verifying postconditions rather than green process labels matters.
- **Shaun:** previous RC7 manual recovery and current explicit v0.5 call are real, but no automatic cross-chat startup callback was demonstrated; R-014F stays RED/OPEN. No controlled counterfactual or Pattern Evaluator trial was performed. An historic workflow's source may become stale, so distinguish verified Oct 1 history from present authorized production.
- **Gertruda/Marusya:** artifact pins, source provenance, chronological receipts and separate project identities preserved. Earlier CURRENT copied forward unchanged beneath the addendum.
- **Donkey Laboratory:** two-stage actual file/hash tests and failure injection; no new APK build. The *positive* result is a demonstrated rejection of an unsafe direct workflow handoff, not a release green.
- **Bone Smuggler:** reuse candidate for pre-decision evidence binding; no Owner-approved new Bone, XP or promotion.

**Next gate**: only if separately authorized, design and qualify a one-shot manually gated CI handoff with source SHA and debug-key/quota controls; do not migrate/copy historic `push` workflow unguarded. Existing owner/cost/privacy gates remain unchanged.
