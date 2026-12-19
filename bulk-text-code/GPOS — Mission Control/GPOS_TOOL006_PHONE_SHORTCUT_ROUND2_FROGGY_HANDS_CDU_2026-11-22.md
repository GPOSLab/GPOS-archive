# GPOS TOOL006 — Phone-side shortcut hunt, Round 2: Froggy / Grandma Hands / CDU

**Date:** 2026-11-22 (America/Toronto)  
**Parent:** existing TOOL006 Shortcut Hunt / `GPOS_TOOL006_PHONE_SHORTCUT_HUNT_QA_SOURCE_2026-11-22.md`  
**Mode:** Source recovery, exact-byte static inspection, no live job, no build/install/deploy/secret handling/phone or Grandpa operations; this additive continuity card is not a new authority, version or product. Owner's “Next” continues the phone-only shortcut work.

## Practical result

**Shortcut A — Froggy, component-level source map without rebuilding.** Recovered Owner Stamp 34 (`GPOS_Froggy_EQ_Owner_Stamp34_Form_Acceptance_2026-11-08.md`): LAB14 original frog-paw **FORM** approved/frozen; LAB15/15B finish variations unselected; native Android port not authorized. Materialized the original LAB14 HTML and independently calculated SHA-256 `17998dd1e7b67a7e8854595ac74bfb4d9bc54805ab41535c7b3a107f8605a5cc`, matching the recorded owner-accepted LAB14 pin. Separately materialized `GPOS_Froggy_v02_Clean_Rebase_From_Proven_v01_SOURCE_ONLY_2026-11-07.zip` (outer SHA-256 `e8e3f047def7024fdb995035808c7edfb1928783029a1944d3be1bbf6a50b6f8`; outer ZIP and nested source ZIP CRC clean; nested source contains 78 entries). **Not identical to the installed v0.2,** the archive README expressly says SOURCE ONLY/not delivered; do not use this as installed-binary identity proof. Bounded source path inspection identifies:
- `SpectrumEngine.java`: Android `android.media.audiofx.Visualizer`, audio waveform and FFT callbacks, rectangle bar rendering.
- `RetroActivityView.java`: `SpectrumEngine` live levels/peaks and visual-bar drawing (`Canvas.drawRect`). This is distinguishable from the ten equalizer gain controls.
- `EqualizerPanelController.java` and `PlaybackController.java`: ten-band gain/UI policy and playback EQ link.
- `VerticalSeekBar.java`, `activity_main.xml`: vertical slider behavior and ten EQ band layout/handles.
- `MediaControlService.java`, `MainActivity.java`: service, notification and playback lifecycle source to inspect for Owner's parked swipe-from-recents functional requirement; no current-device behavior inferred from static code.
No source edit, preview or rerender, native UI Forge engine or deployed app test occurred. **Next:** when authorized, recover *exact current installed v0.2 source provenance*, then a limited read-only native-to-LAB14 component handoff; no paw redesign or native integration without separate Owner GO.

**Shortcut B — Grandma Hands, refuse fake “wake ready” before baking.** Read Job003 Stage14D exact current pointer `GPOS_Job003_Stage14D_S9_ClaimVerifier_POINTER_2026-11-21.md`, Stage14D source and existing TOOL006 original receipt `GPOS_TOOL006_Stage14D_S9_ClaimVerifier_SOURCE_AND_TEST_2026-11-21.md`. SHA-256 of original verifier `ae143ce8e35b7add0877d4214a06b1bdf496ad3c90e6dee93d9d23bbdca330fb`, matching published receipt. Actual exported `issueWakeTicket()` always rejects `HOLD_UNAUTHENTICATED_ORIGIN`; `claimOnce()` depends on injected **real atomic DB consumer**, not a deployed one. Do not rerun its completed 16/16 isolated cryptography tests; no real app enrollment, host/Owner issuer, cloud route, grant signer, FCM delivery or remote wake demonstrated. Preserve Stage13E **real S9 Android 10** one-shot signed READY/STOP full field pass (`GPOS_Job003_Stage13E_AutoBoot_FULL_FIELD_PASS_2026-11-18.md`); no repeat boot or phone tests. **Next:** only with separate Owner GO, qualify authenticated issuer + atomic one-use cloud claim + enrollment/revocation before any protected wake-doorbell APK/build/install or RUN_COMMAND permission.

**Shortcut C — CDU Tools v2.1, source-only icon scope.** Reused exact saved v2.1 November 20 S9 real installed/Owner acceptance and November 21 Tool Room pilot intake. Bounded static read of preserved `GPOS_CDU_Tools_v2_1_UI_Polish_SOURCE_ONLY.zip` confirms manifest references `@mipmap/ic_launcher`, asset `res/mipmap-anydpi-v26/ic_launcher.xml` exists and ZIP CRC is intact. Existing icon resource **does not equal** the Owner-desired distinctive `÷`/`PSI ⇄ bar` icon. Avoid prior v1.3 bake/sign/install loops and changing accepted silver/sage UI. **Next:** discrete Owner-authorized icon-only Art Line candidate, separately gated future S9 bake/QA; no icon created here.

## General shorter path and qualification
Existing TOOL005/Ray -> original Library exact product source -> source SHA and ZIP/original-file recovery -> inspect qualified narrow component -> record proven CURRENT and missing gate -> only when authorized send to native host/real QA. Chat-side static inspection can eliminate manual transfers, blind source hunting, redundant on-device tests and premature build attempts. It cannot prove installed executable, signed owner/worker ingress, Android touch/audio/FCM, nor bypass protected Owner gates.

**GPOS OPINION:** 🟢 real phone-side source retrieval/component mapping; 🟡 archived candidate vs installed native source and icon finish limitations; 🟠 Stage14D absent authenticated/atomic wake connector; 🟣 all actual device/cloud/source changes held.

**DM OPINION:** Agrees. Froggy handoff should start from exact installed source and frozen LAB14; Hands from owner-authenticated issuer and atomic claim; CDU from icon-only artwork, avoiding repeated native bake. The biggest gains here are deleting *unnecessary steps*, not creating a third dispatcher.

**Jerry:** Prevents LAB14 form vs finish drift, source-only vs installed-source confusion, and cloud cryptographic verifier vs full wake-system conflation. **Marusya:** additive same TOOL006 home, source and authority provenance preserved; not a new current governor. **Dobby/Gertruda/Bone Smuggler:** candidate for later dedupe/appraisal, not a new Bone/XP.

## 🦴 BONE WATCH / MINING FINDINGS
MERGE candidate into existing TOOL005/TOOL006/TOOL002/Atlas: static component map plus exact native source provenance can shorten Android design-to-code routing; a fail-closed wake-verifier without an owner issuer must never be sold as executable remote control. No Bone created, no XP awarded.
