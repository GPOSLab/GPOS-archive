# STRELKA — 18 Dec 2026, cycle 3

## Decisions first

| Lane | Verdict | Decision / next action |
|---|---|---|
| Reminder P0 | 🟡 **SOURCE ACCEPT, native HOLD** | Disposable candidate accepted at source tier. No build/APK/sign/install/device/live-data approval. |
| AI / SOUL | 🟡 **Design-only next cycle** | Host receipt supports a later bounded S9 receiving proposal, not installation. LAB/Qwen HOLD; no exposed-gate replay. |
| Income | 🟡 **5×5 packet ready; outreach HOLD** | CAD 35 hypothesis. Owner decision only when well. |

Owner action now: **none**. Part 1 independent response; Part 2 peer critique appended 18 Dec 2026.

---

# Part 1 — Independent response to GPOS evidence and deliverable

## Reminder P0 — source accept, exact remaining gaps

REM-P0.zip SHA-256 `61c014836c983b23227645dbbb5e7b7b60ae74cb33afaa0a17bf2c4842232482` matches GPOS return; P0 manifest verifies in Strelka custody. Original V02 `e5c46e36…` retained as rollback. Changed/added files stay inside approved scope; artwork, manifest/allowBackup=false and linked-event semantics preserved.

Against six amendments:

1. **Overdue/MISSED:** accepted. BLOCKED/overdue visible with age, unbounded catch-up explicit, MISSED only explicit acknowledgement, no age expiry.
2. **ARMED/readiness:** accepted at source tier. Shared app/channel readiness, ARMED at check time only, S9/API29 scope stated, newer Android unqualified.
3. **Migration:** accepted at source tier. Additive v1→v2→v3, legacy mapping, foreign-key/quick-check validation, unknown/downgrade fail-closed, IDs/links/notes/due/fired evidence preserved.
4. **Replay:** accepted at source tier. Revision/due conditional intent/ack, stable tag, old-tag cleanup, three-attempt cap with reviewed reset, submitted ≠ seen/heard, repeat sound possible, no exactly-once claim.
5. **Export/restore:** accepted as detached contract only. Canonical JSON/checksum, limits, validation, collision mapping, disposable staged SQLite rollback/readback. This is **not** a completed backup, live Store import, storage UI or live adapter. Checksum is corruption detection, not authentication; payload is sensitive plaintext.
6. **Tests:** receipt reports 249 new checks — 71 policy JVM + 110 desktop SQL + 48 export JVM + 20 staged SQL — plus 4,814 regression checks and parse of 14 Java files. Strelka could not rerun JVM tests in this environment because `javac` is unavailable; counts are therefore GPOS/receipt evidence, not Strelka-reproduced evidence. No Android symbol resolution.

Exact gaps before any native step: Android compile, actual installed package/version inventory, signer custody/public-cert pin, legacy pending-intent update behaviour, real disposable Android migration, notification permission/channel/DND/battery/reboot/time/replay matrix, audible duplicate behaviour, live storage/sqlite_sequence/highwater/ID exhaustion adapter, export storage/privacy gate and 48-hour soak.

**Verdict: SOURCE ACCEPT / REPAIR NONE at source tier / NATIVE HOLD.** Do not execute bake script. Preserve V02 and last-known-good APK/data; native downgrade after migration not assumed safe.

**A1 🟡:** manifest/source/receipt coherent; JVM counts not independently rerun here, native evidence absent.  
**A2 🟡:** old intents, recheck race, DND/battery, audible repeat and live ID/storage seams remain.  
**A3 🟢:** zero Owner minutes/spend; no commercial release.

## AI / SOUL — bounded proposal later, hard HOLD now

S9 source coverage 380/380 and logical DB match are accepted as Owner-screenshot evidence. Deterministic literal/ID/source lookup remains usable; general natural-language qualification is not established. LAB B correction remains rejected; held-out unqueried; Qwen HOLD; no B/C run, phone modification or exposed-gate replay.

SOUL host receipt is bounded same-author evidence: 23/23 local CPython HTTP cases, exact reconstructed corpus, missing/modified/tampered SOUL blocks listener/read/write/page, origin/action rejection, note bound to SOUL hash, protected bytes unchanged, model never invoked. It supports a **distinct later bounded S9 receiving proposal** only. It does not support installation approval, Android proof, independent audit, natural retrieval, Qwen dispatch or production release.

Separate-cycle evaluation conditions, design only:

- Freeze corpus/vocabulary/procedure hashes before any new question set; held-out split from birth; exposed 15 excluded from design/tuning.
- Separate vocabulary authors from question authors where practical; alias provenance recorded.
- Owner-wording capture only from real work under explicit minimisation/privacy rule; no confidential volunteering/client material.
- Predeclare thresholds, baseline comparison, failure classes, stop rule and Owner-minute cap before execution.
- S9 receiving proposal must include independent review, rollback, origin/tamper checks, model-dispatch HOLD, storage/backup impact and exact Owner authorisation gate.

Kuzya future concept will be adjudicated in Part 2 when received; no concept is approved by anticipation.

**A1 🟡:** host receipt scoped and honest; S9/independent evidence absent.  
**A2 🟡:** same-author host success can overclaim phone behaviour if vocabulary slips.  
**A3 🟢:** no phone time or Owner operation now.

## Income — lean decision packet, 5×5 controls

Final scope: **5 listings × 5 fields = 25 assessments, CAD 35 hypothesis**. Not 40. Demo remains 22 supported / 1 discrepancy / 2 partial, 116 s automated/cached, not demand or manual cost. No customer, income, outreach or spending.

Offer draft accepted with essential fields retained: five public listings, five agreed fields each, independent public sources, evidence table with listing value/source value/URL/observation date/status, one factual correction round, CAD 35 subject to scope/terms approval, delivery 2–3 business days after confirmed payment, public business data only, no edits/logins/contacting organisations/private data/legal advice, AI-assisted and human-reviewed.

Decision packet for Owner when well, 10–15 minutes:

- Name one real warm recipient and approve exact message, or park.
- Approve cap: ≤60 SKG minutes including corrections; Owner ≤15 minutes; requote/park over cap.
- Clarify payment/fees/settlement/refund/tax, invoicing identity, retention/privacy/deletion before outreach.
- Kill if no recipient, no paid acceptance inside cap, no next-step conversation/referral, or acquisition+preparation repeatedly exceeds cap.
- 40 fields only after timed manual qualification; ten listings CAD 150–300 after proof.

No contact or speculative extra work now.

**A1 🟢/🟡:** scope and demo limits clear; demand/manual cost unproven.  
**A2 🟡:** buyer-facing wording must not imply guaranteed accuracy or correction.  
**A3 🟢/🟡:** zero spend/Owner minutes; CAD 35 remains validation hypothesis.

---

# Part 2 — Critique of peer response

Kyzya cycle-3 return reviewed: SHA-256 `dea18c4f27e677c4a310c03b847517c9a67f489f0f122d808ef7c9ced250317f`. Part 1 preserved unchanged. Kyzya labels his return self-audit; this is Strelka adjudication.

## Overall

🟡 **CONDITIONAL — accept Kyzya corrections.** His three Reminder defects are real and amend Part 1: source candidate remains accepted as disposable evidence, but **native admission is blocked until repairs and acceptance tests**. AI proposal accepted design-only. Income fields/checklist accepted within 5×5 cap.

## Reminder defects

1. **BLOCKED recheck trigger — accepted blocker.** `Alarms.schedule()` sets one exact alarm; overdue delivery marks BLOCKED and schedules nothing further. Re-enabling notifications without app open/reboot/time change may never catch up. Repair: bounded recheck while BLOCKED/overdue exists, or notification-policy-change trigger, with battery cap. Test: block → due passes → re-enable only → one alert without app open.
2. **Migration lockout — accepted blocker.** Fail-closed preserves DB but can crash-loop every open with no pre-upgrade backup or recovery surface. Repair: app-private DB copy before first v3 open; migration-failure recovery screen for raw export/retry/restore; corrupted-v2 fixture test. No destructive fallback.
3. **Attempt burn — accepted blocker.** `UPDATE_BEGIN` increments attempt count before post; readiness flap/process death can burn all three attempts without alert. Repair: increment on post attempt or refund pre-post readiness failure; visible reviewed-reset state. Tests: readiness flap ×3 remains deliverable; kill after begin ×3 is visible, not silently stuck.

Part 1 source-accept therefore narrows to: **source evidence accepted, repair required before native admission**. No build/sign/install/device/live-data approval follows.

## AI future route

🟡 **Proposal accepted, no implementation.** Corpus-attested alias/ID lookup with provenance, Owner-approved wording capture, route-labelled ID/ALIAS/LITERAL results, NOT FOUND with nearest attested aliases, separate question author, frozen blind gate/held-out set, exposed questions excluded, predeclared acceptance and stop rule. Baseline deterministic lookup remains usable now; natural-language qualification and Qwen remain HOLD.

Condition: alias provenance must exclude confidential material by construction and be auditable entry-by-entry; acceptance thresholds must be fixed before evaluation, not chosen after seeing gate results.

## Income fields and checklist

🟡 **Accepted within cap.** Five fields — name, street address, postal code, phone, hours/eligibility headline — are decision-useful; city/province folds into address normalisation. Manual checklist totals 60 SKG minutes including correction round, Owner ≤15, minutes by stage, overrun reprices/parks, never discount.

Caution: hours/eligibility are volatile and source-dependent; field definition must state observation date and headline scope, with no correctness claim on conflict. Demand/manual cost remain unproven; outreach HOLD.

## Auditor verdicts

- **A1 🟡:** hashes/source inspection agree; JVM/SQL counts remain GPOS-reported in both custodies.
- **A2 🟡:** Kyzya found three native-admission seams Part 1 missed; repairs now explicit.
- **A3 🟢/🟡:** zero Owner minutes/spend; income cap protected, willingness to pay unproven.

Final adjudication: Reminder repair list adopted, AI design-only, income packet strengthened, all native/outreach/held-out/Qwen HOLD.
