# GPOS Pocket Bakery — Artifact Lifecycle & Folder Routing (Owner policy, 2026-10-25)

**Authority:** Existing `GPOS_GRANDMA_PHONE_FOLDER_HIERARCHY_CURRENT.md` (2026-10-03) and existing GPOS Production Cycle §15. This is an implementation clarification; **not** a replacement factory, not a license to release, uninstall or delete.

## Fixed canonical homes — Grandma

Visible Samsung My Files root: **Internal storage/GPOS/**; Termux equivalent: `$HOME/storage/shared/GPOS/`.

| Artifact | Home | Required protection |
| --- | --- | --- |
| Standalone source and reproducible build recipe | `GPOS/Projects/STANDALONE/<Project>/` | Pin source and receipt; preserve LKG |
| GPOS internal application / builder source | `GPOS/Projects/GPOS_SYSTEM/<Project>/` | No mixed product source |
| Candidate or debug APK | `GPOS/APKs/TEST/<Project>/` | Identity, signer, SHA-256 and actual destination readback |
| Owner-accepted, independently qualified APK | `GPOS/APKs/RELEASED/<Project>/` | Must have actual QA, authenticated Spike gate, correct signing/update identity, explicit Owner release approval |
| Retained older version | `GPOS/APKs/ARCHIVE/<Project>/` | Only after verified successor/rollback; hash before/after copy; no lost S02 recovery path |
| Installer handoff only | `GPOS/Downloads/` | Temporary handoff; never the canonical APK shelf |
| Temporary build intermediates | Private `LocalBuilds` or `GPOS/_ASSISTANT/BUILD_JUNK/` | Never confuse with final artifact |

## Enforceable rules in the existing Bakery road

1. A successful compiler run alone is **not delivery**. Build → sign/inspect → SHA-256 → copy to canonical shelf → **read back matching SHA** → exact visible path in receipt. If a step fails, HOLD; never celebrate as fully delivered.
2. **Default to TEST.** No debug, reconstruction, unqualified candidate or first-device-test package enters RELEASED. Test installation is not a production release.
3. RELEASED is a **separate authenticated gate** requiring independent runtime QA, image/icon and product approval when applicable, Stage 13 Spike authorization, real APK package/signature identity, Owner explicit release approval, and destination checksum. An ordinary Lil Baker debug launcher is incapable of triggering it.
4. ARCHIVE is **separate** and never automatic on build. Preserve the installed S02 LKG and verified recovery artifacts. Before any archive, require explicit authorized cleanup scope, exact source/destination and byte-identity verification; no destructive or bulk move.
5. CLEAN is **independent and non-destructive by default**. Inspect dependencies, active installed version, backups and receipts. Do not delete a project, branch, signer, installed app, LKG artifact or test evidence merely because a successor exists. No blanket recursive cleanup.
6. Keep source, build intermediates, debug test APKs, released APKs and historical APKs in distinct locations. Use the destination device's actual canonical map; Grandpa's `C:\GPOS\APK\` is distinct from Grandma's `GPOS/APKs`.
7. The `S07R` **reconstruction** is a separate test package `com.gpos.micrathene.s07test`, not the lost original S07 and not permission to replace `S02`.
8. Immutable source SHA pins, package ID, signing witness, destination, category and runtime/Owner release state belong in the generated artifact receipt. Do not fabricate human or character signatures.

## Enforcement coverage (truthful)

- Existing **S07R Lil Baker additive relay:** runtime TEST-only route and verified `Internal storage/GPOS/APKs/TEST/Micrathene/` copy/readback. No release, archive or deletion method exposed. Lil Baker additive relay **version 5 ACTIVE** now adds explicit TEST classification, immutable source and build-script pins, and release/archive/cleanup HOLD fields in future generated receipts. Deployed function SHA-256: `5155b1822c49bf1cd6002381644758581b1b382e9b17dfc881059b034b3f51d7`. Source and recipe unchanged.
- Existing **Universal APK Builder v1 intake:** remains read-only, static admission; not a universal compile/delivery executor. No claim to have patched every unrelated active Bakery client or existing phone-side file.
- This current rule and the supporting reusable offline `gpos_bakery_artifact_policy.py` form a **shared policy reference** for future GPOS builds. Each live builder must integrate and test it separately rather than claiming universal enforcement based only on this document.

## Closeout and proof

Legacy S07R test APK already physically copied to `Internal storage/GPOS/APKs/TEST/Micrathene/Micrathene-Local-S07R-R01-DEBUG.apk` with the user-observed successful source/destination SHA check (`575be56bc576b5616a5dba8a6596215e92aa6901b84e772863b0cd9ff6763c89`). No additional move is necessary; no installation is initiated by the policy change.

**Remaining HOLD:** S07R field test/production quality, full release gates, signed production artifact, and any actual archive/branch cleanup or wider builder integration.
