# GPOS Reminder TEST02 — Lesson 01 / calculate once, reuse many times
2026-11-26 Toronto. Owner requested retro lessons one by one on Reminder. Isolated source transfer, no bake/install; not a new factory.

CURRENT: TEST01 screenshot at 15:11 on S9 shows calendar and Hallo 15:16; actual launch/display accepted, alarms/data persistence/UPDATE not yet field qualified. Preserve installed baseline and TEST signer. Cloud/animation parked.

Source: previous `GPOS_Retro_Games_Engineering_Expedition_Toy_Story_2026-11-26.md`, `GPOS_WK038_Marusya_2026-11-26.md`, `GPOS_Reminder_TEST02_Retro_Transfer_Lab_2026-11-26.md` (last inspected actual local text). Parent R02 SHA256 6f1769c17fb9bbc948c82f746fed6a6953b81d9d30bb69eeddf4d791f3dc34d2. Exact parent checksums pass. Lesson 1 applies precomputation/reuse principle, not an independently replicated game algorithm. No game assets.

Actual integration: paper.png exact 60x128 crop of original 72x128 tile, verified pixel equality; MainActivity decodes once onCreate; new NotebookPaper drawables share bitmap, one ruled root and a material-only opaque calendar container; calendar still uses original cell geometry/borders. Calendar grid background now masks root ruling within grid; risk of subtle material phase seam at container boundary, Android appearance pending. Existing margin/holes, header/footer ruling, Jerry, slogan, launcher, navigation and functions unchanged. Three original payload members changed plus regenerated source checksum manifest; original R02 unchanged. No new engine.

Actual checks: 4767 planner + 22 scheduler JVM assertions, 25 desktop SQLite checks, 11 Java syntax parses, four original UI Forge reference profiles, source hashes, exact crop, restricted member delta and static draw routing passed. Reference profiles test original geometry, not new layout. No Android compile, rendering, performance or battery evidence. Decoded nominal RGBA tile bytes 36864 -> 30720; allocation frequency from code structure, not measurement.

Artifact: GPOS_Reminder_TEST02_Lesson01_SOURCE_ONLY.zip, SHA256 7b3b968ca37f3912cacb06c86ade93a036e0b3c44266784efb4b43a9772c485a. Source-only archive; old manifest and permanent candidate script retained as historical provenance, not execute. Final TEST02 recipe must preserve same installed TEST package + actual TEST cert pin, versionCode > 7, no uninstall or overwrite; native update test after Owner gate.

NEXT: Lesson 02 candidate material blending (Jerry, slogan and basket) using existing artwork and Art Pipe/Material Factory, no animation or redesign; then separate palette/launcher study WK038 with actual transfer and scale checks. Bounded cache investigation only after inspect real workload; no arbitrary quota. Await next step; bundle approved lesson candidates into one TEST02 bake to avoid unnecessary installations unless Owner selects intermediate field trial.

GPOS/DM GREEN isolated lesson source and replay, YELLOW native appearance/measurement, PURPLE bake/install/cloud/animation. Marusya additive custody. Bone candidate static material reuse plus separate dynamic ruling, not awarded. Roles are methods applied, no autonomous agents claimed.
