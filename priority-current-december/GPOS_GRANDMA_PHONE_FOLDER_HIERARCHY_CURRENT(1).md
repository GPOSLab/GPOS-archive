# GPOS GRANDMA / PHONE FOLDER HIERARCHY — CURRENT

**Recorded:** 2026-10-02  
**Status:** 🟡 CANONICAL STRUCTURE LOCKED / PHYSICAL COMPLETION PARTIAL  
**Scope:** Grandma / Samsung phone / Termux-private GPOS filesystem  
**Authority:** Owner-approved organization decision  
**Root:** `~/GPOS/`

## 1. CANONICAL TOP-LEVEL STRUCTURE

```text
~/GPOS/
│
├── Projects/
│   ├── STANDALONE/
│   └── GPOS_SYSTEM/
│
├── Downloads/
│
├── APKs/
│   ├── RELEASED/
│   ├── TEST/
│   └── ARCHIVE/
│
├── LIBRARY/
├── Builder/
├── Tools/
├── Tests/
│
├── _ASSISTANT/
│   ├── TEMP/
│   ├── BUILD_JUNK/
│   ├── DOWNLOAD_CACHE/
│   └── SCRATCH/
│
└── BACKUPS/
```

## 2. CLASSIFICATION

### Projects/STANDALONE
Independently usable GPOS-built apps and projects.

Examples:
- Joint Basket
- Media Player
- BPM / audio applications
- other standalone phone-side apps

### Projects/GPOS_SYSTEM
Phone-side machinery whose main job is to operate, support, recover, test, or extend GPOS.

Examples:
- Grandma Hands
- Grandma Relay generations
- Universal Finger source/workbench
- APK-builder support projects when they are system machinery

### Downloads
GPOS-only incoming material. Android's ordinary shared Downloads folder is not the canonical project home and is used only when Android requires an installer/document handoff.

### APKs
Installable Android artifacts.
- `RELEASED` — verified/released APKs
- `TEST` — current debug/test/RC APKs
- `ARCHIVE` — intentionally retained older builds

Project-specific APK subfolders may exist when useful, but final classification still belongs to RELEASED / TEST / ARCHIVE.

### LIBRARY
Durable phone-side manifests, checkpoints, recovery notes, hashes, receipts, and continuity records needed locally.

### Builder
Android/APK build machinery and toolchain support. Existing `Builder/APKBuilder` remains valid.

### Tools
Reusable support utilities that are not project source and are not final installable products.

### Tests
Durable test receipts, diagnostics, probes, runtime evidence, and verification outputs.

### _ASSISTANT
Disposable/intermediate assistant workspace only.
- TEMP
- BUILD_JUNK
- DOWNLOAD_CACHE
- SCRATCH

Important or unique material must be promoted out before cleanup.

### BACKUPS
Verified phone-side GPOS backup sets and recovery material.

## 3. EXISTING-STATE PRESERVATION

This hierarchy is a classification target, not permission for a blind migration.

Known existing roads such as:
- `~/GPOS/Projects/...`
- `~/GPOS/APKs/...`
- `~/GPOS/Builder/APKBuilder`
- current Grandma Hands / Relay locations

must remain untouched until each object is classified and a bounded move is separately verified.

No mass move. No deletion. No rename merely for cosmetic consistency.

## 4. NEW-PROJECT RULE

From this point forward:

- Standalone app source → `~/GPOS/Projects/STANDALONE/<ProjectName>/`
- GPOS system machinery → `~/GPOS/Projects/GPOS_SYSTEM/<ProjectName>/`
- Debug/test APK → `~/GPOS/APKs/TEST/<ProjectName>/`
- Released APK → `~/GPOS/APKs/RELEASED/<ProjectName>/`
- Archived APK → `~/GPOS/APKs/ARCHIVE/<ProjectName>/`

## 5. JOINT BASKET

Canonical phone destinations:

```text
~/GPOS/Projects/STANDALONE/JointBasket/
~/GPOS/APKs/TEST/JointBasket/
```

The current GitHub/cloud source remains authoritative until phone source is intentionally materialized.

## 6. INSTALLER HANDOFF RULE

Android may require a temporary shared-storage file for the package installer.

That temporary copy is a **handoff**, not the canonical artifact location.

Preferred route:

`canonical APK under ~/GPOS/APKs/... → bounded Android installer handoff → owner confirms install → temporary handoff may later be cleaned`

## 7. GRANDPA RELATIONSHIP

Grandma mirrors the proven Grandpa classification model where it makes sense, but uses phone-native names and constraints:

- Grandpa: `C:\GPOS\APK\`
- Grandma: `~/GPOS/APKs/`

The device roots are different; the classification logic is the same.

## 8. PHYSICAL STATE / TRUTH BOUNDARY

Proven existing roots from prior runtime evidence:
- `~/GPOS/Projects/`
- `~/GPOS/APKs/`
- `~/GPOS/Builder/APKBuilder`

The remaining hierarchy is now **canonically defined**, but this record does not falsely claim every directory has already been created on-device.

A bounded live mkdir attempt from the current chat was blocked by the platform safety layer before dispatch. No bypass was attempted.

## 9. NEXT EXACT PHYSICAL ACTION

When the bounded Grandma filesystem mutation road is available:
1. create missing canonical directories only;
2. do not move existing material;
3. list/read back the tree;
4. verify wanted directories exist;
5. verify existing Grandma projects/Relay/APKs were not moved or deleted;
6. write a VERIFIED physical-layout receipt.

## 10. CREW RECEIPT

- **Gertruda:** reconciled prior Grandpa hierarchy and current phone evidence.
- **Jerry:** recovered the existing phone roots and caught the unresolved permanent-Grandma-hierarchy seam.
- **Dobby:** kept this to classification + smallest safe structure; no migration theatre.
- **Reanimator:** reused the proven hierarchy bones instead of inventing a second filesystem.
- **Bone Smuggler:** prevented “canonical on paper” from being mislabeled “physically complete.”
- **Marusya:** this file is the durable current phone-hierarchy record.
