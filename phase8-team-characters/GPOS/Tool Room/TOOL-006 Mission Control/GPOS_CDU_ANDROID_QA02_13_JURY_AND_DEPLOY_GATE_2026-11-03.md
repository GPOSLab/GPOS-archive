# GPOS — CDU Android QA02 | QA → Deployment → 13 Simpsons Jury | 2026-11-03

**Scope:** Android CDU *FirstBun TEST candidate*; no real phone/Android emulator/installation. Source-only virtual probes run by one assistant process, not 13 independent humans/agents. Original RC03 and original phone apps untouched.

## 1. QA (Mayya / Donkey / Farnsworth / Kolobok: methods, not autonomous workers)
- RC03 source unit suite: **15/15 PASS** (rerun now).
- RC03 static qualifier: **58/58 PASS** (rerun now); qualified scope source/fixture only.
- Embedded CDU XML resource integrity: **19/19 SHA-256 equality** to the preserved RC03 assets.
- FirstBun synthetic transplant: **PASS**; expected Java presentation allowlist only; XML parses, IDs preserved, test fixture source unchanged; wrong package rejected.
- Primary/secondary colour contrast against dark screen: **14.18:1 / 8.18:1** from source palette values. Actual rendered pixels not measured.
- Branding defect found in previous oven candidate; **QA02 fixes main heading and launcher app-name string** to the approved GPOS Media Player — CDU Edition identity (full title may truncate in launcher; field QA pending).
- No Android AAPT/Javac/D8 build, native audio session, UI tap, 52-song regression, screen screenshot, update installation or real tuner run in this session.
- **Open functional requirement:** Settings/Update not implemented; Radio, Internet Music, Video not implemented. Do not claim these work.

## 2. Deployment (Spike / release team)
- Isolated debug APK build route only: package `com.gpos.mediaplayer.firstbun`, versionCode `1`. Original working player target historically `com.gpos.mediaplayer`, code `16`: **different app identity**.
- No production signer used, inspected or changed. Existing recovered KeyGen signer does not qualify as CDU signer without separate proof.
- A previous pair of FirstBun debug APKs verified but carried **different signing certificates**. New build will also use isolated test signer until permanent signing is authorized; **no in-place update claim**.
- No install/uninstall/update/substitution in oven script; file creation under a new protected QA02 folder only, original source pinchecked with known 5 owner-device hashes.
- Negative local preflight on unavailable host: exit 2 and `HOLD: ... source/SDK/libVLC missing`; **no accidental build**.
- **Release verdict: PURPLE HOLD.** Only an Owner-initiated native debug test bake is authorized by the current work instruction, not install/release.

## 3. Simpsons Jury — actually executed *virtual source/fixture* probes

| Seat | Result | Specific probe / limitation |
|---|---|---|
| 1 Fat Tony | PASS | No paid service/download/deployment induced by source preparation. Local source preparation only; actual Grandma execution still pending |
| 2 Cletus | HOLD | Can interact with real native playback, buttons, playlist without instructions. Cannot press native controls: no APK/native emulator/device installation; synthetic fixture is not a runtime |
| 3 Grandpa Simpson | HOLD | Android 9 touch target sizes and actual small-screen legibility. Geometry preservation by source check; no rendered CDU on S8 or hitbox measurements |
| 4 Comic Book Guy | PASS | No stale AERO DECK/PLAYER brand in actual synthesized display. Fixture header mutated to GPOS MEDIA PLAYER; does not retain GPOS naming |
| 5 Professor Frink | PASS | Presentation patch does not change playback Java/controller or manifest. Changed Java allowlist: ['MainActivity.java', 'QueueAdapter.java', 'RetroActivityView.java'] |
| 6 Chief Wiggum | PASS | No key manipulation or install in oven script. Static code audit only, not a penetration test |
| 7 Krusty | PASS | Test candidate explicitly admits not code16 update and no native build proof. Source-only receipt truthful; prior delivery wording overstated readiness |
| 8 The Bullies | PASS | Wrong version/source rejected, original untouched after positive fixture. Source fixture hashes unchanged; independent wrong-version rejection tested separately below |
| 9 Principal Skinner | PASS | Approved design identity GPOS Media Player — CDU Edition consistently shown. Actual header/launcher name mismatches approved design; no Settings/Update implemented |
| 10 Edna Krabappel | PASS | 19 CDU assets present and internal resource references resolve. 19/19 identical RC03 XML files; internal @drawable/@color references checked |
| 11 Kent Brockman | HOLD | Certificate/signer preserved across builds and original code16 update proven. Version1 FirstBun test package; old FirstBun APK signers differ; no new APK/installation proof |
| 12 Groundskeeper Willie | PASS | Preservation of all control IDs, XML parse, source hashes. Required UI IDs 12/12; original source unchanged; XML parsed |
| 13 Ralph Wiggum | PASS | Danger controls: absent Settings/Update and unavailable runtime must be flagged. Proper source-only HOLD; Settings/Update remains unimplemented |

**Overall jury virtual:** 10 PASS, 0 FAIL, 3 HOLD. **No native 13-seat field trial has been run.** Source-level PASS cannot authorize a Michelin Guest visual signoff or real button/playlist QA.

## 4. Next accountable handoff
- **Jenny → Lil Baker:** use QA02 script for one genuine Android compilation on Grandma; capture `lil_baker_build.log` and signed TEST APK receipt if successful.
- **Mayya/Farnsworth:** inspect native AAPT/Javac/D8 results, tests for audio, playlist, EQ, crash/permissions, android UI screenshots, accessibility and original preservation. These tests are pending.
- **Moe + Michelin Guest / Kolobok:** inspect actual CDU screenshot, hit targets, control consistency, contrast and typography on device; no visual signoff now.
- **Simpsons Jury:** return to all 13 seats with real application interactions after build + separate Owner installation permission; no cosmetic-only jury.
- **Spike:** production release/update signer continuity and Owner gate remain HOLD; code16 app protected.
- **Barrymore:** monitor if the next checkpoint is genuine compilation rather than more repeated inventory.
- **Jerry + Marusya + Hermes + Bone Watch:** preserve evidence and apply this difference in future routing without minting XP/Bones.

## Provenance / integrity
- New QA02 oven source SHA-256: `0a2ef2002a4682d16c507faec0c5062f361dd4fd12e8627876ff16caa70a4bf2` (23,584 bytes)
- Original oven source preserved, not overwritten.
- Jury runner: `GPOS_CDU_13_JURY_VIRTUAL_GATE_RUN_QA02_2026-11-03.py`
- Machine-readable results: `GPOS_CDU_13_JURY_VIRTUAL_GATE_RECEIPT_QA02_2026-11-03.json`.

## 🦴 BONE WATCH / MINING FINDINGS
Candidate: requiring an actual per-lens executable probe reveals branding drift that static fixture suites overlook. Dedupe/appraisal only; no Bone/XP awarded.
