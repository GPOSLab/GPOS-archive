# Jerry Final External Seal — Scammer v0.4

**Package:** `BEERLICITY_WIN95_CD_v0.14.zip`
**SHA256:** `f382df5cc7809ebd6679f509cd7ff18aa8433838de45c157bff42ab664556d00`
**Result: 13/13 CLEAN**

This certificate is intentionally stored outside the ZIP it verifies.
The shipped Scammer engine is an evidence analyzer; Jerry also checks that no network/exploit/command-execution machinery was introduced.

| Jerry | Test | Result |
|---|---|---|
| J1 | ZIP CRC/integrity clean | **PASS** |
| J2 | Manifest hashes verify extracted sealed ZIP | **PASS** |
| J3 | CHECKSUMS equals manifest inventory | **PASS** |
| J4 | No pycache/pyc release junk | **PASS** |
| J5 | Registry v1.6 active; v1.5 archived | **PASS** |
| J6 | Scammer engine hash matches Registry | **PASS** |
| J7 | Scammer adapter hash matches Registry | **PASS** |
| J8 | Scammer contract hash matches Registry | **PASS** |
| J9 | I5 packaged 5/5 with GREEN baseline | **PASS** |
| J10 | Deep recheck packaged 52/52 | **PASS** |
| J11 | I13/CC13 GREEN: 12 unique + Professor #13 | **PASS** |
| J12 | Sealed Registry: Scammer GREEN / no RED-HOLD | **PASS** |
| J13 | One active Scammer version; analyzer has no exploit/network executor; mutation remains forbidden | **PASS** |