# 7%GR Workbench — Documentation Control Rule

Status: ACTIVE UNIVERSAL WORKBENCH RULE
Applies to: Chinese Windows 95 / 7%GR Workbench and its future project adopters

## Purpose
Prevent useful work, decisions, rejected ideas, parked ideas, release history, and recovery information from being lost or silently overwritten.

## Rules
1. Never silently overwrite a released core/workbench milestone.
2. Preserve prior released versions and keep a clear CURRENT pointer.
3. Every material change records: what changed, why, evidence, tests, status, rollback/recovery point, and next action.
4. Rejected ideas are recorded with the reason; they are not repeatedly re-proposed without new evidence.
5. Parked ideas are recorded with a re-open trigger when possible.
6. Before building a new capability, check existing/current/parked/rejected records for duplicates or equivalents.
7. Project-specific documentation stays outside the universal core and links to the core/workbench version it uses.
8. The universal core remains compact; archives, histories, team aliases, and project records live in the Workbench/document vault.
9. At useful milestones, produce a Latest Documentation Pack / release bundle so the owner can retrieve the current state without searching many chats.
10. Keep human-readable and machine-readable records aligned where both exist.
11. Do not store passwords, recovery codes, API keys, or other secrets in the universal documentation set.
12. A document is not considered safely preserved until its authoritative location/version is known.
13. Stop Check: do not create duplicate paperwork that adds no recovery, clarity, traceability, or operational value.

## 2026-09-19 CURRENTNESS / RELEASE-INTEGRITY REFRESH

The following clarifications apply without changing the released 7%GR Core semantics:

- **Released package files are immutable evidence.** Do not edit a file that is covered by a release manifest/hash merely to make wording look current; create a new controlled version or refresh a mutable pointer/index instead.
- **Mutable CURRENT pointers/indexes may be refreshed in place** when authority is clear, but archive the pre-refresh state when the change is material and preserve the stable canonical location.
- A semantic-search hit, remembered filename, or file containing the word `CURRENT` is not sufficient currentness proof. Resolve the canonical visible path/version and applicable authority before consequential use.
- Do not create competing CURRENT copies. If routing is stale, repair the pointer/road rather than cloning the authority into another file.
- When a newer project-specific CURRENT rule legitimately supersedes older universal/system-memory wording for that project's runtime, preserve the old record as provenance and route live execution to the newer current home.
- After any material write, verify the written state before reporting completion.

**Fast line:** `RELEASE = PRESERVE -> CURRENT POINTER = REFRESH CAREFULLY -> CANONICAL PATH = VERIFY -> OLD HISTORY = KEEP -> LIVE ROUTE = USE NEWEST VALID AUTHORITY`.

## Plain-language rule
Keep the useful paper trail, keep one clear latest copy, never erase the old road, and check whether we already built an idea before building it again.

## 2026-09-19 OWNER APPROVAL RECEIPT — REFRESH BATCH 8 / ITEM 3
Owner explicitly confirmed: **ACCEPT.** The 2026-09-19 Documentation Control Rule refresh is accepted as current. Release-integrity preservation, mutable-CURRENT refresh discipline, canonical-path/version verification, anti-duplicate CURRENT handling, live-route supersession, and post-write verification remain integrated. Existing authority boundaries and sealed 7%GR Core v0.3 remain unchanged.
