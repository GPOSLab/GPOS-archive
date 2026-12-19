# GPOS Download Manager — LAB02 FIX02 output collision repair

**31 October 2026 (Toronto) — source/field-kit-only release gate**

## Actual Grandpa evidence
Owner screenshot of Notepad `FIELD_GATE_LAB02_FIX01_RESULT.txt`:
`HOLD: LAB02 FIX01 build output already exists. No overwrites.`
`HOLD: build failed or unmet precondition; no claims of runtime success.`
This does NOT show a C# compile failure. FIX01's initial guard intentionally refused a preexisting `dist/LAB02_FIX01`. The protected content of that directory is unknown; it was not accessed or deleted.

## Delta: FIX01 → FIX02
Only Windows launcher/field builder and documents/test harness changed. **13/13 C# source/test files byte-identical** to the preserved FIX01 manifest. No widened DownloadCore public interface or weakening of legacy test assertions.

- `RUN_ONCE_WINDOWS_QUALIFY.cmd`: creates a new `FIELD_RUNS_FIX02/R<digits>_<digits>/` per click; checks up to eight random-name collisions, refuses overwrite and aborts on failure, no automatic rerun. Writes report to that run directory and opens it in Notepad.
- `BUILD_WINDOWS_README_FIRST.cmd`: accepts only launcher-generated numeric run-ID, creates `build/` only when absent, preserves original .NET compile plan and localhost test invocation.
- Existing `dist/LAB02_FIX01` is never used and must not be deleted merely to make this run work. No source mutations, build cleanup or admin requests.
- New `qa/test_fix02_scripts.py` uses the **bundled** prior FIX01 hash manifest rather than a nonportable `/mnt/data` path.

## Proof and command results
- **13/13 self-contained Python static/contract checks PASS.** Confirms numeric run ID, bounded collisions, unique immutable report/build directories, retained regression compiler boundary, no destructive commands, localhost-only execution target, prior source bytes exact.
- ZIP integrity and 37-file internal SHA-256 manifest verified; source untouched.
- **FIX02 native Windows CMD, C# compilation, runtime localhost transfer, second consumer, GUI and USB tests: NOT RUN here.** Next actual run may reveal unrelated compiler/runtime faults.
- Production milestones: **0/8 certified portable v2.0**, because read-only original source evidence and a kit build are not a finished v2.0 release.

## Commands / specialist methods
FOG OF WAR separated preexisting build-output state from missing source evidence; PANDORA protected prior folder; AUSWEISE identified the correct FIX01 script and exact refusal; FLYPAPER/Jerry found manual-cleanup friction; Jenny/Mario corrected only output path integration; Dobby compared 13 sources; Donkey exercised static contract checks. Fairies and live native GPOS worker dispatcher NOT FIRED; no automated action on Grandpa.

## Marusya
KEEP original RAR, LAB01/LAB02/FIX01, old failed field report and preexisting output. NEW immutable FIX02 test candidate and report. SUPERSEDED only earlier **field test invocation recommendation**, not canonical GPOS Download Manager source or production authority. HOLD release, filesystem deletions, unapproved transport. NEXT: Owner extracts FIX02 ZIP to separate folder and runs `RUN_ONCE_WINDOWS_QUALIFY.cmd` once as normal user; returns latest Notepad report, no admin/security bypass. Reconcile failures without infinite re-testing.

## BONE WATCH
Reusable candidate: no-overwrite tests must support repeated diagnostic attempts through immutable unique run directories, without making Owners manually remove or rename prior test evidence. Dedupe/appraise with existing Jerry/Flypaper/production field-test hygiene; no new Bone, XP or authority granted.

**ZIP SHA-256:** `5a306a3aea4202e813382eb217d49e637fb617b68ee8454a8bdc726b5dfdead0`
