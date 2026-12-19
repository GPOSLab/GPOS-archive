# GPOS Front Door — Folder-Scoped CURRENT Retrieval: Surgical Patch Proposal

**Date:** 2026-10-26 (America/Toronto)  
**Status:** 🟡 READY FOR OWNER REVIEW — **NOT APPLIED**  
**Class:** Proposed two-bullet correction to the **existing** Front Door / TOOL005 retrieval method; no new authority, records database, chat hook, department or command.

## Plain-English purpose

We found that global Library searches can return the historical root Actor Factory `CURRENT` and the later authoritative departmental `CURRENT` with equal relevance. Folder-scoped search against the known canonical home selected the correct record in the tested cases. We want the existing Front Door to explicitly prefer that practical method **without deleting historical copies**.

## Exact edit target (protected original)

`/GPOS/00_CURRENT/GPOS_00_CURRENT_FRONT_DOOR_POINTER.md`

- Canonical Library file ID: `libfile_ad7d1baef70c819187a6869fc54a79f4`
- Read-only source snapshot: **23,284 bytes** / SHA-256 `05c4cafe0f92fb34be4e5bc53399cf1d08b00f38bd1b921e4e6f48273fca8616`.
- Proposed patched bytes: **24,057 bytes** / SHA-256 `de7e340b088b60f72d60d682263e7333e8f0a129cdefd1613b9e767ca1dc67ea`.
- Change location: existing `## RETRIEVAL CONTAINMENT — “METAL FENCE”`, **directly after** its `PROJECT / JOB → CURRENT POINTER ... → WORK` route line and **before** the existing historical/archive bullet.
- Net change: **2 added bullets**; all prior text, ordering, historical records, Owner HOLDs, and other project files unchanged.

## Proposed new wording — exactly the insertion

- **Library exact-home retrieval (2026-10-26 bounded verification):** When the established CURRENT pointer identifies the target Library folder, search/list **inside that folder** and verify the exact filename, path, and applicable source revision before using the record. Do not choose a governing file merely from a global Library result's same name, rank, size, or modified date.
- **Uncertain route / limits:** If the canonical folder is unknown, unavailable, or missing the expected file, recover its home from the existing Front Door / applicable project CURRENT and check actual source content through TOOL005/Ray; on unresolved conflict, **HOLD**. This is a retrieval method, not a universal automatic cross-chat hook or any additional mutation/release authority.

## Evidence and boundaries

1. **Tested:** Library search scoped to `/GPOS/Jims Library/` produced governing `GPOS_CURRENT_TRUTH.md`; scoped to `/GPOS/Apify Actors/` produced the correct Actor Factory current file. Prior global Actor Factory search had equal-ranked old/current results.
2. **Existing rule:** This is only a refinement to Front Door's existing METAL FENCE retrieval containment; the Front Door explicitly does **not** override underlying CURRENT, and the original global Crew Runtime Lock remains authoritative.
3. **Not claimed:** cross-chat automatic enforcement, full Library cleanup, guaranteed search order, app installation, independent Fairy execution, or current Actor runtime health.
4. **Excluded:** no changes to Actor Factory files, Current Truth snapshots, frozen KeyGen, Blue Dragon, Bakery, signing/QA/release status, archives, GitHub, connected devices, or Google Drive.

## Offline proposal QA / rollback conditions

- **PASS:** source anchor occurs exactly once; added text occurs only inside METAL FENCE; applying the proposed replacement and reversing it reproduces the read-only source byte-for-byte.
- **PASS:** proposed patch is a standard unified diff with the preexisting section as context.
- **HOLD:** the live Front Door's actual SHA-256 is no longer `05c4cafe0f92fb34be4e5bc53399cf1d08b00f38bd1b921e4e6f48273fca8616` at execution time, any referenced canonical target no longer exists, or Owner has not approved the exact update.
- **Post-approval test:** read back the updated exact Library file; verify the approved new hash, the two inserted bullets, unchanged remainder, and folder-scoped Current Truth + Actor Factory lookup. The exact rollback is the protected original snapshot with SHA-256 `05c4cafe0f92fb34be4e5bc53399cf1d08b00f38bd1b921e4e6f48273fca8616` if separately authorized and necessary.

## Owner decision / execution boundary

**Owner action required:** Approve or reject the **exact two-bullet addition** to the existing Front Door. Preparation alone does not authorize overwriting it. Once approved, execute **only** the hash-pinned in-place replacement using Library version-conflict protection; verify readback. The surrounding doctrine and historical root files remain protected.

**GPOS / Marusya checkpoint:** Patch proposed, not installed; retrieval method tested only in these scoped current Library lookups. No canonical CURRENT changed. No XP or Bone awarded.

**Next:** Owner reviews the two bullets → explicit bounded GO → recheck current source/version → apply only if baseline matches → verify readback → perform next natural fresh-chat retrieval test (separate qualification).
