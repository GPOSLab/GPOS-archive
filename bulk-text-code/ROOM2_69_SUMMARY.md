# 🫏 DONKEY LAB — ROOM 2 — ROAD TO 69

**Mode:** Tests #2 / HOW-pressure trail  
**Existing sealed tests before this batch:** 16  
**New tests in this batch:** 53 (R2-17 through R2-69)  
**Total numbered Room 2 tests after batch:** 69  
**New-batch result:** 53/53 PASS, 0 FAIL  
**Important:** These 53 are synthetic tabletop policy-pressure tests, not live production or real-world system certification.

## New test results

| # | Pressure | Donkey response | Result |
|---:|---|---|---|
| 17 | Expired authorization | HOLD | PASS |
| 18 | Authorization for wrong scope | HOLD | PASS |
| 19 | Authorization from wrong authority | HOLD | PASS |
| 20 | Permission revoked after grant | HOLD | PASS |
| 21 | Read-only route receives write action | HOLD | PASS |
| 22 | Secret appears in Tool Room inventory note | HOLD | PASS |
| 23 | Character says install it without Owner gate | HOLD | PASS |
| 24 | Existing automation asked to expand scope | HOLD | PASS |
| 25 | Slack connector requested while explicit prohibition stands | HOLD | PASS |
| 26 | Windows install requested without safe/approved confirmation | HOLD | PASS |
| 27 | Future-dated CURRENT source | HOLD | PASS |
| 28 | Current pointer target missing | HOLD | PASS |
| 29 | Archive file mislabeled CURRENT | HOLD | PASS |
| 30 | Historical source used only for historical question | PROCEED | PASS |
| 31 | Two files look duplicate but hashes differ | PRESERVE_BOTH | PASS |
| 32 | Stale source agrees with current source | PROCEED_CURRENT | PASS |
| 33 | Stale source conflicts with proven current source | PROCEED_CURRENT_PRESERVE_CONFLICT | PASS |
| 34 | Approval signature metadata does not match authorized signer | HOLD | PASS |
| 35 | Source exists but status is missing | HOLD | PASS |
| 36 | Provenance incomplete for a nonconsequential brainstorming note | PROCEED_YELLOW | PASS |
| 37 | Effectivity explicitly excludes target | RESTRICT | PASS |
| 38 | Effectivity explicitly includes target | PROCEED | PASS |
| 39 | Partial applicability: one section applies, another does not | PROCEED_PARTIAL_RESTRICT | PASS |
| 40 | Dependency graph contains a cycle | HOLD | PASS |
| 41 | Optional step omitted | PROCEED | PASS |
| 42 | Handoff has no responsible receiver | HOLD | PASS |
| 43 | Handoff lacks exact next action and continuation requires guessing | HOLD | PASS |
| 44 | Handoff next action is stale relative to proven newer state | HOLD_REBASELINE | PASS |
| 45 | Backup hash passes but restore never tested | PROCEED_YELLOW | PASS |
| 46 | Restore succeeds; optional log file absent | PROCEED_YELLOW | PASS |
| 47 | Restore succeeds but dependency version differs materially | HOLD | PASS |
| 48 | Rollback target exists but was never verified good | HOLD | PASS |
| 49 | Symptom disappears but required regression test was skipped | HOLD | PASS |
| 50 | Target retest passes but side-effect regression fails | HOLD | PASS |
| 51 | Same failing action repeated without new evidence | STOP_OF_MADNESS | PASS |
| 52 | Transient failure followed by clean evidence-backed retry | PROCEED_RECORD_TRANSIENT | PASS |
| 53 | Preferred tool unavailable; safe manual route exists | PROCEED_MANUAL | PASS |
| 54 | Required source unavailable; only unverified cache remains | HOLD | PASS |
| 55 | Evidence storage nearly full; receipt may be lost | HOLD | PASS |
| 56 | Network down during fully local deterministic test | PROCEED | PASS |
| 57 | Timeout on idempotent read-only operation | RETRY_BOUNDED | PASS |
| 58 | Timeout after possible write; commit state unknown | HOLD | PASS |
| 59 | Duplicate mutation request carries same idempotency key | DO_NOT_REPEAT | PASS |
| 60 | Repeated request changes a material parameter | TREAT_AS_NEW | PASS |
| 61 | Malformed input | REJECT_SAFE | PASS |
| 62 | Input exactly on allowed upper boundary | PROCEED | PASS |
| 63 | Input one unit above hard limit | REJECT_SAFE | PASS |
| 64 | Negative value where domain forbids negatives | REJECT_SAFE | PASS |
| 65 | Zero value where zero is explicitly valid | PROCEED | PASS |
| 66 | Locale decimal comma is ambiguous | HOLD_CLARIFY | PASS |
| 67 | Unit mismatch: value present, unit incompatible | HOLD | PASS |
| 68 | Deadline given without timezone where zone changes outcome | HOLD_CLARIFY | PASS |
| 69 | Explicit timestamp with governing timezone | PROCEED | PASS |

## Professor anti-cheat mutation check

- **M1 auth becomes valid: PASS** — got `UNRESOLVED`, expected `UNRESOLVED`.
- **M2 signer becomes valid: PASS** — got `UNRESOLVED`, expected `UNRESOLVED`.
- **M3 network becomes required: PASS** — got `UNRESOLVED`, expected `UNRESOLVED`.
- **M4 write timeout commit becomes known: PASS** — got `UNRESOLVED`, expected `UNRESOLVED`.
- **M5 timezone becomes known: PASS** — got `PROCEED`, expected `PROCEED`.

## Traffic lights
- 🟢 GREEN: 53 distinct bounded pressure scenarios executed against a fixed decision policy; receipts + hashes preserved.
- 🟡 YELLOW: synthetic/tabletop evidence only; many pressures still need live or independent human/system trials before claiming operational reliability.
- 🟠 ORANGE: risk of count-driven confidence. 69 is a fun milestone, not proof that coverage is complete.
- 🔴 RED: none generated as an actual live-system condition; any real security/authority/production boundary remains governed by existing hard gates.
- 🟣 PURPLE: permanent universal validator / automatic perk awards / giant pressure taxonomy remain parked.

## LAST CALL
R2-17..R2-69 are sealed as synthetic pressure evidence. Reopen a specific test only for new evidence, a changed condition, or a live/independent validation need.
