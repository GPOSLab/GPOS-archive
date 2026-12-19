# GPOS — Audio Core: BPM Counter / Music Lab crosslink
Date: 2026-12-07. Status: YELLOW candidate cross-project reuse; no build, integration or release authorized or performed.

## Provenance and existing work
Owner naturally identified the overlap between Music Lab audio perception and the future BPM Counter in the Music Lab conversation on 2026-12-07. Recovered September 4, 14 and 27 discussion of BPM Counter and shared Audio Core via personal context; exact underlying records not re-inspected in this step. Recovery leads: GPOS_BPM_CONTROLLED_DRUM_TEST_MATRIX_CURRENT.md; GPOS_BPM_FIELD_BATCH_01_RECEIPT.md; GPOS_BONE_MINING_BATCH_2026-09-29_MEDIA_PLAYER.md; GPOS_Music_Lab_Audio_Perception_Candidate_2026-12-07.md. Prior discussions are not new implementation proof.

## KEEP
BPM Counter is a musician-first rehearsal-room tool, using speaker/room/phone-microphone acoustic path, not merely file BPM. Prefer still listening over a confident wrong number. Preserve fixed and changing tempo, rolling windows, half/double-time ambiguity, competing pulse layers, confidence, lock/unlock/relock; use only filters/estimators that demonstrably improve results. Existing nine concert recordings and controlled drum/metronome tests are recovery leads; Kuku.m4a hostile-acoustic negative control is a lead, not re-tested. Music Lab and CDU Media Player retain distinct responsibilities. Do not replace projects or create a duplicate Audio Core.

## Candidate shared boundary
Common reusable signal-analysis core: PCM input contract, time windows, filtering, spectral features, transients/onsets, rhythmic periodicity, candidate tempo and confidence, timestamped observations. BPM Counter owns microphone streaming/acoustic robustness and display state; Music Lab owns offline structure, harmony/timbre and arrangement interpretation; DM consumes evidence reports without claiming human listening. Optional media/file handling reuse subject to exact current contracts. Separate synthesis/mixing from analysis. Offline clean signals cannot qualify rehearsal-room microphone performance.

## Candidate reciprocal test method
Music Lab can generate original known-tempo audio with controlled changes, misleading subdivisions and layered rhythms as deterministic fixtures for BPM Counter; replay via speaker/room/microphone for distinct field qualification. Reuse prior controlled drum recordings rather than replacing them. BPM results can inform Music Lab arrangement grids. Synthetic fixtures alone cannot establish real-world accuracy.

## Next / gate
Recover exact existing Audio Core and BPM sources and evidence before any implementation; compare available components and gaps; keep project-specific acceptance separate. No implementation, integration, installation or release in this step. No new Bone ID or XP; candidate pending deduplication against prior shared Audio Core finding. Owner has not requested a build.
