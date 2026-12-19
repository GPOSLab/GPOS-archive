# GPOS Library — Byte-Verified Deduplication & Currentness Receipt
**Audit date:** 2026-10-26 (Toronto)  
**Authority:** Owner GO for safe cleanup verification, not for deletion of protected originals  
**Class:** additive Library hygiene evidence in the existing Jim's Library; NOT a new CURRENT, new department or autonomous housekeeping process  
**Status:** 🟢 FIVE EXACT PAIRS CHECKED; 🟣 NO DELETIONS/MOVES/OVERWRITES

## 1. Scope and method
Inspected Library metadata, materialized original raw bytes into a **temporary read-only comparison workspace** and recomputed SHA-256 of both files using Python hashlib. Pairwise byte equality was independently checked as `a == b`. Text differences were inspected for Actor Factory and all three loose Current Truth snapshots. This is a bounded sample, **not a full-library census**. Google Drive and Dropbox connector-held inventories were out of scope.

## 2. Exact file-pair evidence
| Pair | Byte-level comparison | SHA-256 root / first copy | SHA-256 departmental / second copy | Disposition |
|---|---|---|---|---|
| **Blue Dragon v0.5 source recovery** | 🟢 **IDENTICAL** (737,603 / 737,603 bytes) | `68c1709f19c9a15bae7589aa3eff11e6d83debb18cb22b66b038360512092921` | `68c1709f19c9a15bae7589aa3eff11e6d83debb18cb22b66b038360512092921` | ROOT COPY — ARCHIVE REVIEW |
| **7GR Core 0.3** | 🟢 **IDENTICAL** (13,676 / 13,676 bytes) | `b06d9a4ecc795db51c83b57e40c3683dc573682647f5ff13f2a243777d5cdf35` | `b06d9a4ecc795db51c83b57e40c3683dc573682647f5ff13f2a243777d5cdf35` | ROOT COPY — ARCHIVE REVIEW |
| **7GR System Memory 0.9** | 🟢 **IDENTICAL** (86,126 / 86,126 bytes) | `1a02a96626422e16cf11ed56cea143c15871ee561352e8618867b4559a104b3f` | `1a02a96626422e16cf11ed56cea143c15871ee561352e8618867b4559a104b3f` | ROOT COPY — ARCHIVE REVIEW |
| **Bakery artifact lifecycle** | 🟢 **IDENTICAL** (4,989 / 4,989 bytes) | `f434180c574551e645ca6c90e86f39cc61676425fb04277e5f5ad25f4124fa6a` | `f434180c574551e645ca6c90e86f39cc61676425fb04277e5f5ad25f4124fa6a` | KEEP BOTH — MIRROR |
| **Actor Factory current** | 🟠 **DIFFERENT** (14,004 / 15,811 bytes) | `ff52c6f5ce54b991a16da7f1e2e4ecc6a004f912ff00bdf4b488e9bf5700a3bd` | `f62ef7740c621cbeb155e461a61bf268d1548d8674ef9ee79662b0aa446aa44e` | DIFFERENT REVISIONS — HOLD |

### Exact locations and protective instructions

**Blue Dragon v0.5 source recovery** — ROOT COPY — ARCHIVE REVIEW
- First: `/Blue_Dragon_v05_95_Authentic_Source_Recovery.zip`
- Second: `/GPOS/Icon Maker/Blue_Dragon_v05_95_Authentic_Source_Recovery.zip`
- Next check: Protect project source and restore manifest; scan root-path references first

**7GR Core 0.3** — ROOT COPY — ARCHIVE REVIEW
- First: `/7GR_CORE_v0.3_UNIVERSAL.zip`
- Second: `/7GR_CORE/7GR_CORE_v0.3_UNIVERSAL.zip`
- Next check: Preserve all versioned distribution provenance and external references

**7GR System Memory 0.9** — ROOT COPY — ARCHIVE REVIEW
- First: `/7GR_SYSTEM_MEMORY_2026-09-09_v0.9.zip`
- Second: `/7GR_SYSTEM_MEMORY/7GR_SYSTEM_MEMORY_2026-09-09_v0.9.zip`
- Next check: Verify no old loader points to root basename

**Bakery artifact lifecycle** — KEEP BOTH — MIRROR
- First: `/GPOS/00_CURRENT/GPOS_BAKERY_ARTIFACT_LIFECYCLE_CURRENT_2026-10-25.md`
- Second: `/GPOS/Production Department/APK Builder/GPOS_BAKERY_ARTIFACT_LIFECYCLE_CURRENT_2026-10-25.md`
- Next check: The two canonical homes serve different retrieval purposes; no deletion without owner/department dependency check

**Actor Factory current** — DIFFERENT REVISIONS — HOLD
- First: `/ACTOR_FACTORY_CURRENT_2026-10-01.md`
- Second: `/GPOS/Apify Actors/ACTOR_FACTORY_CURRENT_2026-10-01.md`
- Next check: Root lacks later Oct 2 economics and prohibition on RDC; never let root overrule department file

**Interpretation:** Three exact root-level ZIP distribution copies are candidates for *later* reference-safe archival/deduplication, not automatically deletable. The equal Bakery document should presently remain mirrored. The Actor Factory files are **not duplicates**: the root version (210 lines) lacks 16 lines present in the departmental version (226 lines), including the **2026-10-02 source-economics repair** and **Owner no-RDC lock**.

## 3. The three loose CURRENT TRUTH variants are NOT duplicates
**Governing original:** `/GPOS/Jims Library/GPOS_CURRENT_TRUTH.md`
- Canonical: 83,584 bytes; SHA-256 `f9b7a6de6dec1d560e0e14825a211eb5df9ca2a767f5cd0b5a27d7d4dfee126b`

- Root `/GPOS_CURRENT_TRUTH(1).md`: 70,553 bytes; SHA-256 `aef879d6fa1b908c59c4efa7f5dfcf77b765026fabf5fdd358086e447ec2636b`; exact copy? **NO**.
- Root `/GPOS_CURRENT_TRUTH(2).md`: 82,825 bytes; SHA-256 `9e2a4b08c4fc39fead65b42fd8de2d79b75b803845e5c275f9ea525cba6241b5`; exact copy? **NO**.
- Root `/GPOS_CURRENT_TRUTH(3).md`: 84,215 bytes; SHA-256 `4818d729136ec2e6a79005eff7c0359b8dd769ca8de6c913ecfa4c0b71b3e9c4`; exact copy? **NO**.

- Root `(1)` is an earlier **subset** of canonical current text; root `(2)` likewise lacks later canonical material.
- Root `(3)` also differs: it contains a **2026-10-05 Cockpit v0.1 checkpoint** paragraph removed from canonical; the canonical has a later **2026-10-08 Mission Control classification** paragraph. The Cockpit state has its separate project checkpoint at `/GPOS/00_CURRENT/GPOS_COCKPIT_V0.1_CHECKPOINT_2026-10-05.md`.
- **Disposition 🟠:** historical/snapshot status must be made unambiguous; no deletion or move until source/provenance and consumer references are reconciled. Do not ever select `(3)` solely because the file is larger.

## 4. Strict cleanup decision list
1. 🟢 **KEEP** governing originals, last-known-good sources, manifests, evidence and versioned build/QA archives. No production mutation.
2. 🟡 **ROOT ARCHIVE CANDIDATES (3 files):** Blue Dragon recovery ZIP, 7GR Core v0.3 ZIP, and 7GR System Memory v0.9 ZIP, exactly at the root paths above; bytes confirmed identical to housed equivalents. First inspect current references and external handoff dependencies. No move or deletion approved.
3. 🟢 **KEEP BOTH** Bakery lifecycle copies pending mirror-policy review. Identical content does not prove either path is unused.
4. 🟠 **LABEL / POINTER RECONCILIATION CANDIDATE:** root Actor Factory CURRENT missing later department rules. No flattening, overwriting or declaring the root file authoritative.
5. 🟠 **HISTORICAL SNAPSHOT CANDIDATES:** `GPOS_CURRENT_TRUTH(1–3).md`, not exact duplicates. Deconflict entrypoint via existing Front Door; protect canonical file. No automatic deletion.
6. 🟣 **OWNER HOLD:** any Library deletion/move, renaming externally referenced path, canonical overwrite, signing asset change or freeze alteration needs an exact action preview and applicable authorization.

## 5. Next safe job
Check for root-path consumers for the three byte-identical ZIPs, and inspect document links to root Actor Factory and root Current Truth variants. If no consumers exist, propose a **precise reversible archival plan** for Owner approval. If there are consumers, preserve the paths or repair pointers with versioned receipts before any move. Do not claim physical space savings: bytes may already be deduplicated by storage.

## 6. Specialist and evidence closeout
- **Gertruda / Dobby (methods):** selected candidate origins and compared exact bytes; no autonomous workers invoked.
- **Ray / Jerry (methods):** protected source precedence and identified likely stale-`CURRENT` presentation risk.
- **Marusya:** this report is an **additive audit receipt**, not a supersession or update to canonical CURRENT; no old records changed.
- **BONE WATCH / MINING FINDINGS:** Repeated name + identical size is not evidence-grade dedupe; verified SHA + actual equality + reference/lineage check must precede any deletion. Candidate finding only; no Bone or XP minted.
