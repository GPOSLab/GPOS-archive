# GPOS DONKEY LAB — FAIRIES DWELLING WINDOWS v0.2 RC1 — OFFLINE CHECK

**Date:** 2026-10-16  
**Scope:** Explicitly non-installing, non-RDC, sandbox-only test of the preserved existing Fairies Windows candidate and source package. No Grandpa access or live Windows test. This is a bounded Donkey result, not a release.

## Source + artifact identity
- Existing Library home: `/GPOS/Tool Room/GPOS Fairies/`.
- Windows v0.2 RC1 standalone PE EXE, **5,900,800 bytes**. SHA-256 **`d893d6ffa6599cb0ec8afc67011b438cd8a23849d6ac352b068b9a02e845af85`**, matches preserved `...ARTIFACT_HASHES.json`.
- Windows build candidate ZIP **2,498,987 bytes**, SHA-256 **`9bc702536cadde1cfe4d99ef54feb1c24420aa57c9119dc9ec3a7e7cab73700c`**, matches preserved manifest.
- Source+QA ZIP **32,971 bytes**, SHA-256 **`a7b3a480dbc2272286b383034f8fa7e1fcb9ac684080d4e52a7e29017262885d`**, matches preserved manifest.
- Both ZIPs passed full decompressed-entry CRC check (`ZipFile.testzip()` returned none).
- Standalone EXE **exactly equals** embedded `WINDOWS_CANDIDATE/GPOS Fairies v0.2 RC1.exe` from candidate ZIP, byte-for-byte.
- EXE starts with `MZ` and contains `PE\0\0` at declared PE header offset 128; proves PE structure only, not native Windows execution.

## Newly executed isolated test
- Protected source+QA ZIP extracted into disposable scratch directory only (original untouched).
- Environment: Linux amd64 / Go 1.23.2; `GOTOOLCHAIN=local GOPROXY=off GOSUMDB=off go test ./... -count=1` executed inside `app`.
- **RESULT: PASS**, output `ok   gposfairies 0.037s`.
- Existing October 10 factory report separately records earlier Go, Python, API and archive tests; this October 16 job did **not** re-run legacy Python tests, native Windows startup, browser acceptance, first real project export or Android build.

## Result
- 🟢 **PASS:** exact archival hashes, source ZIP integrity, Windows candidate ZIP integrity, standalone/embedded EXE identity, basic PE structure, isolated Go source tests.
- 🟡 **PARTIAL:** Source Fairy Go implementation exists and passes source tests, but no fresh live Windows user workflow.
- 🟣 **HOLD:** GUI launch, actual Windows execution, Owner machine acceptance, archive export on Grandpa, Android Dwelling existence and launch, platform interop.
- 🟠 **Existing factory seam:** previously obtained Windows offline PASS was not being routinely carried through Donkey evidence workflow; this record supplies an explicit Donkey receipt, not automatic future runner proof.

## Next handoff
Reenter existing Production Department/Donkey Lab when a qualified non-RDC native Windows test environment is available. Do not bypass Owner controls or install the candidate merely to fill a test cell. Source Fairy may be considered only within the specific proven slice and permissions. Keep independent QA/Spike final release gate unchanged.

## BONE WATCH
No new Bone or XP. Existing proof-layer honesty reinforced: archive integrity + Go tests != Windows GUI operation.
