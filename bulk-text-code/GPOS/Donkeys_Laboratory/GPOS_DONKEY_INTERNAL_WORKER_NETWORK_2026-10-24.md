# GPOS Donkey Lab — Internal Worker/Tool Network — Bounded Real-Worker Probe

**Date:** 2026-10-24 (America/Toronto)  
**Mission:** Existing factory network: Owner → Chef/DM coordination → department heads → qualified worker and tool → supervisor evidence return → Mission Control/Owner gates. Discover what already works before adding architecture.  
**Authority:** Owner asked for a real test of how GPOS specialists, Fairies and tools interact. No source overwrite, no deployment, CI, signer, permanent key, phone control, or new factory.

## Sources already recovered
- Canonical Production Cycle: Marge Master Brief → Jenny producer-specific technical briefs → relevant qualified producer(s) → actual QA → Karren/Farnsworth/Spike as applicable → Marusya.
- TOOL006/Mission Control: A01 work order; A03 currentness/TOOL005; A05 qualified capability selection; A06 pre-action/fire manifest; A07 required-effect interlock; A09 return latch; A10/A11 evidence reconciliation/receipt.
- TOOL005: Ray/Jim exact target/currentness method owner; not a job-card dispatcher. TOOL003 Pumpkin: break repeated loops.
- Chef: coordination/anti-bloat, not a replacement for independent QA, Marge/Jenny, or Owner gates. Proposed chairing function is Owner direction in conversation, **not proven autonomous runtime**.
- Existing Fairies v0.2 RC1: Source Fairy implemented as a bounded Go source snapshot/verification worker. Delivery Fairy, Archive Fairy and Evidence Fairy are NOT IMPLEMENTED in the original source registry.
- Earlier 2026-10-21 Cellar Test 003: 20/20 contract classifications, yet real automatic TOOL006 event-linked dispatch still unproven; a cached valid receipt can mislead static inspectors.

## The real test (not a newly deployed dispatcher)
The *original unmodified* `GPOS Fairies v0.2 RC1` `main.go`, `source.go`, `registry.json`, `workshop.html`, and `go.mod` were copied to a disposable directory. A new **test-only** Go file calls the original `App.Handler()` through Go's in-memory `httptest`. It uses a disposable text source and existing Source Fairy API; no network server, new package dependencies, source editor, credentials or phone actions. `GOPROXY=off`.

First compilation attempt: test harness failed due to unused `net/http` import. Removed the unused import in the disposable test only; did not change original GPOS app code. Second execution: **7/7 observation assertions PASS**. **These are observational tester passes, not 7/7 end-to-end factory capabilities passing.**

| Probe | Observed original worker output | Capability verdict |
| --- | --- | --- |
| 01 Assigned Source Fairy, supported validation | `SOURCE_VALIDATED` | **PASS** (bounded source validation) |
| 02 Unsupported action `build-apk` | `NO_SUCH_ACTION` | **PASS** (refuses untrained function) |
| 03 Missing source worker session token | `UNAUTHORIZED` | **PASS** (local API security) |
| 04 Export without separate approval | `OWNER_APPROVAL_REQUIRED` | **PASS** (existing export gate) |
| 05 Job card marked `assigned_worker: delivery` sent to Source Fairy | `SOURCE_VALIDATED` | **GAP** — worker did not reject wrongly addressed card |
| 06 No `job_id` in supposed task card | `SOURCE_VALIDATED` | **GAP** — worker did not demand job binding |
| 07 Unexpected `supervisor: unknown-department` | `SOURCE_VALIDATED` | **GAP** — worker did not check supervisor identity |

**Precision:** The `assigned_worker`, `job_id`, and `supervisor` JSON members are additional *test-only card fields*, not part of the original Source Fairy API request schema. Go JSON decoding ignores unknown fields by default. Therefore the observed gaps are in **missing Job Card → Worker / Mission Control interface integration**, not proof of a regression of an already promised Source Fairy feature. The worker never claimed job-card supervision. The supervisor/dispatch layer is supposed to validate assignment before calling it.

## Actual implementation status
- **Documented roles:** GREEN. Source Fairy, TOOL005 Ray/Jim, TOOL006 Mission Control, Marge, Jenny, Chef anti-bloat, QA & owner gates have defined responsibilities in existing records.
- **Original bounded Source Fairy worker:** GREEN for existing validate/export/verify functions and associated offline tests; exact original worker was exercised again here against validation, permissions and unsupported action.
- **Card identity / capability routing from supervisor to worker:** **NOT IMPLEMENTED end-to-end**, or at minimum no implementation was found in the tested original Fairy API. The original API is not a universal worker scheduler.
- **Job-ID receipt association / cards returned to their actual supervisors:** **NOT PROVEN**, no transport or persistently running supervisor loop tested.
- **Department-head meeting and autonomous multiworker activity:** **NOT PROVEN**. Human-language method roles currently compose through Mission Control; do not claim background people or agents.
- **Automatic conversation-level dispatch independent of Owner reminder:** **RECURRENCE OPEN** (Shaun R-014F). The user's reminders in this conversation are evidence it is not reliable.

## Smallest appropriate repair within existing architecture
1. **Chef + DM / Mission Control A01/A05/A06:** one bounded pre-brief only for substantial jobs; choose already-established department heads and task ownership. Reuse card/manifest and receipt formats, not a new dispatcher.
2. **Existing A05 capability check BEFORE invoking a worker:** card binds `job_id, project/target revision, responsible department/head, worker name/id, allowed tool/method, authorization, inputs, expected artifact/receipt, negative constraints, time/resource limit, return supervisor`. If mismatched or unqualified: **RETURN/HOLD before invocation**; the worker should not be asked to improvise.
3. **Existing worker boundary:** if a worker API later accepts assignment context, verify that it rejects wrong-worker and unsupported-card requests. Do not blindly change the original Fairy API, which currently has no card fields.
4. **Existing A10/A11 / department supervisor:** check signed/hashed or independently traceable actual output, match source/job/version, attach missing/fail reasons, and return to Chef. Names or static ZIP alone do not prove executed tasks.
5. **NEXT PRODUCT MISSION:** exercise this on the existing KeyGen LAB04 source-handoff and build route, not on an invented unrelated project. Retest only those new binding checks plus minimum useful regression; don't rerun cryptography or use paid CI for ceremony.

## Mission Control / crew methods actually applied
- **Ray/Jim/TOOL005:** retrieved exact current role/source semantics rather than assuming TOOL006 owns memory.
- **Gertruda + Jerry:** separated already-decided workflow from missing executable card interface; exposed name-only FIRED risks.
- **Jenny + Mario/Luigi perspective:** assigned the failure to the supervisor-to-worker dispatch seam, not to the Android KeyGen crypto or imaginary missing compiler.
- **Source Fairy:** **REAL WORKER EXECUTED** through original Go `App.Handler()` on a disposable in-memory API fixture; local validation, negative permissions and unsupported action observed.
- **Donkey/Farnsworth method:** seven observation assertions, separately interpreted successes versus missing end-to-end feature; no fake global GREEN.
- **Shaun/TOOL003:** kept repeat failures/automatic routing open; stop adding docs or new labs instead of fixing the narrow relationship.
- **Chef (anti-bloat):** select one narrow existing-method repair, not a new headquarter, test harness framework, or human ritual for each tiny action.
- **Marusya:** this supplementary new evidence packet does not overwrite existing current authority; Owner's clarified Chef chair proposal and open interface gap are documented here for the next project-state handoff.

## Conclusion
**GPOS verdict:** 🟡 EXISTING ROLES/PROCEDURES ARE NOT THE SAME AS AN END-TO-END SUPERVISED WORKER NETWORK. The real Source Fairy works in its limited domain, but job-card identity/return has not been integrated.  
**DM verdict:** Prioritize the smallest A05/A06/A10/A11 job-binding bridge on the ongoing KeyGen LAB04 source-handoff mission, then return immediately to the real Android build. Do not build another worker system first.

## BONE WATCH
Existing issue strengthened: tool/worker supports a job ≠ tool/worker knows the assignment, supervisor and return identity. Proposed reusable finding requires appraisal/merge into current Mission Control A05/A06/A10/A11 and R-014F. No new Bone/XP and no broad-architecture qualification.
