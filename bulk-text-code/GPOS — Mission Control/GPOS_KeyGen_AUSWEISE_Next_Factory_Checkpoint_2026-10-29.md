# GPOS KeyGen — next permanent-workflow stage: AUSWEISE public installed-app identity

**Date:** 2026-10-29 America/Toronto. **Existing factory:** KeyGen / Marge→Jenny / Donkey Laboratory / Marusya. **Authority:** Owner said "Next" following genuine Android 9 FIX03 synthetic signed-APK test PASS, not permission to generate a permanent signer, install or update APKs, or deploy a new Lil Baker version.

## MY ENGLISH

The Oct 29 Grandma Lil Baker v11 synthetic test is accepted as **GREEN within its exact synthetic scope** (9 reported checks, two exit codes 0, public certificate/v2/v3/tamper-rejection observations). It does not establish the signing lineage of currently installed KeyGen LAB06 or earlier apps or permanent-key release readiness. **Do not rerun it.**

Recovered the existing `GPOS_KeyGen_Permanent_Workflow_FACTORY_HANDOFF_2026-10-27.md`. Its next prescribed action is **AUSWEISE**, a one-time read-only inventory of installed KeyGen package IDs, version codes and public signing certificates before choosing a stable self-signer identity / update route. The original helper `GPOS_KeyGen_AUSWEISE_READ_ONLY_Grandma_2026-10-27.sh` only recognized `Signer #1 certificate SHA-256 digest`, which may incorrectly HOLD on valid newer per-scheme public output. This is a *different* source-only inventory-format seam and not evidence of a device failure.

## NEW narrow method, no new service

`GPOS_KeyGen_AUSWEISE_Grandma_ReadOnly_One_Paste_2026-10-29.sh` — SHA256 `010b3ae4a934ff59e2fb275c30bbd14c6eef9eed9cd8790129771cbf694b05c0`, 2061 bytes, self-contained bash sub-shell. No file download, installs, keys, secrets, writes, network upload, or service deployment. Calls only already-installed Android/Termux `pm`, `aapt`, `apksigner`; queries exactly the six historical KeyGen package names. Displays public package identity, version code and `apksigner` cert digest report for GPOS review, deliberately does **not** assert verified stable signer identity. HOLDs if no package visible, denied path, unreadable APK, name/version mismatch, failed verifier, or unreadable cert report. Does not erase anything or attempt permanent key operation. Owner must not paste any private material.

**Offline preflight:** `bash -n` PASS. Seven isolated fake-tool scenarios PASS: older public report, modern scheme report, no package, denied package list, denied path, badging mismatch, failed signature. This is **mock only**, not physical device proof. Receipt: `GPOS_KeyGen_AUSWEISE_ReadOnly_Mock_Receipt_2026-10-29.json`.

## Actual next gate

**YOUR STAGE:** If ready, paste the complete card once in existing Grandma Termux; share only public output/screenshot, stop on any HOLD. No repeat native-signer test. An APK may not be readable to Termux; leave as HOLD rather than change permissions.

**MY STAGE after observed report:** Match actual public signer/package/version to protected factory evidence; decide whether an in-place update is possible or a distinct stable ID is necessary; prepare exactly one Owner-facing signer/custody decision before any permanent-identity creation. Do not invent installed package state from the archives.

**GPOS opinion:** GREEN native synthetic signer proof and newly prepared read-only inventory; YELLOW actual installed state unknown; PURPLE custody/install/release gates. **Independent DM opinion:** YELLOW: secure update lineage is the next real risk, not signing algorithm; avoid v12/v13 optional build before this determination.

**BONE WATCH:** Candidate: public installed-app signing identity must be inventoried before choosing a permanent self-upgrade path; parser-format changes must never be mistaken for wrong-signature findings. Historical lessons; no new Bone/XP awarded.
