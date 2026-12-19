GPOS / WuenderKinder — Grandpa OFFLINE Drawing Studio v0.1
=========================================================

PURPOSE
  Run Lil Dali's EXISTING original procedural drawing engine locally.
  This package is a fixed, frozen replay of Art School Lessons 018–021.
  It is not an AI image generator, an installer, or a universal drawing app.

WHAT THIS DOES
  CHECK_BEFORE_DRAW.cmd  - verifies the original sources without drawing.
  RUN_WK_GRANDPA.cmd     - verifies sources, runs local Python drawing code,
                         verifies the real output, and keeps each successful
                         result in DRAWINGS\RUN_001, RUN_002, etc.
  New runs do not overwrite older runs.

REQUIREMENTS ON GRANDPA
  Windows, Python 3.10 or later, Pillow and NumPy already available locally.
  No network, ChatGPT, cloud image generation, account or API key required.
  NO software is installed or downloaded by the CMD scripts.
  If dependencies are missing or integrity checks fail: HOLD / STOP.

LOCAL USE — ONLY IF/WHEN OWNER CHOOSES
  1. Extract this package into a normal folder on Grandpa.
  2. Double-click CHECK_BEFORE_DRAW.cmd.
  3. If GREEN, double-click RUN_WK_GRANDPA.cmd.
  4. Open DRAWINGS\RUN_###\WK_Lesson_021_Orange_Glider_Study.png.
  5. For evidence, check DRAWINGS\RUN_###\GPOS_OFFLINE_RUN_RECEIPT.json.

SAFETY / SCOPE
  No RDC or remote access. No automatic startup. No Android use.
  The current approved source/seed is FIXED (20261121); new Art School lessons
  require separately qualified source and a new work order.
  The Python process blocks conventional socket creation during the draw, but
  this is not a hardened OS security sandbox and cannot control ChatGPT's
  separate image-generation tool.
  DO NOT replace protected GPOS source or grant installer/release authority.

EVIDENCE
  Local sandbox Linux replay: two verified runs, output hashes match.
  Isolated negative QA: 23/23 local checks. Windows CMD field test NOT DONE.
  Source hashes: OFFLINE_SOURCE_MANIFEST.json.
  Local tests: tests\offline_test_receipt.json.

WHOSE TURN
  GPOS packaging is complete. Owner action is only needed if Owner wants the
  first actual Windows field test. No remote deployment is authorized.
