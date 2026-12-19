# GPOS KeyGen — Lesson 4 Plant Signals / Lil Baker v9 live correction

**2026-10-28 America/Toronto | Existing GPOS Production Factory, Donkey Laboratory, Marusya | additive checkpoint, not authority supersession**

## 🍺 What actually happened

The Owner approved applying **existing Lesson 4, Plant Signals**, to the KeyGen Bakery, following Lessons 5 and 6. During the mandatory current-source inspection, the actual live `gpos-s8-keygen-lilbaker-v1` **v8** was found to contain a severely broken embedded Python recipe: **45,648 source characters, two `def main()` functions, duplicated helper/worker code, and a truncated regular-expression expression**. Cloud status `ACTIVE` and source fingerprint readback had not proved the embedded Python was executable. Earlier claims of v8 readiness were too strong. **Do not call v8 a qualified builder.**

The exact root cause of duplication in the earlier JS orchestration was use of `str.replace(anchor, replacementString)` with a Python regex containing **`$'`**. JavaScript expands `$'` to the whole suffix of the original string; that unintentionally copied the remainder of the Python builder into the replacement. The repaired orchestration uses a **replacement callback** (`str.replace(anchor, () => replacementString)`) to ensure literal insertion, then checks unique function anchors before deployment.

A known-good **v7** embedded builder was reconstructed from v8's retained sections. After reversing the four intended Android9 edits, its length was **22,940 characters** and its SHA-256 independently equaled the historical pinned v7 SHA **`8a36f8fdb705633b68e05bfa40798455a50b6c0d9591944e06fecc4bf2f61f9e`**. That is exact lineage evidence rather than a guessed source.

From that preserved original, one new copy was assembled with:
- Android9 `zipalign -f -p 4` instead of the old incompatible `-f 4`.
- `apksigner verify` restricted to Android9 API28 and acceptance of verified v2 **or** v3, one clearly identified signer.
- Binary Android manifest minSdk=28, targetSdk=35 typed-attribute checks instead of the old badging substring.
- **Lesson 4 read-only receipt diagnostics**: `REAL_TOOL_EXECUTION_FAILURE`, `RECEIPT_INSPECTOR_HOLD_REVIEW`, `UNKNOWN_INCOMPLETE_EVIDENCE`, `SOURCE_OR_POLICY_GUARD_HOLD`, and bounded structural proof only. They do not change the actual `HOLD`, build exit code, signing policy, APP ID, permanent signer custody, or installer/release permission.
- Safe delivery-client migration from known earlier v7 or broken v8 recipe hashes to the exact v9 recipe hash, preserving the existing device-authentication logic and all seven other source-bundle component hashes.

## Genuinely executed proof

| Item | Actual result |
|---|---|
| Recovered original v7 source SHA256 | `8a36f8fdb705633b68e05bfa40798455a50b6c0d9591944e06fecc4bf2f61f9e` exact match |
| v8 damaged recipe | confirmed 2 main definitions and a cut-off Python regex |
| Python helper file | SHA256 `9def4f89884212e09db808432b3bb32d0b62e045dc9521d86c2f0873b1ce267a` |
| Local helper test | 23/23 PASS; real Python 3.13 |
| Local historical Bakery integration test | 8/8 PASS; including real Python AST parse and exact-once source patch on historical LAB04 source |
| JS literal replacement negative check | PASS: `$'` expansion reproduced and callback prevented it |
| v9 deployed endpoint | `gpos-s8-keygen-lilbaker-v1` ACTIVE v9 |
| v9 builder source SHA256 | `2befd298c3edf3652354746806a69c126357cd6a082b39d8506f81afeb5a8cfe` |
| v9 delivery client SHA256 | `adeb4d689185993588acfc75cf66a1751e11ea8a182f89566b1085085e5dc3c9` |
| v9 function `index.ts` SHA256 | `3f4d7f291539bd890b9384641bbb53478d032fb8c7b8b881121852b4a79b2a05` |
| Provider v9 deploy SHA256 | `a56a11bcdcb82ffc0e158fdb8641bb0e6d3aae3387649811c3e8a2275ddbaf9d` |
| v9 readback | exact function and recipe string equality, 1 `main`, 1 each helper, unchanged 7 component pins |

**Qualification limit:** The actual exact v9 26,436-character Python builder source was checked by source-structure and SHA in the server-readback process, **but was not exported and parsed as a whole by Python in this turn**. Syntax was verified on the *historical builder plus the exact same helper/patch pattern*, not as an independent complete v9 Python parse. This distinction remains YELLOW for device readiness. No native Android9/APK signing or authenticated physical-phone delivery was performed in this Lesson 4 mission.

## Owner controls and GPOS factory

- **Owner:** user agreed to Lesson 4; this authorizes bounded existing-Bakery recipe correction but **does not** authorize app installation, production key creation, real permanent-key transfer, release, or GitHub use.
- **Gertruda / Dobby:** original version recovery and exact source pins; read-only evidence.
- **Jenny / Lil Baker:** surgical fix to embedded LAB04 recipe and corresponding existing delivery checksum contract; no new standalone factory.
- **Donkey / Jerry / Farnsworth:** 31 focused tested cases, protected-gate checks and source-integrity discovery; this is **method work by the assistant**, not independent autonomous character executions or an external human QA verdict.
- **Marusya:** v8 failure evidence supersedes the former optimistic v8 source-readback claim; v9 is current live source service. Historical source and receipts preserved.
- **Spike:** permanent keys, actual installed KeyGen, self-upgrade and release remain OWNER HOLD.

No `.py` file was delivered to the Owner; files here are internal tests and receipts only. No GitHub operations, no automatic monitoring, no Grandma changes, no genuine key materials.

## Next single action

First complete **actual whole-builder syntax admission** and **authorized native Android9 signature bridge test** through a verified existing runner, without putting more Python files on Grandma or re-running unrelated crypto tests. If no qualified test route is available, HOLD the native proof. Do not silently reinterpret the live service's `ACTIVE` state as a successful signed APK or working installer.

## BONE WATCH / MINING FINDINGS

**Strong candidate finding:** When generating source through JavaScript's `String.replace`, Python regex `$'` sequences can expand to the full source suffix and create duplicated, syntactically broken code even though deployed bytes and manifest hashes agree. For exact source insertion, use a replacement callback, then parse the complete emitted language and assert unique entrypoints; deployment readback is not enough. **No Bone ID / XP / original v0.5 lesson approval awarded.**
