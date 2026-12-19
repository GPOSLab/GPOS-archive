# HighLevel Team Hub | Technical rationale for peer review
**14 December 2026 · Public-source technical discussion · Hypothetical scenario · No implementation authorization**

## Executive assessment
The hypothetical objective is a convenient mobile and desktop information hub for a small team in HighLevel, retaining one authoritative task source rather than duplicating records. The following is a working technical assessment, not a final architecture decision. A short task-list Design Note would precede implementation. Prefer the simplest eligible option that satisfies the actual user journey, permissions and budget; alternative surfaces or custom server-backed projections require approval. Existing systems must remain untouched until approved changes are authorized.

**Evidence boundary:** this packet contains public vendor research and conceptual engineering only. No particular account, seat, plan, task records, audience or permissions are verified. No account access, API calls, build, configuration, or purchase was performed. Vendor documentation is not field-test evidence.

## 1. Four alternatives, one task source
| Route | User experience and source | Main maintenance burden | Decisive condition |
|---|---|---|---|
| A. Native Tasks and supported authenticated view | Standard GHL task records; ordinary website link/view only if supported and permitted | Lowest custom-code burden if native route works; potential extra login or CRM interface | Confirm actual existing task source, volunteer permissions and seamless normal browser path. A link alone is not embedded live tasks. |
| B. Browser Client App Builder | Supported role-controlled browser experience; documented custom-record data options | Separate app configuration and identity/role management; do not copy native Tasks to another master | Confirm existing authoritative record is supported and the project owner accepts this distinct surface. Native Tasks display is not established by reviewed guides. |
| C. Existing Project Management | Same PM records in list/board views; suitable for coordinators if already used | PM hierarchy, roles, assignment and review workflow; possible plan/Labs dependency | Confirm already available and authoritative. No upgrade or enablement. Does not prove volunteer access inside ordinary Website. |
| D. Approved secure projection (AI Studio is one possible hosting option) | One browser UI; server validates reader and requests existing task records | Code, authentication, source permissions, credential custody, quota, monitoring, billing and recovery | Confirm alternative surface is permitted, supported endpoint and identity mapping, account feature access, cost owner and maintainability. No duplicate task master. |

All four remain conditional. Ordinary Website, CRM, Client App Builder, Project Management and AI Studio are different product surfaces. List, Kanban and Hybrid are views, not extra architectures. Earlier research on SSO/Magic Links remains a lead within these routes rather than a new architecture. The secure adapter is a fallback concept, not a reason to over-engineer the first deliverable.

## 2. New documented evidence: entitlement, cost, connection maintenance
Evidence checked 14 Dec 2026 using official HighLevel documentation. Source numbers below refer to direct vendor URLs.

- **Feature availability [1]:** sub-account feature entitlement and individual user permissions are separate. A user cannot gain a feature that their sub-account lacks. Check both before interpreting a missing menu as a technical failure. No setting changes.
- **Generation and hosting [2,3]:** agency users have included AI Studio generation subject to fair use; sub-account users without an AI Employee allowance are usage-billed. Cloud has a separate billing path and free small instance/storage allowances. The two guides use different names for instance tiers (Nano versus Tiny and other names); verify the actual current account billing interface rather than promise a tier or price. The Cloud guide states storage beyond included capacity remains chargeable when paused and billing problems can lead to a service pause after 48 hours. Removing Cloud deletes the associated data. Confirm spending authority, wallet/rebilling settings and responsible maintenance owner. No spend or provisioning.
- **Integration access [4]:** a Private Integration Token is a scoped service credential, not a volunteer's identity. Standard API access is documented across plans, subject to endpoint and account restrictions. The vendor recommends rotation every 90 days; the token does not automatically expire at day 90. A planned rotation has a documented seven-day overlap, with earlier revocation possible. This requires a named authorized credential custodian, controlled rotation and verification, not more rights for volunteers. No credential requested, created or rotated.
- **Shared limits [5]:** default API limits are 100 requests per 10 seconds and 200,000 per 24 hours; actual limits can differ. Private integrations share a daily budget at location/company level. Use response quota headers; HTTP 429 responses require bounded waiting according to the documented reset/interval. Do not use a per-user polling loop that ignores shared capacity. No actual traffic or rate limit test.
- **App security [6,7]:** AI Studio provides server functions and secrets; Cloud provides project-local authentication and database row policies. These do not automatically authorize records fetched from a separate CRM API. A server function must authenticate the caller, map the approved audience to authorized records, enforce that on every request and return only needed fields. RLS in an app database cannot substitute for checks on external task responses. Do not expose private records in SSR HTML, public previews, metadata, browser bundles or shared caches. These are proposed acceptance constraints, not claims that generated code already enforces them.
- **Change control [6]:** existing TanStack Start projects may apply pending package security updates when a project chat message is sent. This reinforces prior evidence of navigation/publish/sync side effects: a prompt is not necessarily a read-only operation. Do not open a project chat and send messages as a supposedly non-mutating inspection. No live-account test of this behavior.

## 3. Proposed maintenance and acceptance contract (not executed)
Choose the simplest eligible route that satisfies the complete user journey. A native path does not require a custom token or Cloud maintenance merely because the optional adapter does.

| Check | Expected evidence before approval or later field acceptance |
|---|---|
| Entitlements | Actual permitted seat and sub-account features, current task model, enabled surfaces and cost responsibility confirmed by authorized owner |
| Volunteer experience | Normal Android Chrome and iOS Safari where available: open link, authenticate, see permitted list, open task, return. Count actual extra logins/interface changes; no compulsory app or desktop mode unless agreed |
| Authorization | Signed-out, revoked and mismatched-role requests denied; personal/team record scope verified independently of page access; no sensitive data in response, cache or source |
| Source and state | Existing authoritative task IDs; complete authorized pagination; loading/empty/incomplete/unavailable/stale distinct; unsupported fields not fabricated; completion separate from acceptance when supported |
| Adapter failure (D only) | Missing/revoked service credential, exhausted quota or upstream outage returns explicit unavailability without cross-user data, endless retry, false empty or completion |
| Custody and recovery (D only) | Approved source version, dependency configuration, identity/role configuration, file/database recovery coverage and authorized credential recovery procedure; no secrets in exported code; restore tested later in safe approved environment |
| Ongoing ownership | Named site/content maintainer and, only if needed, technical maintainer; budget approval and renewal/rotation procedure, clear fault escalation |

Illustrative capacity reasoning only (not measured usage): 20 readers making 12 refreshes daily at two upstream requests per refresh would use 480 requests/day; actual pagination, other integrations and peak concurrency may change the result substantially. A small average load does not prove burst safety. Do not claim measured availability, savings, traffic or performance.

## 4. Decision dependencies and review boundaries
1. Confirm the intended requirements: read-only versus editing, embedded live tasks versus an authenticated link, personal versus team visibility, and normal mobile-browser access.
2. In a separately authorized account inspection, confirm available features, source of truth and actual roles. Do not assume the plan or seat. Avoid side-effectful operations: portal migration, publishing, domain attachment, Git connection, project prompts that change code, Labs, Cloud provisioning, credential generation, task assignment or permission changes.
3. Establish whether an alternate HighLevel surface is acceptable, who owns maintenance and who can approve cost. No duplicate master or client-side secrets.
4. Finalize a short Design Note only after the evidence and requirements support a decision. Obtain approval before implementation or release.

**Current technical disposition:** YELLOW overall feasibility. Native-first is an evaluation order, not selection. ORANGE unresolved mobile journey, authorization and platform side effects. All implementation and release remain on HOLD. RED unsafe disclosure or credential exposure.

## 5. Public source index
Official sources accessed 14 Dec 2026 for this increment:
1. Feature Permissions — https://help.gohighlevel.com/support/solutions/articles/155000008587-how-to-manage-feature-permissions-for-subaccounts (sections Feature Permissions vs User Permissions and individual subaccounts).
2. AI Studio Pricing — https://help.gohighlevel.com/support/solutions/articles/155000008322-ai-studio-pricing (usage by user type; included usage and separate hosting).
3. AI Studio Cloud Pricing — https://help.gohighlevel.com/support/solutions/articles/155000009207 (billing, pause/removal and spending limits).
4. Private Integrations — https://help.gohighlevel.com/support/solutions/articles/155000003054-private-integrations-everything-you-need-to-know (scope, role, token lifecycle).
5. Rate Limits — https://marketplace.gohighlevel.com/docs/other/rate-limits/index.html (defaults, private integration budget, headers and 429).
6. AI Studio SSR, Server Functions and Secrets — https://help.gohighlevel.com/support/solutions/articles/155000008701 (8 Dec 2026; server functions, secrets, package updates).
7. AI Studio Cloud Backend — https://help.gohighlevel.com/support/solutions/articles/155000009113 (16 Oct 2026; project auth and RLS).


## 6. Peer discussion: Strelka and Kuzya
This is a shared review of our existing preliminary assessment, not a blind independent test. Please preserve your own judgment and identify contradictions rather than agree by default. Original independent review requests remain separate.

**Strelka — evidence and platform feasibility:** Verify the most consequential product claims against public primary sources. Find whether native Tasks can be shown to an authorized volunteer in a normal mobile browser without administrative CRM access; distinguish ordinary Websites, Client App Builder, PM and AI Studio. Examine feature/seat entitlements, cost, and supported authentication paths. Cite exact URLs and mark unsupported or tenant-dependent claims.

**Kuzya / Totik — architecture and engineering review:** Challenge the four conditional options. Examine identity mapping, record-level authorization, one authoritative task source, complete pagination, freshness, shared quota, credential rotation, recovery and maintenance. Compare native-only and secure adapter options; use synthetic examples only. Identify the simplest workable route and the conditions that would invalidate it.

**Both:** Return confirmed findings, corrections, new evidence, unresolved dependencies, alternative recommendations and risks. Do not build, connect accounts, call live APIs, buy services, request credentials, disclose private client information or change anything. No qualification or release of HOLD is implied.


## 7. Consolidated evidence supplement — final internal research stage
This supplement brings the shared review copy up to date with the completed public-documentation study of 14 December 2026. It does not establish any specific account capability. The six proposed content sections below are a generic example, not a private implementation brief. All proposed verification cases are unexecuted.

| Section | Suggested display | Lifecycle and privacy considerations |
|---|---|---|
| News and updates | Approved title, summary, review date | Separate draft, approval, publication and withdrawal |
| Schedule | Event, dates, time zone, cancellation status | Update the same event; do not create bookings just to display an agenda |
| Speakers | Approved name, role, event | Remove withdrawn or outdated associations |
| Tasks | Title, permitted assignee, due date, supported status | One authoritative ID; distinguish freshness and completeness |
| Programs | Approved name, summary and supported status | Distinguish active, paused, ended and unknown |
| Team profiles | Approved display name, role, optional approved bio | Minimum necessary fields, consent and effective audience control |

### 7.1 Product surfaces, access and mobile journey
- Ordinary Websites: responsive preview is documented [8], but is not a field test of a signed-in reader's complete journey. Public feature requests for private pages [9] are evidence of demand, not proof that secure access is unavailable today. No supported ordinary-Sites authenticated native Tasks binding has been established by this study. Native CRM dashboard widgets are a different surface [10].
- Client App Builder: existing supported custom objects, opportunity/pipeline data and contact custom fields are documented [11–13]. Ordinary CRM Tasks are not named in the reviewed capability list; this does not rule out other supported routes. Custom-record audience modes include own, company, all read-only and public. Page roles and record access are separate; grants can combine, and unassigned items may remain open to contacts. Never use public mode for private material. Check actual entitlement and approved surface.
- Native Tasks [14–16]: standalone tasks may have no contact; supported assignment, due date, completion and list filters do not establish arbitrary custom statuses. Assigned-data permissions may restrict records. Do not create dummy contacts merely to represent internal tasks. Project Management [17–19] documents saved list/Kanban views and distinct status groups; Done may need review, Closed does not. Plan/Labs prerequisites and actual user roles remain unverified. Single-assignee/subtask behavior must not be treated as independent review or dependency enforcement. Some assignment operations notify users. A completed CRM task may still match reminder criteria [20]; recheck current status, deadline and recipient before any later approved notification.
- Navigation [21–24]: Custom Menu Links point from the GHL workspace toward other resources, not necessarily from a Website into an authorized Tasks view. App-specific SSO/Magic Links are documented for selected portal products, not a universal native Tasks sign-in. Do not put secrets in URL parameters. Opening the specific Client Portal Dashboard can initiate migration; do not treat it as read-only inspection. Client App Builder and ordinary Sites must not be silently substituted.
- Proposed phone acceptance: normal Android Chrome and iOS Safari where available, open link, authenticate, see authorized list, open item, return; record relogin and interface changes. Desktop mode or separate app only if explicitly acceptable. Public visitor, volunteer, team lead and editor are different journeys. Use private browser and actual approved role rather than administrator preview. Consider List, Board and Hybrid views of the same records, not separate storage models. A compact summary-to-detail Hybrid is a preference to evaluate, not a decision.

### 7.2 Source API, identity and failure behavior
Ordinary CRM Tasks and PM Tasks use separate v3 API families [25–26]. CRM search is POST with read-only scope locations/tasks.readonly, limit/skip (defaults 25/0); PM search uses projects/tasks.readonly with cursor pagination and limit up to 100, status keys/groups and scoped count. Neither service credential proves the current browser user's access rights. Choose the actual authoritative family; do not combine schemas or pagination. Keep loading, complete authorized empty, unauthorized/revoked, partial/failure, stale and unsupported field/state distinctions; ignore late responses from a superseded view/session. Do not count missing data as zero or mark delivered work as accepted without a supported review state.

Cloud registration/invitation and sign-in controls [7] do not automatically establish CRM identity or revocation. Disabling sign-up is not equivalent to invalidating existing sessions. The Search Users endpoint [27] has a distinct users.readonly scope and may return role/permission/contact fields. Use an approved minimal identity mapping with stable IDs, deny absent/ambiguous/revoked mappings, avoid broad directory privileges; enforce record rights on each request. Do not expose service secrets, directory payloads, another user's cache, or internal records in rendered public HTML. Actual mapping, revocation and session invalidation are unproven.

Webhook documentation [28] describes task creation/completion/deletion, retries, endpoint health and signing verification, but does not establish every update transition for both task families. Prefer native refresh or bounded on-demand reads for a small team. If events become necessary, treat them as refresh hints and reconcile against the permitted authoritative source; reject invalid events, deduplicate, handle delays and missing updates. Vendor guide announces signing-key change on 21 December 2026 at 07:30 UTC; recheck trust material before integration. No webhooks or API calls were executed.

### 7.3 Cost, maintenance, custody and release
AI Studio full-stack TanStack Start, server functions and Secrets [6] make an approved hosted adapter conceivable; older Vite projects are not automatically migrated. Cloud project-specific auth/storage is optional [7]. Pricing and free allowances are distinct from generation cost and depend on actual account entitlement and billing [2–3]; do not promise free service. Cloud guide describes a small free instance, 2 GB database and 1 GB files, with additional reserved storage costs even if paused. Do not infer a measured bill.

Source export (current/historical ZIP) [29] and Git Sync [30] provide custody options, not proof of portable reproducible deployment or lossless ZIP reimport. Git connection can create a private repository, push main and automatically sync changes; restored versions may push and divergence resolution can force-push. Use approved branch controls and verify secrets exclusion. Database backup/restore excludes code and uploaded files; restore can replace live data and interrupt availability [7]. Keep code/dependencies, data, files, identity/role configuration and credential recovery separately covered; do not call a database restore a complete product rollback. Domain attachment can publish an unpublished AI Studio project automatically [31]; project prompts can apply package updates [6]. No connect, provision, prompt, domain or restore operation has been performed.

Website draft and publish [32]: documentation describes an exception for existing pages without a Live version; do not assume Save is isolation. Archived blog URLs may remain accessible [33]. Event calendars are booking-oriented, not proof of internal agenda display [34]. Website/funnel audit logs [35] describe a rolling 60-day window; filtered audit exports [36] require permission and completed files have limited 30-day availability. History is not full backup or authorization revocation. Do not export data or set retention policy without approval. Maintain existing notification and release policy.

### 7.4 Decision and acceptance gates
A: test native source/authorized browser path first, only if approved requirements are met. B: require supported existing record family and approved distinct surface. C: require existing entitlement, task workflow and proper audience; no activation or upgrade. D: require explicit alternative-surface approval, minimum authorization, source access, cost owner, recovery and maintainer. Reject any approach that requires exposing private records, duplicating a task master, or putting service secrets in browser code. Unknowns are not negative proof or GREEN qualification. An implementation recommendation remains conditional until requirements, existing records, permissions, actual surface and costs are verified.

Proposed future acceptance: actual permitted mobile reader journey; anonymous/direct URL/revoked sessions denied; correct team versus personal records; same-ID update, reassignment, supported closure and review; incomplete or stale results honest; role changes and offboarding; if custom adapter, credential loss, 429, outage, late responses, cross-user cache isolation, event reconciliation if used, safe recovery coverage. These are proposed cases, not performed tests. No actual account, private brief, real records, credentials or field evidence is included. No implementation or release authorization.

### 7.5 Additional source index (public references recorded in the original study, not freshly re-fetched for this transfer)
8. Device width preview — https://help.gohighlevel.com/support/solutions/articles/155000001482-device-width-preview-in-funnel-website-builder
9. Private pages feedback (user requests, not feature specifications) — https://ideas.gohighlevel.com/website/p/admin-controlled-private-page-access-with-user-login-for-website-pages ; https://ideas.gohighlevel.com/website/p/password-protected-sites-and-funnels-full-site-pages-or-sections
10. CRM dashboard widgets — https://help.gohighlevel.com/support/solutions/articles/155000001212-what-are-dashboard-widgets-
11. Custom Records — https://help.gohighlevel.com/support/solutions/articles/155000009772-custom-records-in-client-app-builder
12. App roles — https://help.gohighlevel.com/support/solutions/articles/155000009898-roles-access-in-client-app-builder
13. Supported CRM data — https://help.gohighlevel.com/support/solutions/articles/155000009804-how-to-show-pipelines-custom-fields-and-crm-data-in-client-app-builder ; https://help.gohighlevel.com/support/solutions/articles/155000006631-custom-objects-in-all-plans-higher-limit
14. Task Management — https://help.gohighlevel.com/support/solutions/articles/155000004498-task-management
15. Sub-account roles/assigned data — https://help.gohighlevel.com/support/solutions/articles/155000002544-user-roles-permissions-and-assigned-data-subaccount
16. Standalone task workflows — https://help.gohighlevel.com/support/solutions/articles/155000001703
17. PM saved views — https://help.gohighlevel.com/support/solutions/articles/155000008454-smart-lists-list-view-and-kanban-view
18. PM status groups — https://help.gohighlevel.com/support/solutions/articles/155000008447-manage-task-statuses
19. PM assignment and privacy — https://help.gohighlevel.com/support/solutions/articles/155000008451-assign-tasks-set-priority-and-set-dates ; https://help.gohighlevel.com/support/solutions/articles/155000008452-make-a-space-folder-or-list-private
20. Task reminder — https://help.gohighlevel.com/support/solutions/articles/155000003261-workflow-trigger-task-reminder
21. Custom Menu Links — https://help.gohighlevel.com/support/solutions/articles/48001185767
22. SSO and Magic Links — https://help.gohighlevel.com/support/solutions/articles/155000001667-client-portal-single-sign-on-sso-and-magic-links ; https://help.gohighlevel.com/support/solutions/articles/48001207804
23. Portal migration — https://help.gohighlevel.com/support/solutions/articles/155000008402
24. Client App Builder navigation — https://help.gohighlevel.com/support/solutions/articles/155000009775-layout-and-navigation-editor-in-client-app-builder ; https://help.gohighlevel.com/support/solutions/articles/155000009218
25. CRM task search — https://marketplace.gohighlevel.com/docs/ghl/locations/task-search/index.html
26. PM task search — https://marketplace.gohighlevel.com/docs/ghl/projects/search-projects-tasks/index.html
27. Search Users — https://marketplace.gohighlevel.com/docs/ghl/users/search-users/
28. Webhook integration — https://marketplace.gohighlevel.com/docs/webhook/WebhookIntegrationGuide/
29. Source export — https://help.gohighlevel.com/support/solutions/articles/155000008639
30. Git Sync — https://help.gohighlevel.com/support/solutions/articles/155000009214-how-to-use-git-sync-in-ai-studio
31. AI Studio domains and publication — https://help.gohighlevel.com/support/solutions/articles/155000007587-ai-studio-in-highlevel
32. Save/publish — https://help.gohighlevel.com/support/solutions/articles/155000001913-save-draft-and-publish-funnels-and-websites
33. Blog visibility — https://help.gohighlevel.com/support/solutions/articles/155000002454
34. Event calendars — https://help.gohighlevel.com/support/solutions/articles/155000007517
35. Website audit logs — https://help.gohighlevel.com/support/solutions/articles/155000005439-audit-logs-in-funnels-websites-webinars-stores
36. Audit export — https://help.gohighlevel.com/support/solutions/articles/155000007611-exporting-audit-logs

## 8. Requested collaborative returns
Review reference: GHL-PUBLIC-PEER-REVIEW-01 / rev 2. This is informed collaborative review, not a blind independent experiment. No need to repeat all research. Strelka: public-source verification and missing product routes, feature availability, contradictions and evidence limitations. Kuzya/Totik: challenge engineering alternatives, security, failure modes and maintenance; propose a simpler option if justified. Each should return separately before cross-comparing their own conclusions if practical. Use only public documentation and invented examples. Give (1) source-backed KEEP, (2) corrections with evidence, (3) significant missing issue or alternative, (4) conditional recommendation and disqualifying conditions, (5) remaining owner/account questions. Rank by materiality and identify uncertainty. Do not access real accounts, ask for secrets, build, purchase, deploy, transmit private data or infer any authorization from this packet. No need to agree with the preliminary preference. Preserve dissent. Stop when further generic research does not reduce meaningful decision risk.
