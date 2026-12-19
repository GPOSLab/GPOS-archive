# GPOS WATCHTOWER — Windows isolated real-binary installation/rollback QA CHECKPOINT

Date: 2026-10-14
Status: Windows test artifact PREPARED; native execution PENDING owner field-test; production installer HOLD.

### Isolation
Does not invoke production `installkit.Install`, which only permits canonical project folder. Test-only Windows package calls existing `installChecked` in temporary folders. It is a transaction-core integration check, not a canonical in-app upgrade.

### Provenance
Baseline protected original WATCHTOWER v0.4.5 SHA256: `267629975b441ec42412d25f2c64a25aab0ef47a7cbf8e10b86ac16eac45ae9b`.
Repaired candidate Watchtower v0.4.6 SHA256: `4a7643a8cd9a68aed5f6e6a289a79602fe06ce3d328d5efb09a27562e766a7de`.
Packaged ZIP SHA256: `cd430ff85c71509ea5b4f47a2101eef29f0e89531870b17f3ab0dac65b0544cf`.
Source QA ZIP SHA256: `25797210517f8862daef3af37d5e1fddfe8f62fc78a21f92bd95a72ca7058a69`.

### QA executed in container
- Go unit and race tests (ten packages): PASS.
- GOOS windows amd64 vet: PASS.
- Native x64 Go test binaries and repaired app compile: PASS.
- Seven recorder source modules byte-identical to v0.4.6 source: PASS.
- 13/13 independent packaged/static integrity tests: PASS.
- Re-open ZIP CRC check: PASS.

### Native tests prepared, not yet executed
- Windows native inherited-handle fast-exit regression (repeat).
- Disposable-folder install actual v0.4.5 -> repaired v0.4.6; SHA, backup, and metadata postconditions.
- Launch repaired v0.4.6 real GUI in Windows TEMP directory, check PID and window title.
- Rollback restoring exact original v0.4.5 hash and metadata.
- Bad-PE native startup rejection then rollback.
- Protected occupied backup slot rejection, preserve original.

### Known limits (not proved)
- Production v0.4.5 in-app UPGRADE -> fixed helper handoff.
- Pinned v0.4.5 helper trust migration.
- Actual canonical production startup receipt / production release install.
- Diablo gameplay video capture.

### Current boundary
No overwrite or action on Grandpa by assistant. User can extract QA ZIP in separate normal folder and run `RUN_TEST.cmd`; script checks 4 binary SHA256 before execution and writes TEST_RESULT.txt. NO PowerShell/RDC/admin/network. Do not bypass security controls. If Windows smoke passes, release gate still HOLD for canonical migration authorization and full workflow proof.

CREW: Jenny technical scope; Jerry process race; NDT negative cases; Tom least-privilege guard; Dobby Go build; Karren artifact SHA; Farnsworth checks runtime proof gap; Homer pending real Windows tasting; Spike HOLD; Marusya stores checkpoint.
BONE: independent Windows transaction-core acceptance provides stronger evidence than pure Linux file tests, but does not validate canonical installer identity and handoff.
