# GPOS / WünderKinder — Grandpa Offline Studio v0.1 / CURRENT handoff

**Owner restriction:** No RDC, remote device inspection, remote command, deployment, or installation. The only use of Remote Desktop Commander in this task was an earlier *device-list status query* before the Owner said “no rdc.” No remote computer operations occurred. Do not call it again for this task.

**Objective:** An independently executable, code-only Grandma/Grandpa-independent original WünderKinder renderer entry point. This deliverable is a **Grandpa Windows CMD candidate**, not a field-installed application.

**Current achievement:** Python offline entry point in a portable folder, fixed to original Lessons 018–021 and approved source hashes. `RUN_WK_GRANDPA.cmd` and `CHECK_BEFORE_DRAW.cmd` use local Python and explicitly stop if runtime absent. No auto download/install. Expected successful draws live under `DRAWINGS/RUN_###`, never overwriting earlier runs.

**Test evidence:** Two real Linux Python process replays matched frozen source and eight authorized source PNG/SVG outputs, with 22/22 lesson QA nested, and 23/23 isolated offline-entry tests including tampered source, outside output path, unsupported seed, forbidden import, missing dependency/source, symlink, fake success and altered SVG. A CMD file was written but **not executed on Windows**. Not an OS sandbox; no ChatGPT automatic tool-selector interception. The `image_gen` capability is not included in the drawing program.

**Requirements:** Windows Python 3.10+, Pillow, NumPy already installed. The package does not install them or contact the network.

**Originals:** Source and original photo copied from mounted GPOS files; protected originals unchanged by copying. The packaged originals are pinned by SHA-256. New output lives under per-run directories. Do not confuse Lesson 021 frozen baseline with completion of requested Lesson 022 cockpit/upper-wing/tail refinement.

**Current stage:** 🟢 OFFLINE STUDIO SOURCE / LINUX QA LOCAL PASS; 🟡 Windows shell and actual Grandpa runtime UNTESTED; 🔴 Assistant-wide image tool selection still UNENFORCED; 🟣 real installation/deployment not authorized.

**WHOSE TURN:** GPOS finished preparing the offline candidate; Owner action only if/when they choose to field-test it locally. No RDC. On first actual Grandpa test, capture exact Python version, successful source preflight and a `GPOS_OFFLINE_RUN_RECEIPT.json` (or clear red/HOLD failure). Return result to existing GPOS Mission Control and Learning/Bone routes; no new authority.

**JERRY:** No repeated ZIPs to Grandma; only one portable Grandpa package, minimal interaction. **MARUSYA:** local handoff, no canonical repository sync claimed. **HERMES/BONE:** candidate: selection safety improves when drawing is a deterministic Python entry point without image-provider bindings, but cannot stop separate ChatGPT tool invocation. No minted Bones/XP.
