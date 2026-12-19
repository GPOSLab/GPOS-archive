# GPOS — Grandma APK shelves and installed-app access | Owner direction

**Date:** 2026-10-30 (Toronto)  
**Classification:** Owner-requested additive folder category; design recorded, **NOT yet physically created on Grandma**. Preserve existing authority.  
**Relevant existing current records:** `GPOS_GRANDMA_PHONE_FOLDER_HIERARCHY_CURRENT.md` (2026-10-03); `GPOS_BAKERY_ARTIFACT_LIFECYCLE_CURRENT_2026-10-25.md`.

## My English / intent
Owner wants one easy-to-find visible GPOS location for test installers, installers downloaded for installation, and saved APK copies corresponding to applications installed on Grandma. Home-screen shortcuts are not a reliable way to access applications on this device. Do not mistake a stored APK file for a runnable installed-app shortcut.

## Existing verified canonical paths (preserved)

- `Internal storage/GPOS/Downloads/` — incoming GPOS downloaded installers/handoffs.
- `Internal storage/GPOS/APKs/TEST/<Project>/` — signed or unsigned test candidates by project, with explicit testing/verification status.
- `Internal storage/GPOS/APKs/RELEASED/<Project>/` — independently qualified and Owner/Spike-approved release artifacts, not merely "installed".
- `Internal storage/GPOS/APKs/ARCHIVE/<Project>/` — preserved historic files; no automatic clean or move.
- Termux path mapping: `$HOME/storage/shared/GPOS/`.

## Additive proposal/direction

- Add `Internal storage/GPOS/APKs/INSTALLED/<Project>/` as a **saved APK-copy shelf** only for APKs corresponding to independently observed installed apps; require source SHA-256, package name/version/signing identity, installed status/provenance, and a byte-verified no-overwrite copy. Creation and actual copies on Grandma **not yet verified**.
- Do not move Android's installed package from protected `/data/app` or its private app data. `INSTALLED` contains installer copies, not live app executables. Tapping an APK generally invokes install/update, not the installed app.
- Do not promote KeyGen v2.3 from TEST to RELEASED just because it was installed and launched; post-update permanent-key recovery and regression tests remain open. Preserve TEST original, v1 last-known-good and protected encrypted backups.
- Longer-term: the already preferred **central GPOS Update Manager** may add an **Installed Apps** launch view using Android's legitimate launcher intents. This is a proposed user interface, **not yet built or authorized to deploy**. It is not a new factory or a replacement for Android installation.

## Next action

Create only the new `APKs/INSTALLED/` visible directory on Grandma using bounded, non-destructive folder creation; verify in My Files. No automatic moves, installer copies, app installations or delete operations. For immediate app opening use Android's native Apps list/app drawer or Settings > Apps > app > Open where available until an approved GPOS launcher view exists.

**GPOS OPINION:** 🟢 preserve established shelves; 🟡 add installed-copy shelf; 🟣 app-manager implementation separate approval.  
**DM OPINION:** agrees; clearly distinguish launcher from APK storage and retain hash provenance.  
**Jerry:** do not label a stored APK as an installed-app launcher; minimize navigation.  
**Marusya:** addendum only, does not supersede existing artifact lifecycle; physical state unverified.  
**BONE WATCH / MINING FINDINGS:** candidate reusable distinction: installed-app package inventory and offline APK artifact shelf are separate truths; no Bone/XP awarded.
