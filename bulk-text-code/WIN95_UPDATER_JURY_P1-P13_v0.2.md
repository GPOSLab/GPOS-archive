# WIN95 Updater v0.2 — Angry Jury P1–P13

| Jury | Attack | Result | Observed |
|---|---|---|---|
| P1 | Baseline registry | **PASS** | YELLOW R0 H0 |
| P2 | Malformed JSON fails safely | **PASS** | MALFORMED_JSON |
| P3 | Wrong status type | **PASS** | HOLD |
| P4 | Malformed dependency item | **PASS** | HOLD |
| P5 | Duplicate ID | **PASS** | HOLD |
| P6 | Normalized duplicate name | **PASS** | HOLD |
| P7 | Explicit HOLD authoritative | **PASS** | HOLD/HOLD |
| P8 | ACTIVE_VERIFIED requires evidence | **PASS** | VERIFIED_WITHOUT_DATE,VERIFIED_WITHOUT_SOURCES |
| P9 | Self dependency blocked | **PASS** | HOLD |
| P10 | Cycle detected | **PASS** | HOLD |
| P11 | PLANNED is SKIP | **PASS** | SKIP |
| P12 | Jerry Ledger boundary structural | **PASS** | HOLD |
| P13 | Silent auto-update blocked | **PASS** | RED |

**Final: 13/13 PASS.**