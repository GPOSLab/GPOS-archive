# GPOS GRANDMA / PHONE FOLDER HIERARCHY — CURRENT

**Recorded:** 2026-10-02
**Updated:** 2026-10-02
**Status:** 🟢 PHYSICALLY CREATED / VERIFIED / VISIBLE
**Scope:** Grandma / Samsung phone visible shared storage + private GPOS preservation
**Visible root:** `Internal storage/GPOS/`
**Termux path:** `$HOME/storage/shared/GPOS/`

## CANONICAL VISIBLE TREE

```text
Internal storage/
└── GPOS/
    ├── Projects/
    │   ├── STANDALONE/
    │   │   └── JointBasket/
    │   └── GPOS_SYSTEM/
    ├── Downloads/
    ├── APKs/
    │   ├── RELEASED/
    │   ├── TEST/
    │   │   └── JointBasket/
    │   └── ARCHIVE/
    ├── LIBRARY/
    ├── Builder/
    ├── Tools/
    ├── Tests/
    ├── _ASSISTANT/
    │   ├── TEMP/
    │   ├── BUILD_JUNK/
    │   ├── DOWNLOAD_CACHE/
    │   └── SCRATCH/
    └── BACKUPS/
```

## LIVE PROOF

A temporary bounded Relay39 was used only to create the fixed visible hierarchy.

Receipt:
`VISIBLE_GPOS_INIT_OK dirs=21 private_preserved=1 target=/data/data/com.termux/files/home/storage/shared/GPOS`

This proves:
- visible GPOS root created in shared/internal storage;
- 21 directory nodes observed under the created hierarchy;
- the existing private `~/GPOS/Projects/GrandmaHands` state was preserved.

No move, rename, deletion, generic shell, RDC, or broad filesystem authority was added.

## TRANSPORT RESTORE

Temporary Relay39 was deactivated after the one bounded job.

Normal Grandma transport restored:
- Relay38 ACTIVE
- Relay38 SHA-256: `d6de8f37f3f2db202b883adbe55366523c27f2976863537324221bbc493c503a`
- Post-restore `RELAY_STATUS`: `GPOS_GRANDMA_RELAY_CLIENT_V38_OK`

The temporary server allowlist entry was removed after completion.
Supabase `grandma-relay` returned to its prior source hash:
`5a9ef3da127f872c3cef638ea01df61545a9ea69c9e349d90e7038926e783b0f`

## CLASSIFICATION RULE

- Standalone app source → `Internal storage/GPOS/Projects/STANDALONE/<ProjectName>/`
- GPOS system material → `Internal storage/GPOS/Projects/GPOS_SYSTEM/<ProjectName>/`
- Debug/test APK → `Internal storage/GPOS/APKs/TEST/<ProjectName>/`
- Released APK → `Internal storage/GPOS/APKs/RELEASED/<ProjectName>/`
- Archived APK → `Internal storage/GPOS/APKs/ARCHIVE/<ProjectName>/`

Android shared Downloads remains only a temporary handoff when the package installer requires it.

## JOINT BASKET

Visible homes now exist:

`Internal storage/GPOS/Projects/STANDALONE/JointBasket/`

`Internal storage/GPOS/APKs/TEST/JointBasket/`

## CREW RECEIPT

- Gertruda/Jerry: recovered the real private-vs-visible storage seam.
- Reanimator: reused the existing Grandma relay/Supervisor road.
- Dobby: temporary one-purpose Relay39 only; no permanent broad authority.
- Bone Smuggler: blocked move/delete and false completion claims.
- Marusya: this record preserves the verified physical state.

