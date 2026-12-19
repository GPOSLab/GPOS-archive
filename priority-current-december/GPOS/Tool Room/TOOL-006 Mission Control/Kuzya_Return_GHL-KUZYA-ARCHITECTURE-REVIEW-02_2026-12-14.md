# GHL-KUZYA-ARCHITECTURE-REVIEW-02 — Independent Architecture Review: HighLevel Team Hub

**Reviewer:** Kuzya / Totik
**Date:** 2026-12-14
**Status:** Assessment only. No implementation, account access, live API call, prototype, or deployment is authorized or implied.
**Evidence basis:** Public HighLevel help and API documentation only, checked 2026-12-14, plus architectural reasoning. Synthetic examples only (“Prepare agenda”, “Review public announcement”).

## Executive verdict

Do **not** start with a custom adapter. Start by testing the simplest native design in a synthetic/test account.

My conditional preference, in order:

1. **Architecture A — Native Project Management, volunteers as restricted sub-account users** — preferred *if* the account is actually entitled to Project Management, *if* volunteers may safely be sub-account users, and *if* the native mobile-browser path is usable without desktop mode or an app install. It is the only native option documented with Spaces/Lists, private containers, configurable statuses, subtasks, and a read-only-scoped Projects API.
2. **Architecture B — Native ordinary Tasks, volunteers as restricted sub-account users** — preferred if Project Management is not entitled and a simple pending/completed lifecycle is genuinely enough. It is simpler and more widely available, but it cannot honestly represent “ready for review” versus “accepted” as task states.
3. **Architecture C — Thin, server-side, read-only mobile projection over exactly one authoritative task family** — justified only if A/B fail on identity boundary or mobile usability: for example, volunteers must not see the wider CRM, or the native mobile-browser task path is unusable. C must remain a projection, never a second task master, and its first version should be read-only with edits/completion done in native HighLevel.

The decisive unknowns are not technical elegance. They are: plan/entitlement, whether a volunteer may be a sub-account user and what else that exposes, who may see whose tasks, whether acceptance is a real state, and whether native mobile-browser use passes a hands-on synthetic test.

A Client Portal / Community front door is **not** a fourth task architecture. Public documentation describes the Client Portal as a contact-facing surface (Courses, Communities, affiliates, billing, files), while tasks belong to sub-account users. Treating a contact login as if it were a task-user identity would create two identities per volunteer and an authorization gap. Portal/Community may still host news or events, but that choice must not be allowed to smuggle in a second task identity.

---

## 1. Vendor-confirmed facts vs. architectural reasoning

### 1.1 What public documentation supports

- **Project Management (PM)** is a sub-account workspace: tasks live in Lists, Lists in Spaces (optionally via Folders); a task has status, single assignee, dates, priority, description, custom fields, associated CRM objects, subtasks, and comments. Statuses are configured per Space in four groups — Not started, Active, Done, Closed — with custom statuses in the first three groups. A Space can be made private and shared with named members. Individual tasks have shareable URLs containing a task identifier.
  - [Introduction to Project Management](https://help.gohighlevel.com/support/solutions/articles/155000008442-introduction-to-project-management)
  - [Make a space, folder, or list private](https://help.gohighlevel.com/support/solutions/articles/155000008452-make-a-space-folder-or-list-private)
- **PM availability is inconsistent across public articles.** The introduction says PM is available to agencies on the $497 plan via Labs; workflow/API articles describe PM or its API as Private Beta / beta-enabled sub-accounts. Therefore entitlement for any specific account is **unverified** and must be checked, not assumed.
  - [HighLevel Project Management API: Setup and Features](https://help.gohighlevel.com/support/solutions/articles/155000009223)
- **Ordinary Tasks** are a different family: title, optional description, due date/time, optional recurring, optional contact, optional assignee; list filters include assignee, due-date status buckets (Due Today / Overdue / Upcoming), due date, and custom fields; bulk mark-done/delete exists; contact-less standalone tasks exist. Those due buckets are filters, not lifecycle states.
  - [Task Management](https://help.GoHighLevel.com/support/solutions/articles/155000004498-task-management)
- Ordinary tasks can be associated with multiple CRM objects. One public article states a user can see a task if they have access to **any one** associated record. That is a visibility-widening rule and must be treated as a disclosure risk until tested in the target account.
  - [Tasks Across Multiple Objects](https://help.gohighlevel.com/support/solutions/articles/155000006643-tasks-across-multiple-objects)
- **User access** is managed at agency/sub-account level; Account-type users can be restricted to selected sub-accounts, and permission settings control supported features/actions. Public docs do not, by themselves, prove that a volunteer can be narrowed to “only these tasks and nothing else in the CRM.”
  - [User Access in HighLevel](https://help.gohighlevel.com/support/solutions/articles/48000982600)
- **Client Portal** identity is contact-based, with child apps such as Courses and Communities and authentication options such as email/password, secure code, magic link, and optionally Google Sign-In. App Permissions are per sub-account and apply across that portal's contacts.
  - [App Permissions in Client Portal](https://help.gohighlevel.com/support/solutions/articles/155000002136-app-permissions-in-client-portal-enabling-disabling-a-child-app)
  - [How to set up the Client Portal](https://help.gohighlevel.com/support/solutions/articles/155000000193)
- **Projects API** (v3) is location-scoped from the token, supports OAuth and Private Integration Tokens (PIT), and documents scopes including `projects/tasks.readonly` and `projects/tasks.write`. Task search supports filters (status, assignees, dates, contact/business, custom fields), sort, `listIds` scoping (max 10), cursor pagination, and returns `total` after filters and access scope. Batch fetch is documented as RBAC-filtered: inaccessible IDs are omitted rather than erroring.
  - [Projects API](https://marketplace.gohighlevel.com/docs/ghl/projects/projects-api/index.html)
  - [Search Tasks](https://marketplace.gohighlevel.com/docs/ghl/projects/search-projects-tasks/index.html)
- Ordinary-task API surfaces are separate from Projects API (for example contact-task endpoints under `contacts.readonly`/`contacts.write`, and a location task search under `locations/tasks.readonly`). A read integration over ordinary tasks may therefore need broader contact scope than a PM read integration. Exact scope needs must be verified per endpoint before any design is selected.
  - [Task Search Filter](https://marketplace.gohighlevel.com/docs/ghl/locations/task-search/index.html)
- Public API rate-limit documentation gives default burst/daily limits for OAuth API 2.0 and says limits can differ, including for Private Integrations; response headers show the applied limits. A 429 must be handled by backoff, not tight retry.
  - [Rate Limits](https://marketplace.gohighlevel.com/docs/2021-04-15/other/rate-limits/index.html)
- PITs are scoped, created per integration, shown once, and should be rotated; public guidance recommends separate integrations per tool and never exposing the token publicly.
  - [HighLevel API Migration Guide: Private Integrations](https://help.gohighlevel.com/support/solutions/articles/155000008488-highlevel-api-migration-guide-how-to-move-to-private-integrations)
- Webhook documentation lists task create/complete/delete events in the general webhook set, with signed deliveries and retries. It does **not** by itself prove PM-task webhook coverage, ordering, or completeness for this use case.
  - [Webhook Integration Guide](https://marketplace.gohighlevel.com/docs/webhook/WebhookIntegrationGuide/index.html)

### 1.2 Explicitly unsupported / unverified assumptions

Do not assume any of the following without a synthetic test-account check:

- That the target account/plan includes PM, its API, or any particular beta.
- That a restricted sub-account user cannot see contacts, conversations, opportunities, calendars, files, or other CRM data beyond the intended tasks.
- That PM Space privacy, ordinary-task association visibility, “only assigned data,” and API RBAC behave identically. They are different mechanisms.
- That status transitions can be restricted by role (for example, only a lead may move Ready-for-review → Accepted). Public docs show configurable statuses and drag-to-move; they do not prove transition guards.
- That completion timestamps, completer identity, acceptance identity, audit history, or immutable history are available in UI/API in the form an acceptance process needs.
- That native PM/Tasks are fully usable in an ordinary mobile browser (no desktop mode, no app install, no horizontal-scroll board trap). This is a test result, not a documentation claim.
- That Client Portal contact identity maps to a sub-account task user. Treat them as separate identities unless the platform owner proves a supported mapping.
- That webhooks cover PM tasks, arrive in order, or can replace a complete read. For a small team, they are probably unnecessary.
- That deleted-task restore (documented as within two months in PM/task articles) is a backup strategy. It is a recovery window, not an archive, export, or point-in-time restore.

### 1.3 Common design rules for all architectures

1. **One authoritative task family.** Choose PM tasks *or* ordinary Tasks as the master. Never mirror the same work in both “to make display easier.” A projection may cache for minutes; it may not become editable truth.
2. **Stable identity:** `locationId + taskId` is the record identity; include `spaceId/listId` (PM) or association IDs (ordinary) as context, never title as identity. Titles repeat (“Prepare agenda” every week).
3. **Minimum mobile card:** title; status in plain words; assignee (or “Unassigned”); due date/time with timezone; program/List context; priority only if the team actually uses it; “updated …” only if trustworthy. Description, comments, attachments, and associations belong on detail, not the list.
4. **Task-list organization (the first Design Note deliverable):**
   - Default view: **My tasks**, grouped **Overdue → Today → Next 7 days → Later → No date**, sorted by due time then priority.
   - Secondary views: **Team** (same grouping, assignee shown), **Unassigned** (lead's triage queue), **Ready for review** (only if acceptance exists), **Completed** (collapsed, recent first).
   - Filters, not folders, for program/initiative and status. Do not create a List per person; people change, programs persist.
   - One task = one accountable assignee. Shared work becomes subtasks (PM) or separate tasks per person (ordinary), with the parent/outcome task owned by the lead.
   - Unassigned and no-date tasks must be visibly exceptional, not silently buried. A task with neither owner nor date is a note, not a commitment.
5. **Completion ≠ acceptance.** If review matters, “Ready for review” must not be in a Done group and must not be labelled Completed. Acceptance is a separate transition by a named reviewer, or a separate review task if the family cannot represent it.
6. **Freshness honesty:** every non-native list shows “Last confirmed HH:MM” and distinguishes loading / valid-empty / incomplete / unavailable / unauthorized / stale / unsupported. A failed read is never “No tasks.”
7. **No service token in a browser.** Ever. No token in page source, URL, custom-menu-link parameters, iframe query string, or client-side script. User-context merge fields in a URL are not authentication.

---

## 2. Architecture A — Native Project Management; volunteers are restricted sub-account users

### Flow

```text
Volunteer (mobile/desktop browser)
  -> HighLevel login (sub-account user, Account type, least privilege)
  -> Hub entry links / native navigation
  -> Contacts > Tasks (Project Management): Space -> Folder/List -> Task
Team lead / editor (same login family, broader role)
  -> creates/assigns/reviews tasks in the same PM Space
No custom server. No API token. No second task store.
```

Hub content (news, schedule, speakers, profiles) lives on native surfaces chosen separately, but the task click must land in the same sub-account session. If news lives in Client Portal/Community under a contact identity while tasks need a sub-account identity, A has a two-login defect and must be scored down honestly.

### A. Source of truth and data model

- **Authoritative family:** PM tasks in one sub-account. Identity: `locationId + taskId`; home context `spaceId/folderId/listId`; subtask identity is its own task ID plus `parentTaskId`.
- **Structure:** Space = team or major program area; Folder = program/initiative (optional); List = workstream, event, or ongoing queue; Task = accountable unit; Subtask = per-person step. Do not make a Space per volunteer.
- **Fields:** title, description, status, single assignee, start/due dates, priority, Space custom fields only where a decision depends on them (for example “Program” if not already the Folder/List). Avoid duplicating List membership as a custom field.
- **Assignment/scope:** one assignee per task; team visibility is governed by Space/Folder/List privacy and membership. Personal scope is a filter (“assigned to me”), not a private copy.
- **Lifecycle (proposed configuration, to be validated):**
  - Not started: `To do`
  - Active: `In progress`, `Blocked`, `Ready for review`
  - Done: `Accepted / Done`
  - Closed: system group only; do not invent custom Closed states.
  - If acceptance is not required, collapse to `To do → In progress → Done` and do not keep a decorative review state.
  - Transition guards are unverified: assume any member who can edit may be able to move any card until a test proves otherwise. Process rule (“only lead accepts”) is weaker than a system guard; say so.
- **Relationships:** program = Folder/List; event = List or associated record; speaker/person = assignee for work, associated CRM record only for context. Test whether association widens task visibility before linking sensitive records.
- **Duplicates:** prevented by single master, one home List per task, subtasks instead of copied tasks, and a naming rule for recurring work that includes date/program in title while identity remains the ID.

### B. Identity and authorization boundary

- Volunteer, lead, and editor are all sub-account users with different roles/permissions; editor/lead additionally manages Space membership and statuses.
- Identity mapping is native: the logged-in user is the assignee identity. No mapping table.
- Record access is enforced by HighLevel on each request, subject to the unverified breadth of sub-account permissions. The acceptance test must try direct task URLs as a non-member, as a member of another Space, and after removal.
- No service credential exists, which removes the largest custom-integration risk.
- Session expiry/revocation/offboarding: remove sub-account access and Space membership, reassign open tasks, then verify old direct links fail. Public docs do not prove instant session invalidation; test it.
- Cross-user caching is HighLevel's boundary, but shared-device browser back/history and copied task links remain operational risks. Train “log out on shared devices”; do not put task details in link previews/notifications beyond need.

### C. Read path, freshness, failure behavior

- Read path is native UI; pagination/board loading is platform-owned. The failure mode to test is silent truncation: a List with more tasks than the board/list view shows, filters left on, or a collapsed group hiding overdue work.
- Freshness is “what HighLevel shows now”; there is no last-confirmed timestamp to invent. Stale browser tabs are the main stale-state risk: a volunteer acting on yesterday's open tab. Mitigation is process + refresh, not machinery.
- States: loading vs. empty List vs. no permission vs. PM not entitled must be distinguishable in test. If “no access” and “no tasks” look alike, A fails the honesty gate.
- No webhooks/polling. Duplicate/missing updates are native-save problems; check concurrent edit behavior synthetically (two users moving/editing one task).
- Rate limits/idempotency are not applicable to human UI use. Bulk actions are the destructive risk: bulk move/delete needs a lead-only rule and a pre-action count check.

### D. Mobile experience and operating model

- Path: open bookmark/hub link → HighLevel login (persisted session if allowed) → Tasks → correct Space/List → My tasks filter/grouping → task panel → back to list with filter preserved.
- Must be tested in an ordinary mobile browser: login, board vs. list view, filter persistence, task panel scrolling, status change, assignee/date visibility, return navigation. If Kanban requires horizontal hunting, default guidance is List view grouped by status/assignee; do not require the mobile app unless the owner explicitly accepts app installation.
- Owners: content editor owns news/schedule; team lead owns Lists/statuses/assignment hygiene; account admin owns users/permissions/offboarding; no developer owner needed. Support burden is training and permission hygiene.

### E. Recovery and retirement

- Code/dependencies: none. Task data: native; deleted List/task restore window is documented, but export/backup completeness is unverified — test what can be exported before real data depends on it.
- Identity/role configuration recovery: keep a written role/Space-membership matrix outside HighLevel (names/roles only, no credentials) so access can be rebuilt.
- Rollback: change statuses/views back; do not bulk-move tasks as “rollback” without a before/after count and ID list.
- Retirement: export or archive Lists, remove users, then delete Space only behind an explicit gate. Deleting a List deletes its tasks; that is destructive and must never be a cleanup shortcut.
- Destructive gates: Space/List deletion, bulk delete/move, making a private Space public, adding members, changing status groups (especially moving a status into Done).

**A is viable if:** PM entitled; restricted-user test shows no unacceptable CRM exposure; private Space/direct-URL tests pass; mobile-browser task path passes; acceptance-by-process (without transition guards) is acceptable or guards are proven.
**A is ruled out if:** volunteers must not be sub-account users; permission narrowing fails; PM requires a plan/beta the owner will not adopt; mobile browser needs desktop mode/app; or acceptance requires enforced reviewer-only transitions that native PM cannot prove.


---

## 3. Architecture B — Native ordinary Tasks; volunteers are restricted sub-account users

### Flow

```text
Volunteer (mobile/desktop browser)
  -> HighLevel login (sub-account user, Account type, least privilege)
  -> Hub entry links / native navigation
  -> Contacts > Tasks (ordinary Tasks list, filtered by assignee/due)
Team lead / editor
  -> creates/assigns/completes ordinary tasks; review, if any, is a separate task
No custom server. No API token. No PM dependency.
```

### A. Source of truth and data model

- **Authoritative family:** ordinary Tasks in one sub-account. Identity: `locationId + taskId`; contact/association IDs are context, not identity. A task may be contact-less/standalone.
- **Fields:** title, description, due date/time, assignee, optional contact/associations, optional recurrence, custom fields if applicable. Priority, program, and review state are **not** documented core fields; adding them as custom fields creates a shadow lifecycle and must be justified field by field.
- **Assignment/scope:** single assignee in practice; personal scope = assignee filter; team scope = all tasks the user's permissions allow. There is no documented Space/List container or private task board equivalent to PM.
- **Lifecycle:** pending → completed (and delete/restore). Due Today/Overdue/Upcoming are computed buckets, not states. There is no native “in progress / blocked / ready for review / accepted” lifecycle in the documented model.
  - If acceptance matters, create a separate review task (“Review: Prepare agenda”) assigned to the reviewer, created when work is ready. That is honest but adds task count and a manual handoff; completing the work task must not be labelled acceptance.
  - Do not encode lifecycle in title prefixes (“[REVIEW] …”) as the system of record. It breaks filtering, reporting, and trust.
- **Relationships:** program/event/speaker linkage is via associations/custom fields/title discipline. Association visibility-widening (“access to any associated record”) is the central data-model risk: linking a task to a contact/program record may grant task visibility to everyone who can see that record.
- **Duplicates:** recurrence and workflow-created tasks are duplicate sources. Every workflow that creates tasks needs an owner, a trigger audit, and a duplicate check (same title/assignee/due window) before it is trusted.

### B. Identity and authorization boundary

- Same native sub-account identity as A, with the same unverified permission-breadth question, plus weaker container privacy: no private Space to hide a sensitive queue.
- Record access must be tested for: unassigned tasks, tasks assigned to others, contact-associated tasks, standalone tasks, direct URLs, and “only assigned data” interaction. Do not assume assignee filter = authorization.
- No service credential. Offboarding = remove user access, reassign open tasks, verify direct links and filters no longer expose work.
- Accidental disclosure risk is higher than A if volunteers can browse all tasks or associated contacts. B is suitable only where team-wide task visibility is acceptable or permission tests prove narrowing.

### C. Read path, freshness, failure behavior

- Native list with filters/sort/bulk actions. Failure modes: filter left on (assignee/status/due) making work “disappear”; sort by title hiding overdue work; bulk mark-done applied to a filtered set the lead did not intend.
- Freshness/stale-tab behavior as in A. No webhooks/polling for human use.
- Workflow automation can create/complete-adjacent effects asynchronously; a missing workflow task must not be read as “no work.” Keep a manual creation path and a weekly unassigned/no-date sweep.
- Concurrent edit and bulk-action behavior need synthetic tests; there is no idempotency key concept for human clicks.

### D. Mobile experience and operating model

- Path: login → Contacts > Tasks → assignee/due filter → task detail/edit → back. Fewer containers than A, but more filter dependence. Test whether filters persist, whether the table is usable on a phone without desktop mode, and whether title-tap vs. pencil-edit is discoverable.
- Operating model is the lightest of the three: lead owns task hygiene, admin owns users, editor owns hub content. No developer, no credential owner.
- Training burden: “completed means done, not accepted” and “check your filter before saying a task is missing.”

### E. Recovery and retirement

- Code/dependencies: none. Data recovery: deleted-task restore window documented; export completeness unverified.
- Configuration recovery: written user/permission matrix + list of task-creating workflows (trigger, owner, purpose) so automation can be rebuilt or retired safely.
- Rollback: disable task-creating workflows first, then correct tasks by ID list with counts. Never “fix” duplicates by bulk delete without an ID-level manifest.
- Retirement: export/archive, disable workflows, remove users, delete tasks only behind an explicit gate.
- Destructive gates: bulk delete/mark-done, workflow activation that creates tasks, association changes that widen visibility, recurrence changes.

**B is viable if:** PM is unavailable or unnecessary; pending/completed is enough (or separate review tasks are acceptable); team-wide visibility or proven permission narrowing is acceptable; mobile-browser list passes.
**B is ruled out if:** acceptance/review state, blocked/in-progress state, private queues, program hierarchy, or per-person subtasks are real requirements; or association/permission tests show unacceptable disclosure.

---

## 4. Architecture C — Thin server-side read-only projection over one authoritative family

### Flow

```text
Volunteer (mobile/desktop browser)
  -> Hub login (hub identity provider; session cookie, HttpOnly/Secure/SameSite)
  -> Hub server (authorization on every request)
       -> identity map: hub user -> HighLevel userId + role + allowed scope
       -> HighLevel API read with server-held PIT/OAuth token
            (preferred: PM Search Tasks, projects/tasks.readonly, listIds scope)
       -> complete paginated read + total check + freshness stamp
  -> Mobile task list/detail (read-only)
Edit / complete / accept:
  -> deep link to native HighLevel task (separate native login), OR
  -> later, separately approved write path (not in first version)
News/schedule/speakers/profiles may be hub pages; tasks remain HighLevel-owned.
```

C is not “build a dashboard because we can.” It is a boundary device: it exists to keep volunteers out of the wider CRM and/or to give a genuinely mobile task list, while HighLevel remains the only task master.

### A. Source of truth and data model

- **Authoritative family:** exactly one — strongly prefer PM tasks (Spaces/Lists/status groups/subtasks/read-only scope). Ordinary-task projection is a fallback with weaker lifecycle and potentially broader API scope; do not project both families into one list.
- **Projection record (disposable):** `locationId, taskId, listId/spaceId, title, status + statusGroup, assigneeId, due/start, priority, updatedAt, parentTaskId`. Description/comments/attachments fetched on detail only, if at all. No editable fields in the projection.
- **Identity map (not a task master):** `hubUserId -> highLevelUserId, role (volunteer/lead/editor), allowedListIds/Space scope, active flag`. This is authorization configuration; it needs backup, audit, and offboarding, but it must never store task state.
- **Assignment/scope:** personal = assignee equals mapped HighLevel userId; team = allowed Lists; lead = team + unassigned + ready-for-review. Scope is enforced server-side from the map, never from a client-supplied userId/listId.
- **Lifecycle:** display the authoritative status verbatim plus statusGroup. `Ready for review` (Active) is not completed; only Done-group/`Accepted` is completed. Unknown/new status = “Unsupported status — open in HighLevel,” never silently mapped to To do/Done.
- **Relationships:** program = Folder/List context; event/speaker = associated record label only if the API returns it within scope and disclosure is approved. Do not fetch contact details merely to decorate a task card.
- **Duplicates:** deduplicate by taskId across pages; if the same ID appears with conflicting fields in one read, mark the read incomplete rather than picking a winner silently.

### B. Identity and authorization boundary

- Three separate questions, enforced separately: (1) hub login proves who the volunteer is to the hub; (2) identity map says which HighLevel user/scope that person may see; (3) every list/detail request re-checks role + scope + active flag server-side.
- The PIT/OAuth token is a **service credential for the location**, not the volunteer's credential. Its scope must be read-only (`projects/tasks.readonly` for PM) and it must never reach the browser, logs, URLs, or error messages. Because the token can likely read more than one volunteer should see, the hub server is the record-level authorization boundary — that is C's main security burden.
- Least privilege: separate PIT for this hub only; read-only scope; no workspace/write/comments scopes unless a later approved feature needs them; rotate on schedule and on staff change; revoke first, debug second, if exposure is suspected.
- Session: short idle timeout for shared devices, secure cookie flags, CSRF protection for any state-changing hub action (even logout/preferences), and immediate map deactivation on offboarding. Hub session expiry must not be confused with HighLevel native session expiry.
- Direct-URL access: task detail URL contains only taskId; server re-authorizes. Inaccessible and non-existent tasks return the same generic “not available” response to avoid ID probing. Batch/API omission of inaccessible IDs must not be turned into “task deleted” claims.
- Caching: private, per-user, no shared CDN cache for task responses; `Cache-Control: private, no-store` for task list/detail is the safe default for a small team. Browser back after logout/offboarding must not redisplay task data from cache — test it.
- Editor/lead hub roles do not imply HighLevel admin rights. Content editing, task acceptance, and credential ownership are three different powers; do not bundle them into one “admin.”

### C. Read path, freshness, failure behavior

- **Complete retrieval:** page with cursor until `nextCursor` is null; respect `listIds` max-10 scoping by splitting scope into bounded queries; verify collected count against `total` where returned; cap total pages/tasks with an explicit “incomplete — too many tasks, narrow scope” state instead of truncating silently.
- **Freshness:** stamp each successful complete read with server time; show “Last confirmed HH:MM (timezone)”. A partial/failed refresh keeps the previous data only if clearly labelled stale with its original stamp; otherwise show unavailable. Never refresh the stamp on a failed read.
- **States:** loading; valid empty (complete read, total 0, scope shown); incomplete (pagination/total mismatch/timeout mid-read); unavailable (upstream 5xx/network); unauthorized (hub session/map inactive); stale (old complete read); unsupported (unknown status/family/API version). Each state needs different words and a different next action.
- **Updates:** no webhooks in v1 for a small team. Read-on-open plus manual refresh is simpler and auditable. Polling, if later justified, must be bounded, backoff-aware, and stopped when the tab is hidden. Webhooks become relevant only with a proven PM event set, signature verification, replay/idempotency handling, and a reconciliation read — otherwise they add a second, lossy truth.
- **Retry/rate limit:** bounded retry with jitter for idempotent reads only; honor 429 backoff/headers; no retry storm from every volunteer's phone — coalesce/cache briefly server-side per scope, with per-user authorization applied after any shared fetch. Careful: a shared fetch cache must never leak across scopes.
- **Identity/credential/upstream failure:** map missing/inactive → unauthorized, no task data; token revoked/expired → unavailable with admin alert, no fallback to broader scope; upstream down → stale-or-unavailable, never empty. Clock/timezone errors must surface as date-display warnings, not silent due-date shifts.
- **Writes:** none in v1. That removes write idempotency, optimistic-concurrency, and “hub said done but HighLevel didn't” failure classes. A later write path needs its own review: version/updatedAt check, idempotency key, audit, and acceptance-role enforcement.

### D. Mobile experience and operating model

- Path: open hub → one hub login → My tasks (grouped as in §1.3) → task detail → back with scroll/filter preserved. No CRM navigation, no board horizontal scroll, no app install, no desktop mode.
- The honest defect: edit/complete via native deep link may require a second HighLevel login and interface switch. If volunteers must complete tasks from the phone daily, that friction may rule C-read-only out or force a separately reviewed write path. Do not hide this in the Design Note.
- Owners are heavier: content editor, team lead, identity-map admin, credential owner, and a technical maintainer for hosting/dependencies/monitoring/support. If no named maintainer exists, C is not viable regardless of demo quality.
- Monitoring: upstream error rate, 429s, incomplete-read rate, stale age, token expiry/rotation date, failed-login/offboarding checks. Alerts go to a person, not a dashboard nobody opens.

### E. Recovery and retirement

- **Code/dependencies:** version-controlled, reproducible deploy, dependency updates owned; rollback = redeploy previous version. Code recovery must not require task-data restore.
- **Task data:** none owned. Projection cache can be deleted and rebuilt by re-reading HighLevel. If deleting the cache loses information, C has secretly become a second master — fail the design.
- **Uploaded files:** avoid hub uploads in v1. If news/speaker files exist, they need their own backup/retention separate from tasks.
- **Identity/role configuration:** identity map + role/scope config backed up with change history; restore must not resurrect offboarded users — re-validate active flags after any restore.
- **Credentials:** PIT/OAuth secrets in a secret store, never in repo/backup plaintext; rotation and revocation rehearsed. Restoring an old backup must not restore a revoked token into service.
- **Rollback/retirement:** point hub task pages to native links or take them offline; revoke PIT; delete projection/cache and identity map per retention rule; authoritative tasks remain untouched in HighLevel. No synchronization backfill, no “export hub tasks into HighLevel” — there are no hub tasks.
- **Destructive gates:** scope widening in identity map, token scope increase, enabling writes, cache sharing across users, restore of identity config, PIT rotation/revocation, publishing hub pages that embed task data.

**C is viable if:** A/B fail identity or mobile gates; PM API read scope is entitled; a named maintainer/credential owner exists; read-only + native edit friction is acceptable; authorization tests (cross-user, direct URL, offboarding, cache) pass.
**C is ruled out if:** no maintainer; volunteers need in-hub completion/acceptance on day one; token scope cannot be read-only/narrow; identity mapping cannot be kept current; or native A already passes — in which case C is unjustified machinery.


---

## 5. Principal failure modes compared

| Failure | A: Native PM | B: Native ordinary | C: Read-only projection |
|---|---|---|---|
| Volunteer sees unrelated CRM data | Possible; permission test decisive | Possible, plus association widening | Prevented if server authorization is correct; token over-read is the risk |
| “No tasks” shown when read failed | Filter/permission confusion | Filter confusion, workflow missing | Explicit incomplete/unavailable states required |
| Completed confused with accepted | Avoidable by status-group design | Structural; needs separate review task | Display authoritative group; unknown status = unsupported |
| Duplicate task masters | Low if PM only | Low if ordinary only; workflow duplicates | Low only if projection stays read-only/disposable |
| Direct link leaks task | Native auth + Space privacy test | Native auth + association test | Server re-authorization + generic not-available |
| Offboarded volunteer retains access | Remove user + Space member; test session | Remove user; test session/links | Deactivate map + session; test cache/back button |
| Mobile path unusable | Board/table risk; test List view | Table/filter risk | Best list UX; edit deep-link friction |
| Upstream/API outage | HighLevel outage = no tasks | Same | Stale-labelled or unavailable; never empty |
| Credential compromise | No service token | No service token | PIT compromise = location task read; revoke/rotate |
| Destructive bulk action | Bulk move/delete, List delete | Bulk done/delete, workflows | Scope/token/write enablement gates |
| Maintenance abandonment | Low impact | Lowest impact | Hub rots; identity map/token stale |

## 6. Comparison

| Criterion | A: Native PM | B: Native ordinary | C: Projection |
|---|---|---|---|
| Complexity | Medium configuration | Low | High: auth, API, hosting, monitoring |
| Maintenance burden | Users, Spaces, statuses | Users, workflows | Code, deps, token, map, alerts, support |
| Mobile usability | Unknown until tested | Unknown until tested | Designed for mobile list; edit friction |
| Security boundary | Native user + Space privacy | Native user; weaker containers | Hub server is boundary; strongest isolation, largest custom risk |
| Lifecycle fidelity | Best: review/accept representable | Weak: pending/completed only | As good as chosen family (PM preferred) |
| Recovery | Native restore window; export unverified | Same | Delete projection, re-read; config/secret care |
| Cost/entitlement risk | PM plan/beta unknown | Lowest | Hosting + maintainer time; API entitlement |
| Reversibility | High | High | High if read-only; drops sharply if writes added |

## 7. Preferred conditional architecture and invalidators

**Prefer A** for the first Design Note *as a hypothesis to test*, with the task list organized as My tasks / Team / Unassigned / Ready for review / Completed, grouped Overdue → Today → Next 7 days → Later → No date, one assignee per task, subtasks for shared work, and `Ready for review` kept in Active with `Accepted / Done` in Done.

A is invalidated by any one of:

- PM not entitled on the owner's plan, or beta/API terms the owner rejects.
- A restricted volunteer user can see unacceptable CRM areas/records.
- Private Space / direct-URL / removed-member tests fail.
- Mobile-browser login → My tasks → detail → status change → return fails without desktop mode/app install.
- Acceptance requires enforced reviewer-only transition and native PM cannot prove it.
- Hub content identity forces a second login that the owner deems unacceptable.

If A is invalidated only by entitlement/lifecycle simplicity, fall back to **B** and explicitly accept pending/completed (plus separate review tasks if needed). If A/B are invalidated by identity boundary or mobile usability, move to **C-read-only over PM** — not C with writes, not C over both families, and not a Client Portal task identity.

Dissent preserved: a reasonable owner could choose B first even if PM is available, arguing that a small volunteer team needs pending/completed and training more than status machinery. That dissent wins if acceptance, blocked state, private queues, and program hierarchy are not real needs. Conversely, a reasonable owner could reject all native options on volunteer-privacy grounds and accept C's maintenance burden. Both positions are coherent; the synthetic tests and answers below decide, not preference for machinery.

## 8. Smallest decisive questions for the platform owner

Answer these before selecting a design. Each answer rules at least one architecture in or out.

1. **Entitlement:** Is Project Management (and, for C, Projects API read scope) actually available in the intended sub-account/plan today — yes/no, proven in a test account?
2. **Identity boundary:** May every volunteer be a restricted sub-account user? What CRM areas/records would be unacceptable for them to see?
3. **Visibility:** Should volunteers see only their tasks, their team's tasks, or all team tasks? Who may see unassigned and ready-for-review queues?
4. **Lifecycle:** Is acceptance/review a real, enforced step, or is “completed = done” enough? Who may accept, and must the system enforce it?
5. **Mobile truth:** Must task viewing/completion work in an ordinary mobile browser with no app install and no desktop mode? Who will test it on a real phone?
6. **Hub identity:** Must news/schedule/speakers/profiles and tasks share one login? Is Client Portal/Community required, optional, or forbidden?
7. **Ownership:** Who owns content, task hygiene, user offboarding, and — only for C — code/hosting/token/monitoring? Name people/roles, not “the team.”
8. **Data sensitivity/retention:** How sensitive are task titles/descriptions/associations, how long are completed tasks kept, and what export/archive is required before deletion?

## 9. Acceptance checklist for a later, explicitly approved synthetic/test-account evaluation

Use synthetic tasks only (“Prepare agenda”, “Review public announcement”, plus overdue/today/future/no-date/unassigned variants). No real volunteer/client data. Record pass/fail with screenshots/IDs, not impressions.

### Entitlement and model
- [ ] PM availability, plan/beta terms, and API read scope confirmed in the test sub-account, or B selected explicitly.
- [ ] Exactly one authoritative family chosen; no mirrored tasks in the other family.
- [ ] Status list/groups recorded; Ready-for-review is not Done; unknown-status behavior defined.
- [ ] One-assignee rule, subtask/separate-task rule, unassigned/no-date triage rule written in the Design Note.

### Identity and authorization
- [ ] Volunteer/lead/editor test users created with least privilege; every visible CRM area inventoried.
- [ ] Cross-user tests: other person's task, other Space/List, unassigned queue, direct URL while logged out / as non-member / after removal.
- [ ] Association test: linking a task to a contact/program record does not widen visibility beyond policy (or associations are forbidden).
- [ ] Offboarding test: access removed, open tasks reassigned, old links/session/cache/back-button no longer show task data.
- [ ] For C: token absent from browser/logs/URLs; read-only scope proven; cross-scope ID probing returns generic not-available; shared-cache leakage tested.

### Read path and failure honesty
- [ ] More tasks than one page/board load: complete count verified, no silent truncation.
- [ ] Valid-empty, filtered-empty, no-permission, incomplete, unavailable, stale, and unsupported states are visibly different.
- [ ] For C: pagination to `nextCursor = null`, `total` reconciliation, 429/backoff, token-revoked, upstream-down, and stale-stamp behavior tested.
- [ ] Concurrent edit/move by two users observed; bulk-action scope/count confirmed before execution.

### Mobile path
- [ ] Real phone, ordinary browser, no desktop mode/app: login → My tasks → detail → return with filter/scroll preserved.
- [ ] Overdue/today/no-date/unassigned are findable in under a minute by a first-time volunteer.
- [ ] Status change/completion path tested, including C's native deep-link second-login friction if applicable.
- [ ] Shared-device logout and session expiry behavior tested.

### Recovery and retirement
- [ ] Export/archive of tasks, users/roles, Spaces/Lists/statuses (and C identity map/config) demonstrated; restore limits written down.
- [ ] Deleted task/List restore tested synthetically; destructive gates listed with named approver.
- [ ] For C: projection deleted and rebuilt by re-read; PIT rotation/revocation rehearsed; retirement leaves authoritative tasks untouched.
- [ ] Rollback plan rehearsed on synthetic data with before/after ID counts.

### Decision gate
- [ ] A/B/C selected only after the eight owner questions are answered and the tests above are recorded.
- [ ] Any failed security, mobile, or lifecycle gate either rules the architecture out or is accepted in writing by the platform owner with the residual risk named.
- [ ] No production data, invitations, publishing, purchases, or implementation until a separate explicit approval names scope, owner, and stop conditions.

---

**Bottom line:** The simplest native design deserves the first test, not the first assumption. If restricted sub-account users and mobile-browser PM pass, build no adapter. If they fail on privacy or mobile truth, a thin read-only projection is defensible — provided a named maintainer owns its identity map, token, and failure states. What is not defensible is a second task master, a browser-exposed service token, a contact login treated as a task identity, or “completed” quietly relabelled as “accepted.”
