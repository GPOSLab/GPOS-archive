# CURRENT — Data Steward / Grandpa Windows candidate handoff
Date: 2026-12-07 (Toronto)
Home: existing `/GPOS/Tool Room/TOOL-006 Mission Control/`
Additive to `GPOS_DataSteward_MRO_Identity_CURRENT_2026-12-03.md` and `GPOS_MRO_Chat_Harvest_CURRENT_2026-12-07.md`. Does not replace FIX019, C LIGHT, the source candidate, or existing acceptance records.

## Owner instruction / scope
Owner returned to Grandpa and explicitly reopened this bounded Data Steward task. This supersedes the temporary Grandpa reservation for this task only; it does not change the permanent device allocation or authorize unrelated Muse work interruption. Scope: prepare and run a portable, isolated Windows x64 candidate check against a harmless GPOS metadata fixture. No installation, no replacement of protected FIX019, no live database, no customer/workplace data, no C LIGHT change, no external release.

## Exact source custody and fresh assistant-side verification
- Protected FIX019 parent archive: 636,396 bytes, SHA256 `9fc0507579ce2f423fec490aad813ab20ccf4170b5ee3dbd5e870ae5e8975fa9`; 53 members; ZIP CRC PASS.
- MRO identity source candidate: 702,723 bytes, SHA256 `367d428d39c334400ecc91c0c9398d00752fe1c6c530a9f18f494a78770713e0`; 42 members; ZIP CRC PASS; contains exact parent bytes and overlay manifest.
- Reconstructed candidate in a fresh isolated workspace. All four overlay `before` and `after` hashes matched; 50/53 original parent members remained byte-identical.
- Go 1.23.2, offline, standard library only: `go test -count=1 ./...` PASS; `go vet ./...` PASS.
- Fresh Linux candidate audit of the 5-row x 7-column GPOS MRO metadata inventory: correct pin returned AUDITED / PIN_MATCH / 0 issues / 0 review / 0 changed cells; deliberately wrong pin returned HOLD / PIN_MISMATCH / exit 3 / zero rows and columns; input hash unchanged. This is a metadata fixture test, not an independent semantic review of the five source documents.
- Windows x64 executable cross-compiled successfully from the verified candidate using Go 1.23.2, `GOOS=windows GOARCH=amd64 CGO_ENABLED=0`. PE32+ x86-64, 4,171,264 bytes, SHA256 `7a0bb5cce2839a70bae1ad1d8ed13c91411e4a84783909b108a3b28c483954ba`.
- No Windows-native execution has occurred yet. Cross-compilation is not Windows field acceptance.

## Prepared portable package
`GPOS_DataSteward_Grandpa_Windows_Candidate_2026-12-07.zip`
SHA256 `94657cc9dda0b15c03e64b0d1eeae7a9035012223baef04c56c97d19fc1c473e`.
Contains the Windows candidate executable, exact source candidate ZIP, candidate manifest, pinned five-row metadata fixture, README, and a bounded PowerShell/CMD test runner. Runner verifies executable/source/fixture hashes, version, correct-pin AUDITED result, wrong-pin HOLD result, absence of review/summary outputs after wrong pin, and unchanged input hash. Writes only a new `RESULTS-*` folder alongside the package.

The package is not an installer and does not connect to the live GPOS database. It makes no registry, PATH, service, permission, or installed-file changes. It requests no elevation. If Windows Defender, SmartScreen, or organizational policy blocks it, stop and do not disable or bypass protection. If the normal PowerShell policy blocks the runner, stop rather than changing policy.

## Separate open gates
- Cletus CustomerTrial01 checkpoint was recovered. It records a synthetic handoff package and explicitly says the first-look customer-comprehension examination and feedback are still pending. No completed Cletus acceptance was found; do not claim one.
- Windows-native candidate execution remains pending on Grandpa.
- Full Windows regression, long-run stability, GUI, C LIGHT, customer acceptance, customer data handling and commercial release remain unqualified/HOLD.
- Candidate engine version string remains `DataSteward-RECOVERY03-FIX12-2026-11-23`; this is not an issued FIX020.

## Next action
Owner extracts the package into a NEW folder separate from the protected Data Steward installation/source and runs `RUN_MRO_WINDOWS_CHECK.cmd`. Preserve the complete `RESULTS-*` folder. Return `WINDOWS_NATIVE_RECEIPT.json` or the exact block/error message. If PASS, record only this narrow Windows field check; do not replace FIX019 or claim full Windows/client readiness. If FAIL/HOLD, stop and diagnose the evidence without repeating the same run unchanged.

## Opinion and continuity
GPOS: GREEN verified source package and portable test preparation; YELLOW Windows-native execution and Cletus comprehension; PURPLE protected replacement, installation, live integration and release.
DM: agrees. The source correction is useful, but this step is qualification, not deployment.
Jerry: keep the test instructions short; do not conflate cross-compiled with Windows-run.
Marusya: this is an additive checkpoint in the existing TOOL006 home; originals and earlier receipts remain unchanged.

🦴 BONE WATCH / MINING FINDINGS
Existing Nameplate principle reinforced: a digest confirms byte identity against a supplied pin, not source authority or business truth. The input snapshot correction also keeps the hash and parsed data tied to the same captured bytes. No new Bone ID or XP awarded.
