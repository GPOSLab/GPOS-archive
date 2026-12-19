# GPOS · WIN KEYGEN — Compact Build Brief + Window Wireframe V01
Date: 2026-11-14 (America/Toronto)
State: implementation-ready *proposed handoff*, not an executed native Windows build.
Owner direction: "as sleek as possible with as less empty space as possible". Selected A + B.

## Basis / provenance
- `/mnt/data/GPOS_WIN_KEYGEN_DESIGN_CHECKPOINT_2026-11-14.md`: current source for app purpose and safety boundaries.
- `/mnt/data/GPOS_WIN_KEYGEN_UI_CONCEPT_2026-11-14/GPOS_UI_DESIGN_CHECKPOINT.md`: visual study only, no operating native app.
- `/mnt/data/GPOS_WIN_KEYGEN_WK_PIPE_2026-11-14/V07_STRAIGHT_PHOSPHOR_KWG/`: WünderKinder matrix design candidate; status is Owner-liked, not final sign-off.
- `/mnt/data/GPOS_PITSTOP_PERMANENT_UPDATE_PREFLIGHT_2026-11-14.md`: PIT STOP old-to-new signing trust bridge is separate, unresolved.
- Existing approved 15-stage GPOS Production Cycle applies. This handoff does not replace its gates.

## A — Compact implementation brief

**Purpose**
Separate *offline Windows 10* desktop utility for one permanent Ed25519 release/update-signing identity per Windows application. The Owner inputs the program name; the utility creates, reopens, verifies, backs up, or recovers that *same* identity. It must never silently regenerate or overwrite an existing identity.

**Identity / visual system**
- Midnight Pixel background `#101A27`; porcelain body text `#E7E5D9`; steel-blue muted labels `#576C82`; soft-mint minor accents `#90D8CC`; phosphor green `#39FF14` only for K/W/G highlights and verified positive status.
- Use existing WünderKinder V07 green K/W/G matrix asset, compact in top-left header, not a giant splash art panel. The 64px miniature matrix is a distinct appropriately detailed asset; 16px uses readable KG.
- Functional window is dense, sober and crisp; optional old-school personality stays solely in original music Play/Stop.

**Window envelope (design target, not immutable device requirement)**
- Initial client area approximately **740 × 410 logical px at 100%**. Support system DPI scaling (125%/150%); increase/reflow if needed instead of clipping text or controls. Allow vertical growth for receipts and verbose paths.
- Margins 12–14px; section gaps 8–10px; control height 28–32px; label size 11–12px; body 12–13px; header 15–16px; never hide actionable text for tightness.
- Primary create action visually strongest; secondary operations quiet, grouped on one row. No giant cards, enormous blank space or repeated headings. Flat controls, subtle borders, keyboard focus and discernible contrast.

**Screen regions**
1. **Header, 44px:** V07 mini matrix + `WIN KEYGEN` / `OFFLINE SIGNING IDENTITY`; optional Music Play/Stop on right. Avoid claiming network status has been verified simply because the UI says Offline.
2. **Program + identity, ~122px:** Program Name input (example placeholder `PIT STOP`), visible current identity state, optional read-only public fingerprint *after creation/load*, one primary `CREATE PERMANENT KEY` action. Before creation, `NO IDENTITY LOADED` (not a fictional key or fingerprint).
3. **Local paths, ~70px:** GRANDPA primary location, USB backup location, Browse/Choose controls, truthful status (`NOT CONFIGURED`, `NOT CHECKED`, `VERIFIED` only with actual validation).
4. **Secondary action row, ~38px:** `LOAD EXISTING`, `VERIFY`, `BACK UP`, `RECOVER`. Disabled with a short reason if prerequisites are not met.
5. **Receipt/status, ~74px:** compact scrollable real operation output: action, timestamp, status, safe fingerprint / paths as appropriate; `COPY RECEIPT`. Before any action: `No operations yet`.
6. **Footer, ~24px:** `One application. One permanent identity. Reuse for every update.`

**Business rules / hard safety requirements**
- Offline operation; no secret transfer to chat, logs, network or Supabase. Ed25519 from a qualified vetted crypto library; no custom cryptography.
- Never overwrite, reset, or silently substitute an identity. Existing program/identity collision = clear STOP and `LOAD EXISTING` / protected recovery path. No automatic "fix".
- Never display, log or copy secret key material; public fingerprint and nonsecret metadata only.
- User chooses primary Grandpa location, and chooses a removable backup target. Backup verification requires actual file-write checks and independent read-back/restore consistency check (safely, without replacing live identity).
- Local private-key protection / encrypted-backup mechanism is **an unresolved engineering gate**; do not claim raw USB copy is safely protected. Owner dislikes needless password bureaucracy, but secure custody must still be resolved before actual key generation.
- Creation approval: clear confirmation of name and destinations before irreversible identity generation; progress and result must be real, never demo green statuses.
- `RECOVER` is a guarded, explicit action that never silently overwrites a live key. Need recovery plan and verification preflight.
- Windows release-signing identity is distinct from Windows Authenticode code-signing certificates, Android/APK signing and the PIT STOP LAB02 test signer. This app does not automatically change PIT STOP's updater trust or publish releases.
- Optional music is an independent component; errors must not affect key custody, generation, checks or backups.

**Minimum build/test slices under the EXISTING production cycle**
- Slice 1 — Native Windows 10 UI shell with V07 icon, layout, keyboard navigation, real input validation and neutral empty-state receipt. Controls for real signing operations stay disabled until qualified backend exists. No fake keys, "verified" indicators or successful operation claims.
- Slice 2 — Offline identity store + vetted Ed25519 creation, safe reuse/load, fingerprint derivation, duplicate rejection and explicit confirmation. No protected originals touched without authorized gate.
- Slice 3 — Verify / backup / recovery with actual write-read/restore checks, receipt, safe recovery trials in a disposable test location. Include 100%/125%/150% UI inspection; test offline and unplugged USB.
- Slice 4 — Separate integration handoff to individual app update/release machinery, with original signer-rotation bridge resolved separately for PIT STOP. Not bundled into initial UI build.

**Definition of Done for first executable UI shell**
- A launchable Windows 10 test application (not a screenshot), at the target compact size with truthful empty-state controls; correct V07 assets; tab/keyboard focus, DPI checks, no clipping; no network activity; no private key created; action receipts accurately say what is/was not executed.
- Native binary identity, source, QA receipt, SHA256 and rollback/recovery procedure must be captured when that build actually occurs; none exists as a result of this document.

## B — Compact native window wireframe

Text diagram is a positional design handoff. Not an executable UI and not a screenshot of a completed application.

```text
┌────────────────────────────────────────────────────────────────────────────┐
│ [V07 32px] WIN KEYGEN  · offline signing identity          [♫ Play] [■] │
├────────────────────────────────────────────────────────────────────────────┤
│ PROGRAM                                        IDENTITY                     │
│ Name [ PIT STOP____________________________ ]   NO IDENTITY LOADED         │
│                                                Fingerprint: —              │
│ [        CREATE PERMANENT KEY        ]         Last check: —                │
├────────────────────────────────────────────────────────────────────────────┤
│ STORAGE                                                                    │
│ GRANDPA  [ Not configured / local path________________ ] [Choose…]          │
│ USB      [ Not configured / backup path_______________ ] [Choose…]          │
├────────────────────────────────────────────────────────────────────────────┤
│ [Load existing]   [Verify]   [Back up]   [Recover]                          │
├────────────────────────────────────────────────────────────────────────────┤
│ RECEIPT / OPERATIONS                                      [Copy receipt]   │
│ No operations yet.                                                        │
│                                                                            │
├────────────────────────────────────────────────────────────────────────────┤
│ One application. One permanent identity. Reuse for every update.          │
└────────────────────────────────────────────────────────────────────────────┘
```

**Layout behavior**
- `CREATE PERMANENT KEY` is enabled only when name is valid, chosen local path satisfies protection prerequisites, no identity collision exists, and confirmation is accepted.
- Before crypto backend is qualified, build-slice 1 keeps Create, Verify, Back up and Recover *disabled*, with visible explanatory tooltip/status. `Choose`/input/compact display behaviors work for real.
- Path text truncates middle for display (not for storage), and reveals full location in accessible tooltip / selection view.
- Footer and receipt never impersonate real success. Responsive width: shrink labels/padding modestly; if too small, enlarge the window instead of hiding safety information.

## Decisions and gates
- 🟢 Owner chose A+B; compact/dense direction and V07 matrix are current design inputs.
- 🟡 Exact UI layout and final aesthetic acceptance remain proposed until Owner reviews.
- 🟠 Protection of signing secret and recoverable backups remains an engineering/design seam.
- 🟣 Native build, permanent key generation, protected application integration and release remain Owner-controlled gates; this document makes no claim that they occurred.

## Continuity / actual next action
Jenny implementation planning may use this single file as the **proposed** target; first prepare or execute Slice 1 only when authorized through existing GPOS production and tool contracts. Preserve native GPOS source, protected PIT STOP updater and V07 originals. This copy has not been synchronized to any external CURRENT GPOS authority.

## BONE WATCH / MINING FINDINGS
Candidate: dense-by-default cryptographic utility with truthful empty states and separately gated custody operations. Candidate only; no appraisal, Bone or XP awarded.
