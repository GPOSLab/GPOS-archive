# GPOS — Marusya verified checkpoint | Data Steward RECOVERY01
**Date:** Saturday 2026-11-21, Toronto · **Workstream:** Existing Data Steward service operator application, Windows-first. **Existing GPOS factory/TOOL006**, not a new department, original-source claim, release, or authority change.

## Owner intent
Finish useful engineering and downloadable practice data this weekend, apply 7%GR Core v0.3 and preserve source across chats. Discuss Windows vs Android. Do not touch protected C LIGHT Win32/GDI/Barrymore design, original RC04/P02 (if later recovered), app signing, installation, cloud or release.

## KEEP / NOT SUPERSEDED
- Original RC04 and P02 were historically reported, but their exact source **remains absent** in accessible storage. RC04 755/755 data cells, 750/750 numeric type checks and P02 DS-01–11 11/11, 21 workbook comparisons **are historical reports, not tests rerun here**.
- Reported historical P02 original source ZIP SHA-256 `b6e4542cb1d73af4bd926dd67f8feafb5bebf8ab4309802f146104dc4c2b1b68` is preserved as a retrieval fingerprint, **not the new source's SHA**.
- C LIGHT original design and Barrymore REV01 lettering remain OWNER HOLD / no integration.

## NEW ACTUAL WORK — RECOVERY01 IS A NEW BRANCH
- Created source in Go 1.23.2 (standard library only), a real Windows AMD64 PE console executable, Windows launcher and 12 practice files, including 10 unchanged synthetic CSVs from the Nov19 bundle and 2 new `.xlsx` examples.
- New engine supports CSV/XLSX read-only audits, CSV clean-copy export (CSV→CSV and XLSX→CSV), separate JSON report with hashes/issues, explicit optional whitespace trim, exact numeric text preservation, duplicate-ID suggestions (never auto-dedupe), formula-text escape in exported CSV, fail-closed ambiguous schema and XLSX formula handling. No GUI/cloud/external runtime.
- Real bug found in fresh code: CSV writer's CRLF mode changed line-break values inside quoted text. Repaired, introduced negative/fidelity tests; quoted CRLF input export is refused rather than silently normalized.

## Actual source-level evidence
- `go vet ./...`: PASS on Linux host.
- `go test -race ./...`: PASS 18 Go tests on Linux; no independent external QA actor.
- 10/10 original-byte synthetic CSV audits PASS; 9/9 valid CSV exports compared cell-by-cell to input; one duplicate-header export intentionally refused with no output. 2/2 actual XLSX audits, one clean workbook exported to CSV, one formula workbook refused without output.
- Windows x64 EXE cross-built by `GOOS=windows GOARCH=amd64 CGO_ENABLED=0 go build` on Linux Go 1.23.2. Exact Windows EXE SHA-256 `5da766d896c0be524004b7fb88034e46a67f888b57e3e51413704dd09e68f870`. **Actual Windows/Grandpa run NOT EXECUTED/OBSERVED.** No GUI test, signing or install.

## VERIFIED PERSISTENT LIBRARY CUSTODY (not chat-only)
All five items were uploaded to the existing `/GPOS/Tool Room/TOOL-006 Mission Control/` Library home and independently materialized/read back; each uploaded byte stream's SHA-256 matches the original on 2026-11-21:
- `GPOS_DataSteward_RECOVERY01_Source_2026-11-21.zip` — `be54059f2a349d446761fc85c19960f669e06ffd72d8b4e21ea13a94f2e33da9`
- `GPOS_DataSteward_RECOVERY01_Practice_Files_2026-11-21.zip` — `e2172453d6c8dd70a2df9df72bace161e5e7832bd958f260d83a4c9b8b3da097`
- `GPOS_DataSteward_RECOVERY01_Windows_Trial_Kit_2026-11-21.zip` — `f0a8320cc0852954a7e1d154ac23b5e24ba2e723f69027927d17589cda262018`
- `GPOS_DataSteward_RECOVERY01_ALL_IN_ONE_2026-11-21.zip` — `4179a6ff709c02295960c5d500558561bab62acf7fffc7219a3153ca89ff7631`
- `GPOS_DataSteward_RECOVERY01_Build_Receipt_2026-11-21.json` — `83276560d67b2871821e212418f0d1b02556db416d7557e1d04c8e1f97b32bec`

The source ZIP includes source, tests, README and stage gates. The all-in-one ZIP wraps source/practice/Windows kit. These are saved *persistent copies*, not just chat download links. Existing canonical Data Steward CURRENT was not silently overwritten or superseded. The target Library storage home is accessible from future ChatGPT sessions with proper permissions; retrieval is not a native automatic listener.

## GPOS/7%GR status
- 🟢 GREEN: candidate is reproducible source/CLI engineering under tested Linux scope; persistent custody verified.
- 🟡 YELLOW: native Windows smoke remains to be run on an actual Windows x64 host. Proving Windows practice on Grandpa is the next material test.
- 🟠 ORANGE: missing original RC04/P02 prevents equivalence claims; XLSX→XLSX cleaning and full customer contract remain incomplete.
- 🟣 PURPLE: protected C LIGHT design/UI integration, signing, installation and release remain Owner gated.

## The single next action
Owner takes the `GPOS_DataSteward_RECOVERY01_Windows_Trial_Kit_2026-11-21.zip` onto their chosen Windows x64 host, extracts into an isolated folder, double-clicks `START_HERE_WINDOWS.cmd` for a **synthetic practice-only** file and returns the observable output or error. No need to install Go or Python. Keep installer/cloud and C LIGHT untouched. If source is needed in a new chat, retrieve by exact saved Library filename + hash, not by asking Owner to re-upload.

## Applied methods (no autonomous characters claimed)
- Mission Control/TOOL006 BUILD: source-first bounded technical-only stage, actual Go code, native-target cross-build and packaging.
- Jenny: portability boundary and consumer adapter separated. Jerry: double-click Windows launcher, source vs EXE custody, newline/wording seams. Dobby: source/LKG protected, SHA-pinned files, no overwrite. Gertruda/Ray: RC04/P02 distinct from new RECOVERY01. Marusya: persistent artifact location and evidence. AntiSKID/Farnsworth method: local PASS not Windows field; negative case shows real refusal. Bone party: reusable candidate below. No independent agent/worker false FIRED.

## 🦴 BONE WATCH / MINING FINDINGS
Candidate finding: CSV serialization can silently change embedded newline values even when a CSV parser comparison looks equivalent; independent raw-value/byte-sequence inspection and source-custody readback should be part of reversible data-export acceptance. Appraisal/dedupe pending; **no Bone or XP awarded**.
