# GPOS Key Maker LAB05 — compact temporary-signature build, field handoff

Date: 2026-10-26 (Toronto). Scope: isolated Android 9 LAB05, **source-prepared, native APK NOT YET COMPILED**.

## Owner scope / preserved originals
- Owner requested one last temporary-key app after criticizing LAB04 spacing and opaque eye controls; approved compact presentation, small settings gear at upper right, with Key Maker-only offline UPDATE hidden under Settings.
- No Image Creator, no new icon, no replacement factory, no GitHub/ZIP transfer, no production signing key and no release.
- Existing `com.gpos.keymakerlab.permtrial` LAB04 and original/BETA Key Maker are protected; next LAB05 uses **different test package** `com.gpos.keymakerlab.compacttrial`, versionCode 5, temporary debug signing identity generated for this new package, not an in-place update over LAB04.

## Actual source provenance
- Existing GPOS `gpos-s8-keygen-lilbaker-v1` v7 read back through connected Supabase with unchanged 4 authenticated source parts; `part-2` carried exact `MainActivity.java` (874 lines, 45,762 chars) from pinned commit `d03750cb2c6ee2433bb88bd8c1c33dd1872a1ea3`.
- Original GPOS LAB04 source packet, existing `lab04_patch.py`, pinned 22 protected original files, built-in permanent encrypted backup and same-signer offline APK update protocol reused. No project source/tree mutations.
- 31 exact anchor occurrences independently verified against real original Java text or LAB04 v4 marker (26 original anchors first pass, four compact keytype anchors; LAB04 marker grounded in preexisting lab04_patch.py). Surgical patch is applied only **after** existing LAB04 source verification in disposable build workspace.
- Compact changes: 56→46 dp password rows, 64→44 dp transparent eye touch control, 52→44 dp action buttons, smaller card/page padding, horizontal type choices, collapsible nonprimary sections 4/5/7, gear opens app-specific Settings with existing offline update handler.
- Original golden-key vector source SHA-256 `ba5561c4983430c27323d9f5d7a242631943fb9eee10eac6f9a70e1fe5aa806a`; one-off script copies original into only its LAB05 recipe clone; working v7 remains untouched.

## Artifacts and validation
- Executable single-file field builder: `GPOS_KeyMaker_LAB05_Compact_Temp_S8_Baker_2026-10-26.py`; cloud SHA-256 `558ec2fe6510d7686e02192ecece74ac48dacabc0db66221a307fa00d32876b6`.
- This embeds independent `compact_ui_patch.py` plus descendant build adapter. It clones the current phone LAB04 recipe (supports byte-verified idempotent clone resume), checks commit, protects sources/icon, stages non-overwriting fresh run under `~/GPOS/LilBaker_KeyGen/runs/LAB05_...`, compiles/signs locally using existing Termux toolchain, verifies Android 9 signing and unique package identity, then hash-checks copy to `Internal storage/GPOS/APKs/TEST/KeyMaker`.
- Python AST compile PASS for runner, embedded builder, and compact patch; 31/31 synthetic exact-anchor source-patch fixture PASS; duplicate application, duplicate anchor and missing anchor all refused. Earlier independent READ-ONLY real source anchor counting PASS for 26 original anchors; remaining four type-row anchors visible in the same retrieved source.
- Cloud execution of runner deliberately reported `LAB05_HOLD Existing Lil Baker recipe or verified source missing`, as it must because this environment is **not Owner's S8**.
- **No actual LAB05 APK exists in the cloud or installed on Grandma. Native Java/AAPT2/D8, real device install, settings/UI and Android update test are all PENDING.** Last existing LAB04 APK remains real and independently verified.

## Required on-device run and gates
- Owner must put the single `.py` file on the S8 (not a ZIP), confirm its SHA-256 in Termux, run it there, and report its PACEMAKER / LAB05 output. It does not automatically install an APK or create a production signing identity.
- App-specific update button only accepts same package, strictly newer versionCode and same signer; because LAB05 uses a one-off disposable certificate, this does NOT prove future production self-upgrades. Real permanent Key Maker signing lineage, independently verified encrypted backups, signing use, and production release remain separate Owner HOLDs.
- If `LAB05_HOLD`, inspect the exact failure; no speculative build loops or overwrite of existing lab recipe/source/installed app.

## Opinions / next action
GPOS: GREEN surgical offline recipe and device packaging contract tested, YELLOW native APK/UX unverified, PURPLE production signing/release HOLD.
DM: Build the isolated LAB05 once with existing phone tools, then check first-screen density, transparent visibility toggles, Settings gear and stable key flows on actual Galaxy S8 before first permanent signing identity.

BONE WATCH / MINING FINDINGS: candidate — compact native Android geometry changes must preserve 44+ dp touch targets while reducing visual bulk, and disposable signer churn requires isolated package IDs to prevent accidental update conflicts. No Bones or XP minted.
