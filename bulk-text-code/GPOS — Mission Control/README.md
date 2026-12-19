# 🍺 GPOS Lil Plugin Creator — LAB02 / 2026-10-29

**Current classification:** Bounded offline tool, **source/package checks GREEN; Windows GUI field-launch HOLD; ChatGPT plugin installation HOLD**.

## What problem this repairs
The Owner should not have to hand-author `plugin.json`, manage skill file paths or repeat ZIP packaging every time GPOS tries a small read-only plugin. This **adds a user-facing recipe** to the already tested LAB01 package engine. It is not another GPOS department, a general agent builder or a second production factory.

## Windows quick start

1. Unzip the complete LAB02 archive to a normal folder, e.g. `Documents\GPOS Lil Plugin Creator`.
2. **Double-click `START_LIL_PLUGIN_CREATOR.cmd`**. It finds an existing Python 3.10+ installation (`py -3` or `python`) with Tkinter. No packages are installed by the launcher.
3. Fill in the simple form: plugin name, purpose, when to use, workflow, boundaries, and up to three example prompts. The default fields provide a starting template.
4. Click **Create Package**.
5. Click **Show output folder**. You will see a portable ZIP and `.receipt.json` SHA-256 receipt. The exact spec and skill source are preserved under `sources/<plugin-name>-<version>/`.
6. To create a revised plugin, choose a **new version**, e.g. `0.1.1`. Original ZIPs and sources are never overwritten.

If Python is not already on the computer, the `.cmd` reports that requirement and stops. The creator is *not* a standalone EXE. Tkinter is usually included in the normal Windows Python installation; Windows launch is not yet field-qualified on Grandpa.

### Reuse an existing skill

Use **Browse** to select an existing `SKILL.md` from an old GPOS plugin source. Its exact content is packaged **byte-for-byte**, with a new manifest containing the display text you supply. The workflow fields in the form are ignored in this mode. The original file remains unchanged.

### Without a GUI (optional)

```powershell
py -3 lil_plugin_creator.py --from-json demo_gear_scout_input.json
py -3 -m unittest discover -s tests -v
```

The sample `gpos-gear-scout-0.1.0` has **already been built** and is in `output/`. The same version will deliberately refuse to overwrite. Use another version in a duplicate input file if doing a new sample build.

## What this tool actually creates

A **skills-only** private plugin package with exactly:

```
plugin.json
skills/<skill-name>/SKILL.md
```

Plus separate source snapshots and an evidence receipt **outside** the plugin ZIP. It checks valid field types, constrained names/versions, required skill frontmatter, source size, absence of a few obvious secret patterns, ZIP structure, byte hashes, deterministic packaging, no-overwrite, and preservation of source.

**Not an AI model.** It does not infer a sophisticated new workflow from a vague idea. It produces clear templated instructions from what you enter, or faithfully packages an existing skill. It does **not** invoke Plugin Creator, the web, MCP services, KeyGen, a GPOS remote host or any external AI API.

**Not installed or published.** A portable ZIP is not evidence that ChatGPT has accepted, installed or invoked the plugin. Platform-side testing is a separate Owner-authorized gate. No real device, account plugin or external tool is modified.

## Proof and provenance

- Reused `mini_plugin_recipe.py` byte-identically from `GPOS_Plugin_Recipe_LAB01_2026-10-29` (original never changed).
- New code: `lil_plugin_creator.py` (Tkinter local UI + input normalizer + source snapshots).
- Demonstrated a new distinct plugin: **GPOS Gear Scout**, a read-only check of proposed component reuse; not an actual Gear Crate integration.
- Preserved imported Jerry skill byte-for-byte during an isolated test from the earlier LAB01 source.
- New LAB02 tests: 12 targeted cases; all pass in current Linux Python sandbox. The original LAB01 was separately tested earlier (16/16); **not retested as part of this new receipt**.
- See `LAB02_RECEIPT.json` for exact hashes and test scope.

## Hard boundaries

No Plugin Creator app used. No GPOS original files changed. No external network, keys, authentication, cloud service, installed plugin, GPOS Production Cycle mutation, user device action or general factory integration. This creator does not read arbitrary GPOS records or claim global continuity.

## Owner approval / next natural gate

On Grandpa, use existing Python if available and attempt **one** GUI launch. Then create a disposable private test plugin and check the resulting ZIP. If Windows launch fails, collect the exact error and repair only that seam. A live ChatGPT private plugin installation is a separate gate; retain all production/release restrictions.

## BONE WATCH / MINING FINDINGS

Candidate reusable method: **form → saved source snapshot → validated portable package → SHA-256 receipt**, reusing the established LAB01 packing engine. Do not award a new Bone or XP or call this a globally deployed Factory integration.
