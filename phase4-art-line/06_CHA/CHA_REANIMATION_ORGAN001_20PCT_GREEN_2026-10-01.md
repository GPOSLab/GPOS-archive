# CHA REANIMATION — ORGAN-001 — 20% GREEN

Date: 2026-10-01
Authority: current checkpoint for CHA Organ-001 reanimation
Status: 🟢 20% GREEN — earned on Grandpa
Supersedes: `CHA_REANIMATION_ORGAN001_20PCT_HOLD_2026-10-01.md` for current progress status.

## Integrity note

The previously reconstructed v3 kernel/test payload bytes were not recoverable from the qualified command ledger: the v3 RESET receipt existed, but no v3 CHUNK receipts existed. The 20% gate was therefore completed through an explicit recovery baseline using the exact, already hash-locked v2 kernel. Nothing was relabelled as v3.

## Qualified specimen

Kernel:
- Path: `C:\GPOS\Projects\STANDALONE\Crooked Hand Artist\REANIMATOR_LAB\ORGAN_001\KERNEL\cha_organ001_kernel_v2.py`
- Bytes: 4421
- SHA-256: `020797C26406F4E3A46E5BA9A6A07C043D1D100B58872347673B7075462AA5E9`
- Proven transport history: Artifact Bridge COMMIT + Lab COPY through Grandma → Grandpa Bridge.

Recovery test pack:
- Path: `C:\GPOS\Projects\STANDALONE\Crooked Hand Artist\REANIMATOR_LAB\ORGAN_001\TESTS\cha_organ001_test_recovery_v4.py`
- Bytes: 4646
- SHA-256: `D0B7BA565C15DA2E182815309328A213A118B69BE1DB83815500CF91C8AE997E`
- Artifact Bridge COMMIT, Lab COPY, and destination HASH all verified on Grandpa.

Fixed Python runner:
- `C:\GPOS\Projects\STANDALONE\Crooked Hand Artist\LAMA_ENV\Scripts\python.exe`
- Qualified by `GPOS_FS_STAT` before use.

## Grandpa execution proof

Final bounded verb: `GPOS_CHA_ORGAN1_TEST`

Execution route:
`GPOS → Supabase Grandma Relay → Grandma/Termux Relay24 → SSH → Grandpa Bridge v1.10.6 → fixed Python → fixed Organ-001 recovery test`

Grandpa returned all ten passes:
1. EMPTY_MASK
2. FULL_MASK
3. EDGE_MASK
4. GREY_MASK_BINARY
5. MALFORMED_CANDIDATE
6. SIZE_MISMATCH
7. RGB_MODE_CONTRACT
8. RGBA_CONTRACT
9. PROTECTED_BYTE_INVARIANCE
10. NO_AUTHORIZED_CHANGE

Required marker returned:
`CHA_ORGAN001_LAB_GREEN TESTS=10 KERNEL_SHA256=020797C26406F4E3A46E5BA9A6A07C043D1D100B58872347673B7075462AA5E9`

Gate also returned:
- `CHA_ORGAN001_LAB_GREEN`
- `KERNEL_SHA256=020797C26406F4E3A46E5BA9A6A07C043D1D100B58872347673B7075462AA5E9`
- `TEST_SHA256=D0B7BA565C15DA2E182815309328A213A118B69BE1DB83815500CF91C8AE997E`

Receipt completed: 2026-10-01 15:50:37Z.

## Nervous-system state used for proof

- Grandma Relay: Relay24
- Relay24 SHA-256: `9FDF7B392193AD56CAA6EBD5ACE89A63E1B99022F72DE88B006B60A4E88FF62C`
- Grandpa Bridge: v1.10.6
- v1.10.6 raw source SHA-256: `B2138F68E97BA85D085F20D3108F8DBB9D45590B5FF44FD3D5E66870879C96D0`
- v1.10.6 staged-file SHA-256 (Windows UTF-8 BOM): `871D5A3484920B55C4303716D86959172B48D17A8DD1C1D79C56AAA8991279A0`
- Delegated base: v1.10.5
- Base SHA-256: `7B90C806AD263AAA7EC57E445508AE85473CDC52501640EE00E7C5BB3CEE61BA`

Relay24 adds only the exact `GPOS_CHA_ORGAN1_TEST` allowlisted verb needed for this proof. Bridge v1.10.6 accepts that verb with no arguments, checks the exact kernel/test hashes and fixed Python path, executes the fixed test only, and delegates all other actions to the hash-pinned v1.10.5 base.

## Reliability note

A transient Tailscale peer loss caused the first v1.10.6 staging attempt to time out. The qualified Grandma triage later proved the peer reachable again, after which staging, activation, version verification, Relay24 activation, and final test all completed GREEN.

RDC is not part of the qualifying 20% proof. The qualifying proof above used the normal non-RDC GPOS nervous-system route.

## Checkpoint

🟢 15% GREEN remains valid.
🟢 20% GREEN is now earned.
⏸ Stop here at the requested 5% boundary. Do not claim 25% until a separate 20→25 reanimation gate is defined and proven.
