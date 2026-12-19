# GPOS Learning Runtime v0.3 — Checkpoint

**Build:** v0.3 Adapter release  
**Date:** 2026-09-28  
**Truth state:** CREATED -> TESTED -> PACKAGE-VERIFIED. Not yet Grandpa-installed or Windows real-device verified.

## Mission
Physically implement the GPOS intent that ordinary work can become learning evidence, without collapsing raw conversation into permanent doctrine.

## Delivered
- Additive SQLite schema v3.
- Observation Adapter for OWNER / ASSISTANT / SYSTEM / EXTERNAL inputs.
- Ordinary input kinds: chat, image, screenshot, audio, video, file, log, dataset, search result, order.
- Stable fingerprint deduplication.
- Auditable signal extraction with confidence + rule provenance.
- Signals: OWNER_INPUT, CONSTRAINT, CORRECTION, PREFERENCE_POSITIVE, PREFERENCE_NEGATIVE, CHOICE, OUTCOME_SUCCESS, OUTCOME_FAILURE, SAMPLE.
- Mission Snapshot.
- Mission Brief retrieval of interaction signals.
- JSON/JSONL transcript adapter.
- GUI Teach GPOS tab.
- CLI observation/transcript/signal/snapshot commands.
- v0.2 -> v0.3 non-destructive migration path.

## Hard boundary preserved
Observation != signal truth != lesson != approved knowledge.

The Adapter never writes lesson candidates and never changes Owner lesson state. Permanent/generalized learning remains downstream behind evidence/proof/current GPOS promotion rules.

## Proof
- 26/26 automated tests PASS with Python warnings treated as errors.
- Python compileall PASS.
- Actual v0.2-created database -> v0.3 migration smoke PASS; existing experience preserved and Adapter tables became usable.
- End-to-end playground-style transcript smoke PASS: 4 observations, 7 signals, constraint + choice + final success reconstructed.
- Mission Brief retrieved relevant interaction signals.
- Auto-lesson guard PASS: 0 lessons created by Adapter smoke.

## Crew receipt
- Dobby: additive packaging/migration hygiene.
- Gertruda: source text/ref/rule provenance and evidence retention.
- Bone Smuggler: blocked the "every sentence becomes a lesson" false-treasure design.
- Jerry: adversarial duplicate, attribution, wording, migration, and auto-promotion checks.
- Chef: kept v0.3 to two new tables and deterministic adapter logic; no vector DB/model server/daemon bloat.
- Reanimator lens: extended v0.2 rather than replacing working machinery.

## Remaining gates
- Grandpa installation: NOT DONE.
- Real Windows GUI/device proof: NOT DONE.
- Windows EXE build: NOT DONE.
- Direct ChatGPT/App integration: NOT DONE; v0.3 accepts explicitly supplied adapter/transcript input only.
- Generalized pattern miner / automatic lesson-candidate writer: deliberately NOT in v0.3.

## Intended Grandpa placement
Source/project: `C:\GPOS\Projects\GPOS_SYSTEM\EXPERIENCE_ENGINE\`

Verified test EXE, once actually built: `C:\GPOS\Executables\TEST\GPOS_Learning_Runtime.exe`

## Next bounded evolution
A future v0.4 can add a Pattern Miner that proposes candidate lessons from repeated signals, but only if it preserves source evidence, contradiction counts, project scope, minimum support, and Owner-controlled promotion.
