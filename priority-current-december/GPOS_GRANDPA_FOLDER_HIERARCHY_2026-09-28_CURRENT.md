# GPOS GRANDPA FOLDER HIERARCHY — CURRENT

**Recorded:** 2026-09-27  
**Updated:** 2026-09-28 — Owner explicitly restored a canonical executable-artifact shelf and confirmed full artifact classification/migration.  
**Status:** 🟢 OWNER-CONFIRMED CURRENT OPERATING BASELINE  
**Scope:** Grandpa Laptopinsky / Windows filesystem organization for GPOS work.  
**Authority:** Owner-confirmed organization decision.  

## 1. PERMANENT ROOT

The permanent GPOS home on Grandpa is:

`C:\GPOS\`

GPOS must not remain buried inside the ordinary Windows Downloads folder. The normal Windows Downloads folder remains separate for ordinary personal/non-GPOS downloads.

## 2. CURRENT TOP-LEVEL STRUCTURE

```text
C:\GPOS\
│
├── Projects\
│   ├── STANDALONE\
│   └── GPOS_SYSTEM\
│
├── Downloads\
│
├── APK\
│   ├── RELEASED\
│   ├── TEST\
│   └── ARCHIVE\
│
├── Executables\
│   ├── RELEASED\
│   ├── TEST\
│   └── ARCHIVE\
│
├── LIBRARY\
├── Tools\
├── Tests\
│
├── _ASSISTANT\
│   ├── TEMP\
│   ├── BUILD_JUNK\
│   ├── DOWNLOAD_CACHE\
│   └── SCRATCH\
│
└── BACKUPS\
```

## 3. FOLDER MEANINGS

### Projects\STANDALONE
Independently usable GPOS-created programs and application projects.

### Projects\GPOS_SYSTEM
Projects and machinery whose primary purpose is to operate, support, connect, maintain, or extend GPOS itself.

### Downloads
GPOS-only incoming files. Ordinary personal/non-GPOS downloads remain in the normal Windows Downloads folder.

### APK
Easy-to-find copies of built Android application packages on Grandpa.
- `RELEASED` — verified/released installable APKs.
- `TEST` — current test/debug APKs.
- `ARCHIVE` — older APK builds retained intentionally.

Project source remains under `Projects`; APK copies are a separate installable-artifact shelf.

### Executables
Easy-to-find GPOS-created desktop/Windows executable artifacts.
- `RELEASED` — verified released executables.
- `TEST` — current test, RC, development, or otherwise unverified executable builds.
- `ARCHIVE` — older executable builds retained intentionally.

Third-party installers and reusable support utilities belong under `Tools`, not `Executables`. Project source remains under `Projects`; executable copies/build artifacts are classified separately.

### LIBRARY
Durable GPOS documentation, records, manifests, recovery information, project continuity material, and other long-lived records.

### Tools
Reusable GPOS support tooling, third-party utilities/installers, and maintenance toolchains.

### Tests
Test evidence, executable probes, diagnostics, test outputs, recovery evidence, and other verification material that should remain durable but is not project source.

### _ASSISTANT
Hidden-from-normal-view working workshop for assistant-generated disposable/intermediate material.
- `TEMP` — temporary working files.
- `BUILD_JUNK` — intermediate build artifacts and disposable build output.
- `DOWNLOAD_CACHE` — temporary downloaded dependencies/artifacts.
- `SCRATCH` — experiments and short-lived working material.

**Boundary:** Important, unique, authoritative, or durable material must not live permanently in `_ASSISTANT`. Promote useful material to its proper project/LIBRARY/APK/Executables/Tools/Tests destination before cleanup.

### BACKUPS
Fresh verified backup sets for the organized GPOS tree and applicable recovery material.

## 4. ORGANIZATION / MIGRATION ORDER

Use this order when consolidating Grandpa:

**SWEEP → RECONCILE AGAINST EXISTING BRANCHES → CLASSIFY → MOVE → VERIFY → CLEAN → FRESH BACKUP → VERIFY BACKUP**

Do not blindly mass-move folders. Do not delete duplicates until the canonical copy is identified and verified. Preserve relevant historical/provenance material where required.

## 5. CLASSIFICATION BEFORE MOVE

Each loose or scattered item must be classified before relocation as one of:
- STANDALONE project;
- GPOS_SYSTEM project;
- LIBRARY / durable record;
- GPOS Downloads / incoming material;
- APK artifact;
- executable artifact;
- tool / reusable support utility;
- test evidence / probe / diagnostic;
- assistant temporary/build junk;
- backup;
- duplicate/superseded material;
- historical/provenance material;
- ordinary non-GPOS personal file.

Unknown or ambiguous material is held for inspection rather than guessed or deleted.

## 6. DESKTOP / DOWNLOADS RULE

The Windows Desktop should remain clean; do not use it as project storage.

The ordinary Windows Downloads folder is not the GPOS project root. GPOS-related incoming files should be routed into `C:\GPOS\Downloads\` when appropriate, while personal/non-GPOS downloads remain separate.

## 7. CURRENTNESS

This record is the current bounded Grandpa filesystem organization baseline until the Owner explicitly changes it. It does not replace higher-level GPOS governing/currentness records.
