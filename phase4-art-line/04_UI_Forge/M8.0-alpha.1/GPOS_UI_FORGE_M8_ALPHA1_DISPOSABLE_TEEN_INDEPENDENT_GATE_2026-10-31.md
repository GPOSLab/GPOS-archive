# GPOS UI Forge M8.0-alpha.1 — Disposable Teen independent qualification gate

**Date:** 2026-10-31 (America/Toronto)
**Existing home:** `/GPOS/Projects/UI Forge/M8.0-alpha.1/`
**Owner's order:** Disposable Teen independently tests first; only afterwards is Owner agreement/acceptance considered.
**Status:** 🔴 TEEN EXECUTION BLOCKED / 🟣 OWNER ACCEPTANCE HOLD. This is an assignment and custody card, **not a test receipt**.

## Actual Teen connectivity checked
- `get_bench_status`: GPOS Disposable Teen Own Linux Bench LAB01; historical local qualification only; `native_execution_host=OFFLINE_NOT_CONNECTED`; `command_dispatch=NOT_AVAILABLE`.
- `get_last_local_bench_receipt`: 2026-10-29, Linux amd64, 12/12 application tests + 12/12 bench checks, profile `lil-plugin-creator-lab02-unittest`; unrelated historical result, **not UI Forge M8 evidence**.
- **No independent new Teen run occurred**. No pending background execution, scheduled dispatch or false test promotion.

## Frozen inputs to hand to a future *qualified live* independent runner
- `GPOS_UI_Forge_M8_0_alpha1_Source_Test_Archive.zip`
  SHA256 `258d1688155c81a57f6cc2d0b0b3acfc963b21217810645b23f0f007329f6e07`
- `GPOS_UI_Forge_M8_0_alpha1_Live_Preview.html`
  SHA256 `238eddb4dda9eaf3eb312e07bb9b67f7e2ec85ae7e7b5a109eff55c8143d243a`
- Protected M7.1 engine SHA256 `19a225f999d2fd3d42bc99ee24dcd06d7a8e4c3f6b735d9d09b350bccc9c4986`.
- Existing author-produced `TEST_REPORT.json` is prior *developer evidence*, never an independent Teen PASS.

## Bounded Teen test specification (NOT RUN)
1. Verify package, hashes, file inventory, paths and no writes to protected originals. Tampered/missing-source negatives must fail.
2. Read `README.md`, `m8_contract.js`, `m8_workbench.html` and test scripts independently; identify contract assumptions and safety holes. Record individual defects.
3. Run source tests in an isolated Linux environment (`node test_contract.js`), recording executable versions, stdout/stderr and exit code. Do **not** substitute an old receipt.
4. Run browser tests if Chromium and Playwright are available, recording each scenario/width. Existing script `test_preview.py` assumes Chromium at `/usr/bin/chromium`. Do not treat dependency failure as a functional PASS.
5. Independently challenge all four selectors: Player, Browser, KeyGen and Login; simulate every available action; check interactions don't perform real navigation, audio, credential work, key generation or installation. Confirm there are no network or secret requests.
6. Test compact widths 360/390/412, desktop 1280, plus independent cases: 320px, long labels, 200% text/zoom, keyboard navigation and error/success/empty states where implemented. Clearly distinguish unsupported behavior from a verified defect.
7. Compare illustrative Before/After screens for actual DOM geometry, overflow and touch target sizes. Identify fake `GREEN`/false evidence, unknown state coercion and mistakes in the status/metric/comparison contract.
8. Produce captured screenshots and measured DOM data, with exact browser/platform versions. Differentiate simulated geometry fixture PASS from actual DOM test and real Android field QA.
9. Produce one signed-off **independent** result: `PASS`, `FAIL`, or `HOLD`, with reproducible commands, observations, source SHA256, negatives, discrepancies, and untested areas. No claims of character autonomy or Android device tests.

## Admission and authority
- Teen receives **only** this isolated sandbox candidate and public, read-only source; not Owner passwords, signing keys, live KeyGen backups, installed apps, repositories or app credentials.
- Teen's independent test does **not** replace actual Owner visual acceptance or qualified real-device testing.
- If Teen reports FAIL or HOLD, repair/retest this same alpha under separate scope before advancing.
- 🟣 Owner agreement is **after** independent evidence review. No M8 milestone promotion, package install, original overwrite or RELEASED claim.

## Marusya status
Saved as additive test-assignment record in existing UI Forge alpha home. Does not supersede the M7.1 checkpoint, M7.2.2 lineage record, existing M8 brief or earlier authored test receipts.

## 🦴 BONE WATCH / MINING FINDINGS
Candidate: independent QA must have an actually live runner and an artifact-specific receipt; historical certification or tool metadata cannot turn an unexecuted assignment into PASS. Dedupe with existing Donkey/Teen/Anti-Solo QA methods. No new Bone or XP.
