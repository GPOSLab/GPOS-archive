# GPOS — CDU Media Player Android | APK shelf + launcher icon acceptance

Date: 2026-11-04 (America/Toronto)
Classification: OWNER-APPROVED ADDITIVE DELIVERY REQUIREMENT in the EXISTING CDU Media Player / Universal APK Builder work order. Not a new factory, tool, release gate, or authorization to install.
Original job: CDU Media Player Android — protected code-16 original, separate candidate TEST; preserve original LKG and signer continuity.

## In My English
Owner requires BOTH (1) an easy-to-find saved APK installer in the existing GPOS folder structure, AND (2) a genuine Android app icon that can be tapped to launch the installed CDU Media Player. An APK file is an installer, not an app-launch icon. The Owner must not search hundreds of folders to find either.

## Existing canonical phone paths — reuse; do not invent new structure
- Visible GPOS root: `Internal storage/GPOS/` (Termux mirror `$HOME/storage/shared/GPOS/`).
- Incoming installer/handoff: `Internal storage/GPOS/Downloads/` — already physically verified on phone in 2026-10-03 historical receipt; do not place routine GPOS files in Android's personal Downloads root.
- Candidate TEST APK: `Internal storage/GPOS/APKs/TEST/CDUMediaPlayer/` — project-specific subfolder not yet independently verified created.
- Protected/older rollback APK: `Internal storage/GPOS/APKs/ARCHIVE/CDUMediaPlayer/` when a verified copy is approved; preserve original protected rollback path and original source without changes.
- Proposed saved-copy shelf: `Internal storage/GPOS/APKs/INSTALLED/CDUMediaPlayer/` only after canonical directory creation and verified installed-app package/version/signer evidence. This folder was previously Owner-directed, but creation/copies remain NOT VERIFIED. A saved copy here is not an app launcher or Android's live `/data/app` package.

## Two-stage truthful acceptance: build vs usable delivery
**Stage A — qualified TEST APK built and safely staged (native stage, no install needed):**
1. Build from verified original source and approved frozen CDU presentation using EXISTING Lil Baker and authorized native toolchain, on a protected disposable copy. Never overwrite the working `com.gpos.mediaplayer` code-16 original. When coexistence is required, use an independently verified noncolliding TEST application ID and independently qualified signer; do not assume the code-16 signing lineage can be reused.
2. APK has a real `MAIN` + `LAUNCHER` Android activity, correctly resolved CDU Media Player label, and packaged launcher icon assets/densities or qualified vectors, without false proof from source-only presence.
3. TOOL002 / Mayya / Donkey identify actual APK SHA-256, package, version, signer, manifest launchable activity, icon resource presence and real compile result. Missing required check = HOLD.
4. Copy *only the verified intended candidate* atomically with SHA match to `GPOS/APKs/TEST/CDUMediaPlayer/`; stage a hash-checked, non-overwriting installer copy in `GPOS/Downloads/` when handoff is approved. Do not delete or move originals, do not use Android personal Download. If copy cannot be verified, mark HANDOFF HOLD.

**Stage B — successful usable player handoff (separate Owner-approved install/device gate):**
5. Obtain explicit Owner permission for installing the named exact candidate. No silent install, replacement, or debug signer rollover.
6. Confirm on real Android 9 Grandma that the installed CDU Media Player icon is visible in the Android launcher/app drawer, and *tapping the icon launches the installed CDU player* (not the package installer). Where supported and the Owner wants it, show how to add the icon to the Home screen, using normal Android controls; do not promise a filesystem file that acts as a launcher shortcut.
7. Confirm a real local track plays, Play/Pause/Next work, and basic CDU screen/playlist/EQ is sufficiently close to approved design for Owner acceptance. Maintain original app working and rollback safety. Mark playback/visual success only from device evidence and Owner judgment.
8. Only *after* successful install identity evidence and separately authorized copy, put a byte-verified installer copy in `APKs/INSTALLED/CDUMediaPlayer/` if that approved folder physically exists. This is archival access, not a launcher substitute.

**Verdict semantics:** Native BUILD PASS may precede installation and cannot mean final Owner delivery PASS. Final `CDU_MEDIA_PLAYER_DELIVERY_PASS` requires both easy-to-find APK and working tap-to-open icon on the receiving phone (plus real playback/design acceptance). If owner install remains HOLD, report BUILT/STAGED at most; never call the entire delivery done. Do not demand an installed-app test to prove compilation, either.

## Status at handoff
- Requirement: OWNER APPROVED / RECORDED.
- On-phone new subfolder creation, copying APK to shelves: NOT RUN / NOT VERIFIED.
- New native CDU APK: NOT BUILT in this chat.
- CDU launcher icon on Grandma: NOT INSTALLED / NOT VERIFIED.
- Original code-16 app/source/keystore and established routes: preserve unchanged.
- GO to bake previously granted for one protected TEST attempt, but no implicit approval for protected actions, installation, release or production signing.

## Actual relevant specialist-method effects
Jerry: separated installer file from live launcher shortcut; prevented confusing user handoff. Jenny: separated native build acceptance from device launch acceptance. Marusya: file placement and current version/supersession precise. Hermes + Dobby/Gertruda/Bone Smuggler: reusable candidate for appraisal, no new authority, Bone, XP or autonomous runtime claim.

## Marusya checkpoint
KEEP: `GPOS_GRANDMA_PHONE_FOLDER_HIERARCHY_CURRENT.md` and `GPOS_Grandma_APK_Installed_Copies_Owner_Direction_2026-10-30.md`, protected original code16, prior RC01–RC04 source/QA receipts, GO-to-bake work order, existing Supervisor/Termux build machinery.
NEW: this explicit two-stage APK + launcher acceptance requirement. It is additive to `GPOS_CDU_BAKE_OWNER_VISIBLE_DOWNLOADS_ROUTING_2026-11-04.md` and must not silently replace the earlier folder map.
NEXT: qualify build prerequisites and real executor; native TEST bake, inspect exact APK resources/manifest; then separate Owner install and launch/playback test.

## 🦴 BONE WATCH / MINING FINDINGS
Candidate: installer-archive availability and user-ready application launch are separate acceptance dimensions. Dedupe against existing Grandma Installed Copies Owner Direction (2026-10-30) and Jerry UX handoff lessons; no invented Bone/XP.
