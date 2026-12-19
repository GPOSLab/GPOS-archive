# GPOS Evidence Fairy — Truthglass Wand Grandpa Field A01
**Date:** 2026-10-29 (Toronto). **Class:** Unsigned portable Windows x64 field-test candidate; no installed application, no product release.

## Owner goal
Continue Grandpa 2.0 D: space accounting, trial existing Evidence Fairy on live Windows without RDC or modifying protected D:.

## Actual offline qualification completed
- Original provenance: `/GPOS/Tool Room/GPOS Fairies/GPOS_Fairy_Plumbing_LAB06_2026-10-24_EVIDENCE.zip` SHA256 `c375f883d5d698eebb49be98131471ac490a264a9b1f73153b5fbdd224ada0c9`.
- Verified all 12 `app/` source/config items in original ZIP match the current Go cross-compile working copy byte-for-byte (no worker source change).
- Added independent, disposable *test-only* `truthglass_grandpa_field_a01_test.go`, rather than patching the worker or rebuilding Fairies Dwelling.
- Offline Go suite PASS; Go vet PASS. New two offline tests PASS (same-size changed content; tamper/missing, adapter→actual authenticated original worker→receipt, false hash refusal).
- Cross-compiled Windows amd64 PE executable using Go 1.23.2 with CGO=0. Not executed on Windows; no actual Grandpa runtime claim.
- Python static safety audit and SHA receipt PASS. No remote tool, installation, changes to D:, registry, ownership, user profiles or BitLocker.

## Real native Windows field procedure — Owner action required
1. Unzip onto C:, not D:. Run only `RUN_TRUTHGLASS_GRANDPA_READ_ONLY.cmd` (ordinary user, no automatic elevation).
2. EXE opens read-only and SHA256-streams two *exact* already identified installer image paths:
   - `D:\ESD\Windows\sources\install.esd`
   - `D:\$Windows.~WS\Sources\Windows\sources\install.esd`
3. Invokes built-in `dism.exe /Get-WimInfo` on second image to enumerate editions; DISM may log to default C: Windows logs.
4. Builds a **small** JSON metadata report in *temporary C:* location and calls original LAB06 Evidence Fairy worker `/api/job` via short-lived authenticated **localhost** testing server; refuses wrong SHA with no forged success receipt.
5. Emits a **new, exclusive-create** JSON including the **actual original Evidence Fairy worker receipt** under C: user's `Downloads`, e.g. `GPOS_Truthglass_Grandpa_FIELD_A01_YYYYMMDD_HHMMSS.json`. No output is written to D:.
6. User returns receipt or error screenshot. Until then, native test **HOLD**; no deletion permission.

## Limitations and guards
- The *existing Evidence Fairy worker* only handles files ≤ 2 MiB. The separate new streaming adapter reads the ~4-GiB images; the worker itself attests the small observed metadata record. Claim neither that the original worker scanned giant images nor that the wand is now installed.
- The two ESD images had the same 4,160,744,150-byte length and different hashes in 2026-10-29 CMD screenshots; expected prefix/full-hash comparison is only a **change-detection observation**, not proof of safe deletion.
- A Windows security or unsigned binary warning is **HOLD**, not a reason to disable antivirus or bypass SmartScreen.
- A missing file, unavailable C: Downloads, redirected D: user home/temp, or a DISM edition read error produces HOLD/PARTIAL rather than a false PASS.
- Windows binary is not signed. Do not distribute/relabel as a production Fairy release.
- Jenny old profile remains unresolved and parked; D: clean-up continues under Owner HOLD. No RDC whatsoever.

## Two opinions
GPOS 🟡 YELLOW: production source preserved, disposable offline preflight PASS, field proof awaiting execution. DM 🟢 GREEN for scoped proof, 🟣 HOLD for install/delete/release.

## Specialists / Marusya
- Ray, Gertruda: exact LAB06 source and source-byte provenance.
- Jenny: test-only field adapter boundary and source-vs-worker delineation.
- Evidence Fairy: actual worker exercised in offline bridge test; native field execution pending.
- Donkey/Farnsworth method: original suite + new positive/negative tests and independent Python structural checks.
- Jerry: no 4GiB large-file capability inflation, no command spaghetti, no system deletion.
- Marusya: this additive receipt in existing Donkeys Laboratory is a candidate; does not supersede LAB06 or the Fairy Family CURRENT.

## 🦴 Bone Watch / Mining Findings
Candidate: a bounded bridge can preserve a memory-limited original worker while a separate streaming adapter processes large artifacts and submits a small, independently attributable receipt. Offline seam PASS; native proof HOLD. No new Bone ID/XP.
