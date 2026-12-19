# GPOS Watchtower — disposable end-to-end Windows test / October 14, 2026

Status: OFFLINE QA PASS; NATIVE WINDOWS E2E NOT YET RUN; PRODUCTION RELEASE HOLD.
Owner scope: test protected legacy updater migration, in-app UPGRADE v0.4.6 -> test-only v0.4.7, launch receipt, double rollback, BEFORE any canonical v0.4.5 modifications.

Prior native owner evidence: inherited-handle handoff test PASS; isolated real binary installation/GUI/rollback test PASS. These prior tests DO NOT prove this new full workflow.

Package: GPOS_WATCHTOWER_E2E_SANDBOX_WINDOWS_OWNER_FLIGHT_TEST_2026-10-14.zip
SHA-256: f3cf47591a63bc78866ac018ca8993569a6d61615fe3fe0008c9b02117826684
Outer ZIP size: 9,872,556 bytes.
Inner test candidate TEST_UPGRADE_v047.zip SHA-256: 151fff76ad20ad92c94eee50d2047d48ccb4bc862e7bf3d18e6579b150154d3a.
Original v0.4.5 protected EXE SHA-256: 267629975b441ec42412d25f2c64a25aab0ef47a7cbf8e10b86ac16eac45ae9b.
Original updater pinned SHA-256: 4a3f3d7f0edc7792f9ddae55f0fc0a54cd0cbea34a037c7418eea305531553ff.
New sandbox updater SHA-256: 57ec27cee1c2d123f08e381c725b0f9c388f83749efae7639e006dab872c55f4.
Sandbox v0.4.6 EXE SHA-256: a63e5405982ceed6b81aea7db33e8b35472aec4272767d25ad413ade1013f4b4.
Sandbox v0.4.7 EXE SHA-256: 93a0471501ca1ae488a4465bc65437fea7a7fe9be40fa9f206b0ad8991bc0b08.

Test harness design:
- All test binaries hard-reject a non-unique direct child of OS Windows TEMP as destination; never point at canonical C:\GPOS\Projects.
- Original v0.4.5 and helper are copied from exact verified historical release ZIP into private temp test root.
- Test QA migrator stages and checks replacement v0.4.6 and repaired helper, retaining originals under MigrationRollback. This is a TEST-ONLY migrator; no PRODUCTION migrator is claimed/qualified.
- Actual test v0.4.6 GUI must appear by PID/WindowText and the owner must use its actual UPGRADE UI to select self-consistent v0.4.7 package, approve only the TEMP location.
- Repaired helper uses inherited process handle rather than OpenProcess/PID reopen, revalidates package and registration, installs with rollback and native GUI startup receipt.
- Independent stage-2 tester checks installed.json, EXE SHA, backup SHA, receipt, updater SHA, then reverses upgrade and original test migration to byte-identical v0.4.5 and original updater.
- The test refuses overwrite on file collisions; no automatic deletion of records. No admin, PowerShell, network, RDC, or canonical mutation.

Actually executed OFFLINE tests:
- Both Go source variants: ordinary test suites PASS; -race PASS; GOOS=windows GOARCH=amd64 go vet PASS.
- Test-only helper, both sandbox GUI EXEs, QA launcher cross-compiled for Windows x64; PE-header validation PASS.
- Actual inner ZIP accepted by original upgradekit.ReviewZip on Linux: version v0.4.7, exact embedded EXE SHA; member manifest and hashes valid.
- Outer ZIP reopened CRC PASS; 7/7 file hashes valid; Windows x64 PE headers valid; 7 certutil hash checks in CMD runner.
- Seven recorder source modules byte-identical to preceding repaired source (both sandbox app variants).
- Independent Linux file-only rehearsal for safeguarded migration and both rollback paths: PASS, original v0.4.5 and helper final hashes restored. Native GUI launch intentionally failed on Linux because Windows EXE cannot execute. This does NOT count as a Windows end-to-end pass.
- Rehearsal CAUGHT a test-root-name length bug before delivery; fixed and retested.

PENDING / must not claim:
- User actually clicks UPGRADE and approves test ZIP on Grandpa; new sandbox app v0.4.7 starts and updater reports success.
- Verify-and-rollback script fully succeeds on Grandpa. Need screenshots of v0.4.7 and final PASS.
- Real protected canonical v0.4.5 -> repaired helper/app trust migration remains separate subsequent owner-gated production operation, NOT proved by test-only migration.
- Production v0.4.6 install, gameplay capture 15 FPS, publisher signing remain HOLD.

Selected crew methods: Gertruda/Ray original source/hash provenance; Jenny bounded build; Jerry and NDT regression/error-path challenge; Tom least-privilege/window TEMP-only guard; Dobby compiled Go builds; Karren 7/7 ZIP and source delta reconciliation; Homer real batch gate (Windows pending); Farnsworth separated Linux/synthetic versus native proof; Spike production HOLD; Marusya preservation.

Next: Owner downloads and extracts outer test ZIP, runs `01_PREPARE_SANDBOX.cmd`, uses test GUI UPGRADE + picks TEST_UPGRADE_v047.zip, screenshots v0.4.7, closes test app and success dialog, runs `02_VERIFY_ROLLBACK.cmd`, screenshots PASS/HOLD. NO production changes.
Bone Watch: CI compilation never substitutes for native process lifecycle proof; preflight bug caught and fixed by isolated rehearsal. Further reusable test-root validation improvements should be upstreamed only with distinct authorizations.
