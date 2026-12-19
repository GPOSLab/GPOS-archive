# GPOS LEARNING RUNTIME v0.2 — CHECKPOINT

**Truth state:** CREATED + TESTED in the build environment. Not yet installed or real-device verified on Grandpa.

## Added in v0.2
- Raw event inbox and auditable JSON/JSONL ingestion.
- Explicit project name and PROJECT / GPOS / BOTH learning target.
- Open outcome queue and later outcome resolution.
- Lesson evidence automatically changes when an unresolved outcome is closed.
- Mission Brief retrieval: approved lessons, candidate warnings, similar experiences, route statistics.
- Non-destructive v0.1 -> v0.2 SQLite migration.
- GUI tabs for Mission Brief, Outcome Queue and Event Inbox.
- CLI commands: `brief`, `pending`, `resolve`, `ingest`, `events`.

## Proof
- 12 automated tests pass.
- Test run treats `ResourceWarning` as an error.
- Legacy v0.1 migration test passes.
- Event success + event validation-error audit tests pass.
- Outcome resolution recomputes lesson evidence.
- Owner auto-promotion remains prohibited.

## Current boundary
v0.2 does not scrape ChatGPT automatically, run a background monitor, install dependencies, mutate GPOS doctrine, or make consequential decisions. It accepts structured learning events through explicit GUI/CLI/API use.

## Intended Grandpa placement
Source/runtime: `C:\GPOS\Projects\GPOS_SYSTEM\EXPERIENCE_ENGINE\`
Verified Windows executable copy, when later built/tested: `C:\GPOS\Executables\TEST\GPOS_Learning_Runtime.exe`

## Next meaningful step
An authorized adapter can turn real GPOS work receipts (chat/project/tool outputs) into the v0.2 event contract. That is the bridge from manual structured capture to routine experience capture; it should reuse this runtime rather than create another brain.
