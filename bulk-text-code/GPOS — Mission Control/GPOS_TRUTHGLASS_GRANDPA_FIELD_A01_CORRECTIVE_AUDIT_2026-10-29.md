# GPOS — Truthglass Grandpa Field A01 / Corrective Evidence Audit

**Date:** 2026-10-29, Toronto local (field report UTC 2026-10-30T00:18:17Z).  
**Evidence sources:** Owner's real Grandpa Windows field screenshot; original previous `certutil` screenshot; `GPOS_Truthglass_Grandpa_FIELD_A01_20261029_201843.json`; original preserved `GPOS_Truthglass_Grandpa_Field_A01_2026-10-29.zip` (SOURCE_REVIEW/truthglass_grandpa_field_a01_test.go).  
**Scope:** Read-only audit of existing evidence; NO Windows rerun, NO source patch, NO D: changes, NO RDC.

## Independent check result
- Native Windows execution: **PASS as shown by Owner's CMD screenshot** (test `TestTruthglassGrandpaFieldA01` PASS; end marker PASS; ~25.64 s).
- Two real Windows installation images inspected; metadata and SHA256 returned. Both sizes **4,160,744,150 bytes**, with distinct full SHA256s.
- Installer A `D:\ESD\Windows\sources\install.esd`: SHA256 `37b110dcc9c82a34cfe6a268b08609cce590b18e42bf3e9ebea803d7a627fc6f`.
- Installer B `D:\$Windows.~WS\Sources\Windows\sources\install.esd`: SHA256 `acde76f3274ecaf0f0b773075ff40795c9190e264ec40970c9e811a4bff6caaf`.
- Full A and B hashes visually match the Owner's older `certutil` screenshot; B also matches the test's pinned reference. Both images list seven Windows 10 edition names, including Pro. Similar content is NOT byte-identical.
- Evidence Fairy JSON receipt: job `TRUTHGLASS-GRANDPA-FIELD-A01`; tool `sha256`, worker `evidence`, supervisor `QA`, small input 848 bytes, fingerprint `d054928f4657959d46862f58d09c3edcf268f41d12fb93da71fcd92f5746a78c`. Report repeats this fingerprint exactly. Wrong-hash rejection is reported `true` by the executable; negative-case implementation was not independently re-run on Grandpa by this audit.
- Independent local cross-consistency check of fields, hashes, fixture string, receipt matching, wrong-hash flag and status: **9/9 PASS**. Not an independent re-hash of the 4-GiB images (cannot access Grandpa D: from here).

## Defect — source fixture false negative
Packaged Go source contains `observedAPrefix = "37b11ddcc9c8"` (line 30). The actual previous screenshot and newly reported A hash begin `37b110dcc9c8`. The fixture transcribed `d` in place of `0`, resulting in `installer_a.matches_prior_hash_or_prefix=false`, subsequently forcing overall `PARTIAL_REQUIRES_REVIEW` via the combined conditional (lines 128, 169). This is a **test reference typo**, not evidence of installer modification. The original Windows test technically PASSed as a Go test because its assertions allow this conservative partial status; do NOT re-label the original machine-generated report as PASS_LOCAL_FIELD. Record both original observed status and corrected independent appraisal.

## Correct qualification
- **GREEN** native Windows bounded read-only inspector executed, worker processed small metadata record, existing hash-check route produced an evidence receipt. **GREEN** A/B fingerprints match earlier screenshots under manual independent comparison.
- **RED** inaccurate hard-coded prior-hash fixture; correct only in a separately versioned candidate, test new fixture and do not alter original source or historical receipts.
- **YELLOW** overall storage conclusion: edition lists same but image contents differ; version/build/need for Windows recovery not yet established.
- **PURPLE / HOLD** no permission to delete `D:\ESD`, `D:\$Windows.~WS`, old Windows, Jenny's folders, game folders or BitLocker/EFI/recovery data; no release of Fairy Dwelling, autonomous runtime or blanket wand features.
- **XP** historical Oct 24 LAB06 +1 Evidence Fairy receipt retained; new XP/level not assigned by this inspection. Assess single field job against existing RPG rule and existing receipt system if applicable.

## Next natural step
One read-only Grandpa command to learn Windows 10 Pro image A build metadata: `dism /Get-WimInfo /WimFile:"D:\ESD\Windows\sources\install.esd" /Index:6`. Afterwards compare B Pro index 6. Do not run either if user chooses to pause.

## Dobby / Gertruda / Bone Smuggler — mining candidate
Pinned expected hashes must be **independently derived from immutable raw evidence or exact machine output** before being used as automatic gates. A one-character transcription defect must not conceal a proven correct field image fingerprint. Dedupe before Bone promotion; no invented Bone ID.

## Marusya checkpoint
Corrective audit is additive to original A01 pack and original user receipt; older reports are NOT silently rewritten. Real Grandpa screenshot and actual JSON are distinct from platform-sandbox lab evidence. User-supplied field evidence is the sole basis for native Windows claims. Owner HOLDS and RDC prohibition unchanged.
