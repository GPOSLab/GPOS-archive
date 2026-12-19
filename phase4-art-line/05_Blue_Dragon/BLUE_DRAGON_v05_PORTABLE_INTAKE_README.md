# GPOS Blue Dragon v0.5 — Original Source Portable Intake

**Scope:** guarded import of *existing* Blue Dragon v0.5 95%-qualified source. This script DOES NOT recreate or install Blue Dragon or claim to have run the original editor. It runs offline using Python standard library, and its code is suitable for Termux Python (device run not yet tested).

**Current result:** Original code **not recovered**. A live remote-desktop check found Grandpa offline; searches of conversation/runtime files, connected Library, GitHub and Dropbox did not locate all original Blue Dragon source. Do not infer the original is missing globally.

This procedure is an adaptation of existing TOOL006 work-order/interlock and Reanimator source verification. No new Icon Maker, dispatcher, material system or production signoff is being created.

## How to use (only when existing source or backup is available)

```
python blue_dragon_intake.py --source /path/to/v0.5/src
python blue_dragon_intake.py --source /path/to/v0.5/src --intake --dest ~/GPOS/ToolRoom/BlueDragon_v0.5_original
```

Or pass a ZIP **you already possess** containing the original `src`; the procedure never requires downloading a zip from ChatGPT or GitHub. Does not overwrite existing destinations.

If exact files don't match known v0.5/95% hashes, the tool refuses to stage source. It does not downgrade to earlier revisions or call a source directory an executable app.

`python blue_dragon_intake.py --selftest` exercises synthetic good and bad source, safe and malicious ZIP, and overwrite protection; it **does not** validate the original engine.

## Provenance requirements

Source pins from `ICON_MAKER_CURRENT_2026-10-01.md`, version recorded 2026-10-03, for the nine recorded entrypoint and core files; original Electron runtime had previously passed 195/195 tests. These nine filenames do not necessarily form the **complete** dependency closure; a staged subset will require a dependency audit, actual JS runtime and Android 9 test before production-use qualification.

Once the full original source becomes available, separate Electron-dependent `main.js` and `preload.js` from reusable `renderer`, `composition`, `family-system`, `cha-handoff`, `concept-icons`, and `production-export`. Preserve original code and GPOS UFA ports. Port the **reuseable parts** to a local browser UI under Grandma/Termux. Do not try to run an Electron desktop app directly on Android 9.

Material Factory's existing Gecko and Chameleon source is already available separately in GPOS. Their validated current existence does not imply Blue Dragon runs.

**Delivery:** Do not request the Owner download from the ChatGPT Android app as a required step; the user reports those downloads do not work. Art remains an unapproved concept until the original Blue Dragon code is really executed and human vision accepts the work.
