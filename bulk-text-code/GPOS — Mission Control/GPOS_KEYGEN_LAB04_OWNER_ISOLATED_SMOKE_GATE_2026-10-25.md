# GPOS — Keygen LAB04 | supervised Android 9 smoke-test gate

Date: 2026-10-25 (Toronto); authoritative for this bounded handoff only.

## Source and evidence
- Owner replied `Go` following field receipt for the existing APK. Treat as permission to **stage and manually approve an isolated LAB04 smoke installation** of exactly this artifact if all admission gates pass, not consent to a production release, an unprompted install, signer override, production permanent-key creation, or overwrite of any installed package.
- Source: `GPOS_KEYGEN_LAB04_ANDROID9_STRUCTURAL_ADMISSION_2026-10-25.md`, Owner's 22:52–23:38 Termux screenshots, and current Lil Baker v7 recipe.
- APK remains on S8 at `$HOME/GPOS/LilBaker_KeyGen/runs/LAB04_20261025_214136/GPOS_KeyGen_LAB04_Permanent_DEBUG_NOT_FOR_INSTALL.apk`; sha256 `9a4452edaa538f74cabd1b46a6df2b4c6480c5afc9ab413266516e13623c6515` (device-reported, not cloud-rehashed).
- `com.gpos.keymakerlab.permtrial`, versionCode 4, minSDK 28, targetSDK 35, one `REQUEST_INSTALL_PACKAGES` permission, Android 9 v3 signing verification PASS. The original BETA/main app IDs are separate; package-name separation by itself does not prove absent preexisting permtrial installation.
- `NOT_FOR_INSTALL` filename and builder's JSON HOLD persist. This supplemental scope only permits a supervised, disposable test on the exact specimen, with proof of distinct identity, unchanged hash and no preexisting same-package installation before attempting manual installation; it does NOT supersede the release HOLD.

## Execution boundary
- Script `stage_lab04_smoke.py`, sha256 `c9a5984a969d87151b4914dfb1315ebab92d3e6637a0865b3d321947160c1f0d`, passes Python syntax compilation locally. Cannot run against actual S8 remotely. It reads signature, manifest, permissions and installed-package list, then creates a hash-checked non-overwriting copy to Termux-mounted Downloads if every check passes. **It never launches Android Installer itself.**
- Existing APK remains unchanged; no private signing material handled, copied or accessed. If `permtrial` already installed, HOLD—do not uninstall or force replacement. If Play Protect or Android shows a strong security warning, HOLD and inspect, don't override.
- Next Owner action: run local staging command on S8, manually open the uniquely named APK from My Files, observe install prompt, install only the isolated LAB, open app; screenshot header, Key Type and UPDATE control. Test only UI and cancel any file-picker update—**no permanent signing key or backup**.
- Installed app runtime, display correctness, UPDATE action and permanent-key flow remain unverified until real device evidence. One-off disposable signer cannot be used for future production self-upgrade lineage.

## Verdicts
GPOS: GREEN structurally verified APK, YELLOW runtime unverified, PURPLE production signing/release HOLD.
DM: minimal supervised smoke test is justified; no repeat native compile.

BONE WATCH / MINING FINDINGS: no new Bone or XP. Reuse existing field-derived finding that acceptance checkers must parse SDK values and verify signing for the actual platform. Distinct new candidate: avoid installing disposable one-off signer over an existing same-package lineage; package conflict HOLD in staging command.
