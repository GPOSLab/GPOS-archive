# GPOS STANDALONE — TOOL007 / READ-ONLY SALVAGE AUDIT

**Source:** `STANDALONE.rar`; **SHA-256:** `20357c4d22417af752d8b71863cd8d095f6128b6395ea549b4cd8f3d38f84bda`. Archive unchanged. 2,200 entries, 1,613 regular files, 549,854,665 uncompressed bytes, 10 top-level folders. Selectively extracted 272 text/source files (1,219,505 bytes) to isolated inspection workspace; 0 extraction mismatches. No original source mutation, release, install or Windows executable launch.

## Salvage disposition (actual archive paths)

1. **KEEP / RECOVER — `Icon Maker/v0.5/`:** authentic Blue Dragon v0.5 / 95% (previously pinned 9 source SHA hashes and original 195/195 Node tests PASS; actual family engine run). Already recovered separately and saved to GPOS Library. Older `Icon Maker/v0.3/src` accounts for ~380 MB; treat as old Electron environment/dependencies, not Grandma runtime engine.
2. **KEEP / READY FOR READ-ONLY USE — `GPOS Photo Organizer/`:** Windows/Python v0.1 source, CLI, GUI and four original unit tests rerun **4/4 PASS**. Provides read-only image inventory, exact and near-duplicate detection, and non-destructive review/export. Android v0.2 source and exact 2,569,314-byte debug APK also present; recovered APK SHA-256 **matches** project build receipt `8dda03...a2a88d5`. Android **minSdk 29** (Android 10), **not installable on Grandma Android 9/API 28** without adaptation. Phone runtime remains unproven.
3. **KEEP / OLDER CANDIDATE — `Fairies dwelling/GPOS_Fairies_Upgradable/`:** Go `SOURCE_FOR_REVIEW` for versioned Fairy workshop v0.4 RC1; reran both work_app and launcher Go package tests: **PASS** with `GOPROXY=off`. Windows launch/update is NOT proven. Compare against newer LAB06 before adoption; do not overwrite working machinery.
4. **KEEP / RECONCILE VERSION — `Reminder/Reminder-v0.5.0-design/`:** Android Java/Gradle project, real notebook visual references, calendar/alert/overlay + Supabase sync code. Current app gradle manifest `versionName = 0.4.0-rc1` despite folder name `v0.5.0-design`; **minSdk28**, Android 9 compatible in principle. Old `v0.1` static test rerun **12/13**: check #10 rejects INTERNET permission even though later source includes real sync; likely obsolete test expectation. This is NOT an APK/runtime FAIL determination; compare newer current source before updates.
5. **KEEP SOURCE / CORRECT LABEL — `Pocket_Helm/`:** actually `GPOS Production Instruments` / Watchtower v0.4.6 source, not a proven Pocket Helm application. Reran offline `go test ./...`: **11 internal packages PASS** plus lab module compiled. Earlier synthetic observer→loopback→SHA proof is historical; no Windows-native execution claimed. Valuable reuse for capture, frame-clock, archive and observer instrumentation; NOT proof Pocket Helm exists here.
6. **KEEP EXISTING, DO NOT DOWNGRADE — `UI Forge/`:** old M1–M6.2 Python/HTML region mapping and v0.1.1 guard, reference art. GPOS Library separately has newer M7.1 executable JavaScript engine. Recover unique references/algorithms only; **do not replace M7.1** with older archive content.
7. **KEEP AS CANDIDATE — `Material Factory/`:** Windows-first `MaterialWorkshop_Windows_FieldTest.exe` and QA/README, supports Gecko workbench; README explicitly says Chameleon and update-install remain unimplemented. No full Windows source folder; not an equivalent replacement for current Android Material Factory.
8. **KEEP AS ROLLBACK/QA — `Watchtower Observer/`:** pinned v0.4.5 and trial v0.4.6/0.4.7 executables, updater/adoption helpers and SHA manifests. Windows field install and update gates remain HOLD. Never promote test executables to production.
9. **REFERENCE ONLY — `UFO/FactoryBriefs`:** assembly/CHA screenshots, receipts and descriptions; **not a verified UFO connector runtime/source**. The newer UFO v0.2 physical connection evidence exists separately.
10. **NO SOURCE IN ARCHIVE — `Download Manager/` and `Ad Forge`:** `Download Manager` is only an empty directory; Ad Forge is absent. Recover elsewhere if needed.

## Verification log

- `GPOS Photo Organizer`: `python -m unittest discover -s tests -v` — **4/4 PASS**.
- `Fairies .../work_app`: `GOPROXY=off go test ./... -count=1` — **PASS**.
- `Fairies .../launcher`: same — **PASS**.
- `Pocket_Helm/SOURCE` (Watchtower/Production Instruments): `GOPROXY=off go test ./... -count=1` — **11 tested packages PASS**, no live Windows test.
- Reminder `tools/verify_project.py` — **12/13**, historical check #10 expects no INTERNET permission but current source has Supabase sync.
- Photo Organizer Android v0.2 APK SHA-256: **exact match** to project documented build hash; no APK installed or executed.
- Blue Dragon's earlier recovery: **195/195 PASS**, recorded separately.

## Reuse order

**Immediate:** Blue Dragon v0.5 + newest UI Forge M7.1 + existing Gecko/Chameleon integration (real icon production). **Next:** Photo Organizer read-only Windows source, then Fairy workshop source if distinct capabilities vs LAB06. **Later:** Reminder source reconciliation and Watchtower instrumentation. **HOLD:** Android 9 compatibility for Photo Organizer, real Pocket Helm product, Windows launcher/adoption, material-workshop release. Preserve master RAR immutable.

**TOOL006 A11 / Marusya:** Audit is read-only salvage evidence, not release/install/signoff. **Bone Watch:** Top-level project label is not proof of component identity; `Pocket_Helm` is a genuine misleading label. Partial kit is not necessarily latest canonical source. No XP minted.
