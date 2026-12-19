# GPOS DOWNLOAD MANAGER — PRODUCTION CYCLE FIELD TEST #1 — CURRENT CHECKPOINT

**Date:** 2026-10-04
**Production slice:** MIXED
**Current completeness:** **~55%**
**Design slice:** 🟢 PASS FOR TRANSPLANT
**App/update slice:** 🟡 HOLD — live source/package/signing identity not reachable through a qualified current road from this chat.

## GREEN TO DATE

- Owner intent captured.
- Existing app screenshot classified as **FUNCTIONAL REFERENCE ONLY**; old color/pattern/layout are not frozen.
- Marge Master Brief complete.
- Jenny Blue Dragon and UI Forge technical briefs complete.
- Dobby Workbench Ticket UI advanced through Prototype 03.
- Actual Library-backed UI Forge **M7.1** engine qualified Prototype-03 manual manifest:
  - 17 regions;
  - 12 enabled actions;
  - Reference profile GREEN / 0 problems;
  - S20 FE logical 360×800 GREEN / 0 problems;
  - Compact 390×844 GREEN / 0 problems;
  - Large 412×915 GREEN / 0 problems.
- Icon Candidate 01 rejected internally as too stock/generic.
- Icon Candidate 02 repaired toward queue/controlled-transfer semantics and includes micro variants.
- Production Design RC1 packaged, hashed and preserved.

## MARGE FINAL CUT — DESIGN RC1

Visual language: **Workbench Ticket**.

- warm neutral canvas;
- deep navy structure;
- orange transfer/progress signal;
- clear single primary action by state;
- rounded task cards instead of equal-weight button rows;
- explicit queue area;
- quiet readiness/footer state.

Functional sequence remains:
**PASTE → ANALYZE → SELECT → DOWNLOAD → MANAGE**

Marge status: **DESIGN DIRECTION FROZEN FOR TRANSPLANT RC1**. This is not an app-release claim.

## JENNY — TRANSPLANT BOUNDARY

When live source becomes reachable, change presentation around existing logic only. Preserve the real downloader/browser/session/media/queue/file-open behavior. Do not replace working logic with prototype behavior.

Before any in-place update build, recover and verify:
- exact source tree;
- package/application ID;
- versionCode/versionName lineage;
- build command/toolchain;
- signing certificate/signing identity compatibility;
- current APK identity where available.

## DESIGN RC1 EVIDENCE

Bundle:
`GPOS_DOWNLOAD_MANAGER_DESIGN_RC1.zip`

Bundle SHA-256:
`ED9626B97D6B02F71ABD2084DE35B3A020CCCD5F5B4B4159FE4AE01F58F60AF0`

Key component hashes:
- Prototype-03 HTML: `3AAAA3D11148593DC127B7C3FA2043B994B183D7B67E5AEE472FB68842AFDFA2`
- Prototype-03 PNG: `0C5AC1F704E0C1E416D2E766DF908D2FB274B516E05E7DBF0A1F6D2ED1D826A4`
- UI Forge M7.1 report: `0DB68DBBAB7B94AD366D6211F3D45811A5E2B8DDDD2D0D8FCC5C9941ED477A79`
- Icon Candidate-02 ZIP: `47F41C22DDC40122442914DA28C55AC42C303825F64A9D1899E797E937D307B6`
- Icon contact sheet: `07CB54BC6769E392697CA4AC93EDF5702EBFFA9D019EC0CBE67753562DCB2A32`

## CHARACTER QA — DESIGN SLICE

- **Kolobok:** geometry/touch-envelope interlock; Prototype-01 dead-space and status-text defects were repaired before RC.
- **Jerry:** rejected Icon Candidate 01 as overly stock/generic and forced queue-specific semantics in Candidate 02.
- **NDT Guy:** preserved proof-layer separation: design/UI-engine GREEN ≠ source transplant GREEN ≠ build GREEN ≠ Android runtime GREEN.
- **Michelin Guest / fresh eyes:** Design RC1 reads as a download/transfer workstation and no further design-family restart is justified before real-source contact.
- **Farnsworth:** current design QA is sufficient for transplant; code/function preservation cannot be audited until actual source is exposed.
- **Spike:** `DESIGN_SLICE_PASS_FOR_TRANSPLANT`; `APP_RELEASE_HOLD_SOURCE_IDENTITY`.

## TEAM KARREN — DESIGN RECONCILIATION

Expected Design RC1 package components are present and hashed:
1. UI HTML;
2. UI preview PNG;
3. UI Forge report JSON;
4. icon package ZIP;
5. icon contact sheet PNG;
6. transplant spec;
7. SHA256SUMS.

No APK is expected in Design RC1. Its absence is intentional, not a missing artifact.

## SOURCE RECOVERY STATUS

Canonical project home remains historically established as:
`C:\GPOS\Projects\STANDALONE\GPOS Download Manager`

Current ChatGPT-accessible Library does not expose the full live source tree or update identity. Targeted searches of Library, Google Drive, Dropbox and connected GitHub did not recover a source copy suitable for safe in-place update work.

The retired GrandpaGate path is **not** to be resurrected merely to finish this job. RDC remains forbidden. No generic remote shell is to be invented.

## SECURITY SIDE FINDING — FACTORY F1

Supabase currently reports Row Level Security disabled on eight `factory_f1_*` tables. This is a genuine security issue because anon/authenticated client roles can potentially access those rows depending on grants. No automatic remediation was applied: enabling RLS without correct policies could break the factory. This requires a separate deliberate security repair, not an opportunistic change during the Download Manager job.

## NEXT EXACT ROUTE

1. Reach/recover the real Download Manager source + package/build/signing identity through a current qualified non-RDC production road.
2. Jenny maps Design RC1 to the actual framework/source structure.
3. Transplant UI while preserving logic.
4. Integrate accepted icon assets.
5. Build an **update-compatible** APK with real package/signing identity.
6. Verify package, signature, hash, version lineage and functional preservation.
7. Character QA on the real app.
8. Team Karren reconciliation.
9. Farnsworth checker-of-checker.
10. Spike final app-release gate.
11. Grandma Supervisor installer/update handoff.
12. Owner taps **Update**.
13. Runtime proof on device.
14. Marusya closes CURRENT.

## HARD RULE

If the source road remains unavailable: **VISIBLE HOLD**, not silence, fake rebuild, guessed package identity, or infrastructure resurrection.

**MARUSYA DELTA:** Production Field Test #1 advanced from ~45% to ~55%. Design slice is now RC1 / PASS FOR TRANSPLANT with exact hashes and character QA. The only major blocker is the real app source/update identity road.

**BONE WATCH:** Finish every stage that can be proven, then stop exactly at the first unprovable seam. Design is no longer the blocker; source identity is.
