# GPOS — Micrathene Browser | Real Specimen M01 / Seven Lessons
**Date:** 2026-10-26 (Toronto)  
**Classification:** Additive read-only specimen receipt; does NOT replace C02 CURRENT, authorize live Bakery insertion, supersede Owner artwork decisions, or satisfy Android/release gates.

## In My English
Used Micrathene C02 and later ART01 silver-owl source ZIPs as **real software ingredients**. Inspected the actual preserved bytes and ran the package's own original Java-host QA in an isolated temporary working copy. Result: source/identity/restore tests GREEN; real Android9 ART01 APK compilation and phone behavior HOLD. No existing app, source ZIP, installer, Supabase deployment or signing material changed.

## Exact current specimens and provenance
- Parent C02: `/GPOS/Projects/Micrathene/S07RecoveryIntake/C02_BAKERY/Micrathene_S07R_CORRECTIVE_C02_Test_Ingredients.zip`; SHA256 `0aeff211163eb737f534c46f5aeec19d4ec663241ad042b92512d06efdde9a09`, 24 members.
- Later ART01: `/GPOS/Projects/Micrathene/S07RecoveryIntake/GPOS_Micrathene_S07R_C02_ART01_Silver_Owl_FIXED_Ingredients.zip`; SHA256 `d2f49903b970ffdc0ba1d4b009059f8f2a59d237663ccef8f2bc1601b5570048`, 831,688 bytes, 37 members.
- ART01 expected manifest: `C02_ART01_RELAY_EXPECTED_MANIFEST.json`, 37 member SHA256 pins, source-family document; **do not portray as independent currentness authority**.
- ART01 change control explicitly quotes Owner silver-owl direction; older C02 Factory CURRENT text still names a non-overlapping MB monogram. Needs Marusya / Ray Owner decision reconciliation in canonical current home. Source archive content and relative dates favor ART01 as latest *candidate*, not independent proof of final design approval.
- Earlier S07R native debug APK evidenced by Owner phone screenshot on Oct 25: `575be56bc576b5616a5dba8a6596215e92aa6901b84e772863b0cd9ff6763c89`. **Different, older reconstruction input; not a native build of ART01 or C02.**
- Live read-only Supabase list_edge_functions at 2026-10-26 confirmed `gpos-s8-micrathene-s07r-lilbaker-v1` ACTIVE version 8, deployment SHA256 `47663cb01f4e11a260220c136bb5bd4e96fd91bc6c081317f12478484617d07c`. Original S02 function also ACTIVE v3. Function state is not phone-build state.

## Direct experiments on actual ART01 bytes (performed in this mission)
1. **Integrity:** ZIP CRC PASS, 37 unique members, no path traversal; archive SHA matches ART01 expected manifest. All 37/37 external member pins matched; all 36/36 embedded `SHA256SUMS.txt` member pins matched (checksum file correctly omitted from its own list).
2. **Archive lineage:** Compared parent and later candidate. 16 files identical; 7 changed (five legacy launcher images, AndroidManifest, SHA256SUMS); 14 added; 1 removed (obsolete provisional owl master). All 11 `.java` files byte-identical; no unexpected technical file or host-test script modifications.
3. **Real existing test runner:** Extracted ART01 into isolated temporary directory; executed original `tests/run-recovery-host-tests.sh` using installed OpenJDK 21 `javac --release 8`. Exit code 0; `S07_RECONSTRUCTION_POLICY_PASS=80`, `GPOS_INDEPENDENT_MEDIA_SHIELD_HOST_CHECKS_PASS=73`, `S07R_NAVFIX01_JAVA8_API_SURFACE_PASS`, and `GPOS_DONKEY_STATIC_UI_MEDIA_GATES_PASS`. In total 153 host checks, not Android runtime tests. JDK emitted warnings that Java 8 target support is old, not build failures.
4. **Resource checks:** 15/15 Android launcher PNGs decoded with Pillow, expected dimensions (48/72/96/144/192 px launcher + 108/162/216/324/432 px adaptive foreground/background); adaptive XML parsed. Test manifest package `com.gpos.micrathene.s07test`, min/target SDK 28, roundIcon present, no auto-install.
5. **Real-input negative checks:** The parent C02 archive fails ART01's expected package SHA. A one-byte mutation to the real ART01 MainActivity bytes fails that member's SHA pin. These are verifier refusal checks in an isolated examination, not demonstrated live Lil Baker enforcement of new logic.
6. **Actual recovery:** Extracted 37 members into a fresh temporary directory; byte-for-byte compared extracted contents to 37 expected hash pins: 37/37 PASS. Original ZIPs remained unmodified.
7. **Toolchain boundary:** This isolated host has `java`/`javac`, but lacks `aapt2`, `d8`, `apksigner`, `zipalign`, and configured Android SDK platform `android.jar`; no Android APK compiled here, no emulator/Grandma/device interaction.

## Seven learning candidates — honest specimen dispositions
| Candidate | Specimen observation | Verdict | Next qualification |
|---|---|---|---|
| 1 Slime mould / bounded fallback | Existing run script simple bounded route; no route outage or failover occurred | 🟡 Candidate / not evaluated in live recovery | Only test fallback on a real, authorized failure; no new adaptive router |
| 2 Self-healing / protect last known good | Original archives untouched; staged extraction succeeds | 🟡 Basic source protection proven; crash recovery untested | Test interruption-safe recovery without touching protected originals |
| 3 Glass Memory / archive integrity | ZIP CRC + 37/37 external and 36/36 internal hash checks + exact restore PASS | 🟢 Qualified for this specific artifact set only | Separate independent completeness/currentness and real rebuild proof |
| 4 Plant signals / early anomaly | Builder emits HOLD messages; no early-warning telemetry measured | 🟡 Untested field effect | Use real failed build log to distinguish warning from noise and missing telemetry |
| 5 Bacterial circuits / seam contracts | Current ART01 package, manifest, asset pins and unchanged Java validated | 🟢 Static handoff integrity proven | Actual Android aapt2/d8 compile + on-device behavior |
| 6 Pigeon compass / fresh independent cues | Old parent archive and mutated source rejected; older MB vs newer silver-owl design authority seam exposed | 🟠 Currentness reconciliation needed | Ray/Marusya Owner-current authority and independent source-family check |
| 7 Energy gel / protect vital service | Reused existing 153 host checks and no repeated build; no real energy/cost measurement | 🟡 Not performance-qualified | Compare time/battery/resources on real bake; never skip release/security checks |

## Owner-authority and source-status clarification
- The seven lessons were batch-imported into **Learning Runtime v0.5 in an isolated DB** on Oct 21 as 7 PENDING observations/experiences/lessons; `owner_approvals=0`, `pattern_trials=0`. This mission does not change that status or install a live learning hook.
- Preserve original S02 currently installed on Grandma. Any ART01 test APK is separate package `com.gpos.micrathene.s07test` and requires new native compilation, independent inspection and explicit Owner phone-action/installation decision.
- ART01 real-site ad shielding, screen-off media, 30-minute wake-lock behavior, PiP, navigation, phone RAM/battery and icon appearance remain UNTESTED on real Android 9.
- Stage 13 Spike, final Owner acceptance, signer/update/release remain HOLD. No simulated role calls count as real independent human/character signatures.

## Two opinions / next action
**GPOS OPINION:** 🟢 Proceed using the proven C02/ART01 source identity plus established read-only Bakery guards; 🟠 reconcile current approved artwork; 🟣 don't alter release or device authority.
**Independent DM OPINION:** Agree. Keep the simple source-check path; don't install seven new gating systems. Next genuine evidence step is an **Owner-authorized single native ART01 test build on Grandma with existing pinned v8 Lil Baker**, capture APK SHA and inspection, then separate human-controlled Android9 real-site tests. Do not recompile historical S07R merely to redo this audit.

## Jerry / Marusya / Bone Mining
- **Jerry:** older C02 CURRENT MB-versus-newer ART01 silver-owl terminology is a concrete usability/authority seam; `host PASS` must never be displayed as `browser works on phone`.
- **Marusya:** this is a new additive receipt only. Canonical C02 CURRENT remains authoritative until explicit newer Owner-decision reconciliation; do not overwrite either archive or claim supersession by metadata.
- **BONE WATCH / MINING FINDINGS — candidate only:** Real specimen demonstrated stale-architecture or stale-artwork labels can coexist with perfectly valid hashes; preserve the result as an appraisal candidate under existing source-currentness/Bakery seam criteria. No new Bone, XP, gate or lesson approval.

**Artifacts created this mission:** Local read-only machine receipt `specimen_M01_verification.json` and this additive Markdown note. ZIP/source origins protected; no production writes.
