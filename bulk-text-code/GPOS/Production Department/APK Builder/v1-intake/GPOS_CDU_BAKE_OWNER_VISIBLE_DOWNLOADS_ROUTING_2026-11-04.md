# GPOS — CDU Media Player: Owner-visible installer delivery routing

**Date:** 2026-11-04 America/Toronto
**Job:** Existing CDU Media Player Android / Universal APK Builder / Lil Baker. Owner instruction: keep all GPOS downloads and installation-file handoffs accessible under GPOS on Grandma; do not scatter installers into personal Android directories.

## CURRENT authoritative storage reuse
- Existing VERIFIED phone folder: `Internal storage/GPOS/Downloads/` = `$HOME/storage/shared/GPOS/Downloads/` on Grandma. It was physically created and verified Oct 2–3, 2026; normal installer staging was routed here by Supervisor v4 as of Oct 3. Reuse this folder; **do not create a duplicate**.
- Existing canonical test APK classification: `Internal storage/GPOS/APKs/TEST/<ProjectName>/`.
- Qualified release: `Internal storage/GPOS/APKs/RELEASED/<ProjectName>/` after proper separate release gates.
- Retained older APK: `Internal storage/GPOS/APKs/ARCHIVE/<ProjectName>/`.
- `Internal storage/GPOS/APKs/INSTALLED/<ProjectName>/` was separately proposed October 30 as a saved installer-copy shelf; **physical creation NOT proven**. Do not conflate the directory with Android's actual installed application or treat it as a launcher.
- Android standard `Download/` is not the GPOS home. Avoid it, except a strictly necessary temporary Android picker handoff; clean that exact temporary copy only after a verified handoff under existing rules.

## Bound to this specific CDU bake
1. Keep original `com.gpos.mediaplayer` code16, private source, signer and last-known-good APK untouched.
2. If a new candidate passes real native build and package/version/certificate checks, classify it as a TEST candidate (not RELEASED) and copy byte-for-byte to a collision-safe exact filename under `Internal storage/GPOS/APKs/TEST/CDUMediaPlayer/` **as a proposed project-specific child path**; create only this missing child if needed with bounded non-destructive folder tooling.
3. If Android requires a visible installer handoff, place a checksum-verified copy under the **already existing** `Internal storage/GPOS/Downloads/`, never claim installation merely from a copied APK. Do not overwrite existing files or move the only known-good copy.
4. Preserve exact source and destination hashes, size, version, signing identity and a human-readable filename; provide the Owner with the one visible path. No auto-install and no release promotion.
5. Don't create any phone folder or move an APK from this chat until an authorized and qualified phone action path exists. At writing, this is a recorded delivery requirement; no new phone action occurred.

**JERRY:** avoid duplicate directories, duplicate APK handoffs, confusing TEST with INSTALLED, and Owner navigation burden.
**MARUSYA:** additive handoff to existing Bakery job, not new doctrine. Existing canonical source: `GPOS_GRANDMA_PHONE_FOLDER_HIERARCHY_CURRENT.md` updated Oct 3, and `GPOS_Grandma_APK_Installed_Copies_Owner_Direction_2026-10-30.md`.
**HERMES / BONE WATCH:** existing reusable lesson: recover current physical folder provenance *before proposing mkdir/new delivery mechanics*. Candidate for dedupe, no new Bone or XP.

**STATE:** ROUTING REQUIREMENT RECORDED / EXISTING DOWNLOADS FOLDER HISTORICALLY VERIFIED / NO NEW CDU APK COMPILED / NO ON-PHONE FILE OPERATIONS PERFORMED.
