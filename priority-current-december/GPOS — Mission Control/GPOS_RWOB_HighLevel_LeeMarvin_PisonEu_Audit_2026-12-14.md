# GPOS RWOB / HighLevel — Lee Marvin + Pison eu Examiner Audit

**Date:** 14 December 2026 (Toronto)  
**Parent:** GPOS REACTIVATE — DASHBOARD FIRST / PARALLEL EVOLUTION  
**Audit reference:** GHL-EXAM-LEE-PISON-01  
**Status:** INTERNAL AUDIT RETURN · APPLIED_IN_CHAT · NO EXTERNAL DISPATCH  
**Owner authority:** Owner explicitly approved this audit (“даёшь!”).  
**Scope:** Adversarial and fairness review of the internal GPOS technical rationale, internal Design Note draft, Strelka platform review, and Kuzya/Totik architecture review.  
**Decision authority:** Owner remains final authority. This audit cannot approve Carby submission, page construction, account changes, publication, or release.

## 1. Plain-English result

The three technical positions mostly agree on the important safety rules: keep one task source, do not expose private CRM data, do not assume mobile-browser usability, and do not build an adapter before proving the native options fail.

However, the current internal Design Note is **not yet precise enough to submit to Carby**. It uses the broad phrase “native GHL Tasks” where HighLevel actually has two materially different task families: ordinary CRM Tasks and Project Management tasks. They have different fields, lifecycle, APIs, permissions and mobile unknowns. The draft also needs to state clearly that Client App Builder members are documented as being able to view/add Custom Records, but editing existing records, changing status, assigning/reassigning and completing tasks were not established by the reviewed documentation.

No architecture can be selected from the available evidence. The actual authoritative task source, original Build Pack, exact Knowledge v3, account entitlements, roles and volunteer journey remain unverified.

**Audit disposition:** GREEN for the bounded document audit and public-research consolidation; ORANGE for the ambiguity in the current Design Note; YELLOW for architecture feasibility; PURPLE for all existing construction, Carby, account-change and release HOLDs.

## 2. Honesty about the auditor execution

The existing Mission 002 agreement governs the methods:

- **Lee Marvin:** Green Paintbrush (evidence-based verdict), Marvin Twist (unexpected legitimate challenge), You Got a Problem With That? (interrogate claims and demand evidence).
- **Pison eu:** Wasp on the Wall (non-interfering observation), Dissenting Eye (material evidence-backed dissent blocks unsupported GREEN), Disposable Wire (safe isolated boundaries).

The two methods were applied as separate analytical passes in this chat. This is **APPLIED_IN_CHAT**, not two autonomous workers, not a separate Totik/Lens Laboratory execution, not a blind third-party examination and not an external audit attestation. The Mission 002 agreement explicitly says that shared character names/role cards do not prove independent agents, and that a simulated counterpart is not an independent third party.

No direct Shuttle Express dispatch was used. Shuttle Express / FREEZE-01 HOLD remains. No external reviewer was contacted during this audit.

## 3. Sources inspected and custody

The following exact source files were materialized from the existing Library or current conversation and read for this audit. Their originals were not edited.

| Source | Size | SHA-256 |
|---|---:|---|
| `RWOB_Technical_Rationale_INTERNAL_2026-12-14.md` | 34,462 bytes | `ba14b1cf12f2e9313eadf249572e54730a6a8fe2b62fc296eabc45feae8e4eca` |
| `RWOB_Design_Note_INTERNAL_DRAFT.md` | 8,567 bytes | `853bdb57fda93c33a938f4b9fea9a71b96bb22ff4f824dc3b368773e21a354f5` |
| `GHL-STRELKA-PLATFORM-REVIEW-02-Independent-HighLevel-Platform-Review-2026-12-14.md` | 48,091 bytes | `02d7f53de2c06f72932eff35983413ceb4b68b9ec7d14702dc655e1f824eb6b1` |
| `GHL-KUZYA-ARCHITECTURE-REVIEW-02_2026-12-14.md` | 44,423 bytes | `d61a1cd91dec9306d71dfeec194f138aaafb6bcb3860168d1b8b57513f89bc36` |
| `GPOS_Totik_Mission002_Examiner_Exchange_CURRENT_2026-12-09.md` | 4,713 bytes | `6a4a2e586f3de88d2c8890b4856baf4da56650e17acbb93bec3dd3f417efd72c` |
| `GPOS_Lazarus_Teen_LAB04_Commitment_Coverage_Lee_Marvin_CURRENT_2026-12-09.md` | 7,879 bytes | `bf1fda89a4936a78699785afb79abc6c516830fd136eb40f92a2668ce812b0d8` |
| `7GR_CORE.md` v0.3 | 10,726 bytes | `66d78475ed3c70e7a4be514443a21159ba6d4becccebfad12a20718c7c95c721` |

**Evidence boundary:** this was a source-level cross-review of the documents and their cited source indexes. It did not re-open and independently re-verify every HighLevel vendor URL, inspect the actual RWOB account, call an API, run a phone test, or verify any account entitlement. Public-document statements remain claims supported by the cited primary sources in the reviewer reports, not account-level proof.

## 4. Canonical architecture crosswalk — route letters are local labels

A terminology seam was found. The letters A/B/C/D are assigned differently in the three reports. Comparing “Route A” with “Route A” would produce a false disagreement.

Use these names from now on:

| Canonical name | GPOS internal report | Strelka report | Kuzya report |
|---|---|---|---|
| **Native ordinary CRM Tasks** | A / Native Tasks | B | B |
| **Native Project Management tasks** | C / Existing PM | A | A |
| **Client App Builder Web + Custom Object task records** | B / Browser Client App Builder | C | Not selected as a task architecture; Client Portal identity warning discussed |
| **Thin server-side read-only projection over one task family** | D / Secure projection (AI Studio suggested as host) | H / AI Studio or I / App Studio as app surfaces | C |
| **Custom Object in native CRM** | Covered as an alternative / not a separate task master by itself | D | Not separately developed |
| **Dashboard widgets / ordinary Website / Client Portal standard modules / custom links** | Discussed as surfaces and constraints | E–G and J | Portal/Community explicitly not a task architecture |

The letter labels must not be copied across reports. The canonical names above are the comparison key. App Studio and AI Studio are possible application/hosting surfaces for a projection; they do not themselves determine the authoritative task model.

## 5. Findings

### F-01 — One authoritative task source is the strongest shared conclusion

**GREEN · Evidence B/C**

All three positions reject maintaining the same work as separate editable task lists in PM, ordinary CRM Tasks, a Custom Object, a spreadsheet or an app database merely to make a dashboard easier.

A read-only projection may present an existing source, but it must not become a second task master. The current Board and Sheet remain protected and unchanged. The actual current GHL task family has not yet been identified.

**Lee Marvin challenge:** What exact existing task record are we preserving? The documents correctly say that this must be verified, but no report has established the actual account's authoritative task source. “Keep the existing source” is a rule, not proof that a particular GHL task family is already in use.

**Pison eu observation:** do not treat the Board/Sheet being protected as evidence that either is the live GHL task source. The identity of the authoritative record remains UNKNOWN.

### F-02 — Ordinary CRM Tasks and Project Management are different products, not two views of one model

**ORANGE until the Design Note distinguishes them · Evidence B**

Ordinary CRM Tasks are documented around pending/completed and due-date filters such as Due Today, Overdue and Upcoming. Those filters are not workflow states. The reviewed sources do not establish a native multi-stage lifecycle such as In Progress, Blocked, Ready for Review and Accepted.

Project Management has a different hierarchy: Space → optional Folder → List → Task → Subtask. It documents configurable status groups, a single assignee, subtasks, comments, dates, priority and private containers. This is materially richer task semantics.

The APIs are also separate: ordinary task endpoints use Contacts/Locations task API families; PM uses the Projects API. Do not assume one endpoint, webhook, permission or freshness rule covers both.

**Lee Marvin challenge:** The internal Design Note asks whether the native model can support “statuses”, but does not say which model or what lifecycle is actually required. If the intended lifecycle needs review/acceptance, ordinary Tasks cannot be silently described as equivalent to PM.

**Pison eu dissent:** PM's richer status model does not make it automatically the right choice. If Carby only needs pending/completed and the current ordinary-task source already works, PM may add unnecessary seats, entitlement and operating complexity. Requirement first; feature richness second.

### F-03 — PM is the strongest native lifecycle candidate, but remains conditional

**YELLOW · Evidence B/C**

Strelka and Kuzya both conditionally prefer Project Management when a richer lifecycle is genuinely needed and CRM-user seats are acceptable. GPOS's internal report gives priority to identifying and preserving the actual existing task source before selecting a new route. These are not irreconcilable positions.

The PM entitlement evidence is inconsistent across public HighLevel documentation: newer introduction/privacy material describes $497-plan/Labs availability; older setup/API material describes Private Beta or enrolled sub-accounts. No target-account entitlement has been verified.

Additional PM unknowns:
- whether a volunteer can be a restricted sub-account user without unacceptable exposure to wider CRM areas;
- whether Space/Folder/List privacy and direct task links behave as required;
- no per-person view-only access level was established in the reviewed docs;
- whether the normal phone-browser task path works without desktop mode or an app;
- whether status transitions can be restricted to a named reviewer;
- whether task completion/acceptance history is sufficient.

**Lee Marvin challenge:** “PM has the best task semantics” is not the same as “PM is feasible in this account.” The $497/Labs/private-beta wording, CRM seat boundary, mobile path and transition permissions are hard gates, not footnotes.

### F-04 — Client App Builder + Custom Object is a real candidate, not a proven task workflow

**ORANGE for task-edit claims; YELLOW as a conditional alternative · Evidence B/D**

Strelka identifies a member-oriented route: Client App Builder Web with one Custom Object as the task authority. This could be relevant if volunteers should be Client Portal members rather than CRM users.

However, the reviewed Client App Builder documentation supports members viewing and adding Custom Records. It does not clearly establish member editing of an existing record, changing status, assigning/reassigning another member, completing, commenting or attaching files for the proposed task workflow.

The member/contact identity is not automatically the same as a CRM sub-account task-user identity. “Own Records” association is not proof of task assignment semantics. Company/All/Public visibility settings are not interchangeable with a private team task workflow.

A Custom Object route would also create a new task authority unless the actual existing task source is already that Custom Object or Carby explicitly approves a change. It must not be added alongside existing ordinary Tasks or PM for the same work.

**Lee Marvin challenge:** “Can members view/add a Custom Record?” does not answer “Can a volunteer update their assigned task, change status, or complete it?” Those are different operations.

**Pison eu dissent:** lack of documentation is not proof that member editing is impossible. Keep the route YELLOW and test it with synthetic users in an authorized test account; do not reject it solely from silence, and do not recommend it as proven.

### F-05 — A read-only projection can solve a presentation boundary, but not the whole workflow

**YELLOW · Evidence C**

Kuzya's Architecture C and GPOS's secure-projection route are aligned: one server-side read-only projection over exactly one authoritative task family, only if native routes fail a real privacy or mobile requirement.

A projection introduces its own identity map, per-request authorization, secret custody, pagination/total reconciliation, freshness states, rate-limit/backoff handling, cache isolation, monitoring, hosting cost, named maintainer and recovery plan. The service token must never reach the browser.

A read-only projection also does not complete tasks. If a volunteer follows a deep link into native HighLevel to edit/complete, the user may face a second login and interface switch. A write path is a separate, higher-risk design and is not authorized.

App Studio / Marketplace signed user context is a potentially useful in-CRM identity surface; AI Studio is a possible standalone web-app host. Neither removes the need for record-level authorization or a named maintainer. Neither is a reason to build now.

### F-06 — A Dashboard is not automatically a task board

**GREEN for the distinction · Evidence B**

Strelka found no documented Project Management task widget in the reviewed Dashboard Widget Gallery. Custom dashboards are analytics/reporting surfaces; their exact row-level task presentation and edit behavior are unknown.

Ordinary Websites/Funnels do not have documented dynamic Custom Object task binding in the reviewed support matrix. Standard Client Portal modules provide member-facing content and community/event features, not a native task-management family. Custom menu links and magic links provide navigation, not task-record authorization.

A visually attractive dashboard can still fail if it sends volunteers into a CRM screen they cannot access or if it only shows a stale/partial summary.

### F-07 — Identity and permission are the highest-risk design boundary

**ORANGE · Evidence B/C**

Keep these identity types separate:
1. CRM sub-account user — native task assignee and PM Space member.
2. Client Portal contact/member — member-facing portal identity.
3. OAuth/PIT service credential — application/location access, not a volunteer identity.

A page being visible does not prove that each task record is authorized. A filter, hidden link, task assignee label, Only Assigned Data setting, Space privacy or API token must not be treated as interchangeable authorization controls.

Ordinary CRM Task multi-object association visibility may widen access: the reviewed source says access to any one associated record can expose the task. This requires a synthetic test or association restriction before real task data is displayed.

### F-08 — Mobile-browser usability remains completely unproven

**YELLOW · Evidence D for actual account**

All reports correctly distinguish:
- a HighLevel native mobile app from the HighLevel website in a phone browser;
- a Client App Builder Web app from its separate Mobile project type;
- a responsive page from a complete task journey.

No actual phone-browser test was performed. The minimum journey remains: open one bookmarkable URL → authenticate once → see only permitted tasks → open task → perform the required action → return to the same filtered list, without desktop-mode switching, compulsory app installation or an unacceptable second login.

### F-09 — Webhooks, API and freshness must not be conflated

**YELLOW / ORANGE · Evidence B/C**

The ordinary CRM Tasks and PM task APIs are separate. The general webhook documentation lists TaskCreate, TaskComplete and TaskDelete, but does not establish complete PM-task event coverage or every update needed for assignment/status freshness.

For a small initial hub, a supported native refresh or bounded on-demand read may be simpler than adding webhook machinery. If a projection is later approved, it must distinguish valid-empty, incomplete, unavailable, unauthorized, stale and unsupported. A failed or partial read must never be displayed as “no tasks”.

### F-10 — Retention windows are not backups

**YELLOW · Evidence B**

The reports distinguish rolling audit-log retention, deleted-task restore windows and post-cancellation data retention from a complete backup/export/point-in-time restore. Do not describe the two-month deleted-task restore or 60-day audit logs as a backup strategy. Any retention/export policy needs Carby's approval and an authorized custodian.

### F-11 — The internal Design Note needs a surgical correction before Carby

**ORANGE · Internal document correction required; no submission**

The current draft is appropriately marked internal and not ready. Its general rule — inspect the existing native source first and keep one task record — is sound. But it should be tightened in four places:

1. Replace generic “native GHL Tasks” with explicit alternatives: **ordinary CRM Tasks** versus **Project Management tasks**. State their different lifecycle capabilities.
2. Make the Custom Object/Client App Builder alternative conditional on proving member edit/status/assignment/visibility and obtaining approval for a new authoritative task model. “View/add” alone is not enough.
3. Add the PM entitlement-documentation conflict: $497/Labs guidance versus older Private Beta wording. Actual sub-account entitlement must be checked.
4. State that mobile-browser usability, task-level permissions, and any one-login journey are field-test requirements, not vendor-documented facts.

Do not change the original draft in this audit. Prepare a separate revised candidate only after Owner chooses that next operation. No Carby submission is authorized by this audit.

## 6. Lee Marvin — adversarial challenge record

The following challenges survived and must remain visible:

1. **What is the actual task master today?** UNKNOWN. The report cannot select a new family until the permitted account inspection and governing Build Pack/Knowledge v3 identify it.
2. **Does ordinary Tasks meet the required lifecycle?** Only if pending/completed is sufficient. Due buckets are not workflow statuses.
3. **Can PM volunteers be safely restricted?** Not established by public docs alone; test the whole sub-account and record boundary, not just the page.
4. **Can a member edit a Custom Object task?** Not established. View/add is not edit/complete/reassign.
5. **Does the mobile journey work?** No field evidence. The separate mobile app does not prove browser usability.
6. **Can a dashboard widget act as the task board?** No documented PM task widget found; do not infer it.
7. **Do task webhooks keep PM state fresh?** Not established. Do not assume ordinary task events cover PM.
8. **Is completion acceptance?** No. Acceptance needs an actual supported state/role control or a separate review step.
9. **Does a read-only projection complete the workflow?** No. Native deep-link edit may introduce a second login; write access requires a separate approval and review.
10. **Are we overbuilding?** If the existing native task route passes permissions and mobile acceptance, no adapter should be built.

No challenge authorizes changing an account, enabling Labs, creating users/tasks/objects, generating credentials, using live client data, or building pages.

## 7. Pison eu — fairness and evidence audit of the examiner

The following controls were applied:

- Strelka's remit was broad platform research; Kuzya's remit was architecture and failure boundaries. Their reports are not identical test protocols, so do not score them as if they answered the same question.
- Their strongest overlapping conclusions are consistent: one task authority, distinct CRM/member/service identities, PM's richer lifecycle but conditional entitlement, mobile unknown, and no unapproved build.
- Strelka's member/Custom Object route is not contradicted by Kuzya's warning that the standard Client Portal is not a task architecture. A Custom Object task model in Client App Builder is a distinct candidate; its editing and assignment semantics remain unproven.
- Kuzya's conditional PM-first preference does not disprove GPOS's existing-source-first rule. If PM is already the authoritative source and passes requirements, preserve it. If ordinary Tasks are the current source and pending/completed is enough, do not replace it merely for richer features.
- No unsupported GREEN was awarded. No account-level conclusion was upgraded from public documentation.
- Missing documentation was kept as UNKNOWN rather than converted into “impossible”.
- No partner was treated as having approved or accepted the GPOS recommendation.
- Lee's challenge criteria were not changed mid-review to force a preferred result.

**Observer limitation:** because both methods were applied in one assistant conversation, Pison eu did not independently observe a separate Lee Marvin agent. This audit therefore does not satisfy the Mission 002 independent-agent/blind-exam condition. It is a useful internal adversarial review, not an external independent attestation.

## 8. Consolidated decision logic — no architecture selected

Use this order only after the actual requirements and source are recovered:

1. **Identify the current authoritative task family** in the authorized account, without changing it.
2. If that source is ordinary CRM Tasks and pending/completed is sufficient, test its permissions and mobile journey before proposing any new model.
3. If richer lifecycle, subtasks, private workstreams or review states are required, test existing Project Management entitlement, CRM-user access, Space privacy, direct links, mobile browser and transition controls.
4. If volunteers must be members rather than CRM users, test Client App Builder Web + one Custom Object using synthetic records. Prove view, add, edit, status, assign/reassign, team visibility and offboarding. Do not assume those operations from the current docs.
5. Only if native routes fail a required privacy/mobile condition, consider a read-only projection over exactly one authoritative family, with a named maintainer and credential custodian. Do not enable writes in v1.
6. Keep news, events, speakers and profiles separate from task authority. Their page/content model and audience require their own approved requirements.

No route wins by feature count. A failed privacy, permission or required mobile criterion cannot be averaged away by visual quality.

## 9. Owner / Carby gates and prohibited actions

Unchanged:
- Original Build Pack and exact Knowledge v3 remain unverified.
- Actual Sites access, task family, plan, roles, audience and volunteer permissions remain unverified.
- Existing Board and Sheet remain protected.
- No pages, task records, Custom Objects, workflows, users, permissions, Labs, API tokens, Cloud, Git, domain, webhook or integration changes.
- No client/volunteer data, credentials or private internal brief sent to reviewers.
- No Carby submission, team publication or release.
- Shuttle Express / FREEZE-01 HOLD remains.
- LAB19 RED; R-014F OPEN; STOP-I unqualified.
- No new qualification, Bones or XP awarded.

## 10. 7%GR disposition

**Next defined job:** prepare a corrected internal task-list Design Note candidate, using canonical task-family names and the conditional decision logic above, then obtain the exact governing Build Pack/Knowledge v3 and permitted account observations before final recommendation.

- **A evidence:** exact source files were read and locally hashed; original files remain untouched.
- **B evidence:** the reviewers cite primary HighLevel documentation. This audit did not independently re-open every cited vendor page.
- **C evidence:** cross-document architectural conclusions and the conditional decision logic.
- **D / UNKNOWN:** actual account entitlement, authoritative task source, identity boundary, permissions, mobile path and Carby's detailed requirements.

**Readiness:** GREEN for this bounded internal examiner audit; YELLOW for a corrected internal Design Note candidate; YELLOW/ORANGE for actual platform feasibility; PURPLE for construction, submission, publication and release gates. The 7% stop rule is met for generic public research: another broad survey is not the next useful operation. The next useful work is exact-source and account-specific verification under existing authority.

## 11. BONE WATCH / MINING FINDINGS

Candidate reusable findings, not new qualified Bones:

- **Canonical Task-Family Crosswalk:** prevent ordinary CRM Tasks, PM Tasks, Custom Object records and read-only projections from being conflated by route letters.
- **Task Authority Gate:** identify the current master before proposing a new task model.
- **Member-Action Evidence Gate:** view/add does not prove edit/status/assign/complete.
- **Identity Boundary Matrix:** CRM user, Client Portal member/contact and service credential are different identities.
- **Mobile Journey Acceptance:** test the whole user path, not a responsive screenshot or separate mobile app.
- **Dashboard-vs-Task-Engine distinction:** analytics widgets and navigation links are not a task board or authorization layer.

No Bone ID or XP awarded. Dedupe candidates against existing GPOS mechanisms before any qualification.

## 12. Marusya checkpoint / receiving state

- Original internal rationale, Design Note, Strelka return, Kuzya return, examiner agreement, LAB04 procedure and 7GR Core were read and preserved unchanged.
- This audit is an additive receipt. It does not overwrite or promote any source.
- **Current state:** internal audit complete; Design Note correction required; account/brief verification pending; no architecture selected.
- **Next action:** Owner may authorize a separate internal-only revised Design Note candidate. Do not send it to Carby until the governing brief and account-specific requirements are recovered and the Owner approves the client-facing version.
- **Provenance:** this is an in-chat application of existing Lee Marvin and Pison eu methods, not an autonomous worker run or external Totik examination.

**GPOS OPINION:** ORANGE for the current Design Note's task-family ambiguity; YELLOW for architecture; GREEN for the bounded audit.  
**DM OPINION:** AGREE. The most valuable repair is precision, not another round of generic research.  
**Owner authority and all existing HOLDs remain unchanged.**
