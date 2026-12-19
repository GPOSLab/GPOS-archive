# 📝 Marusya — PIT STOP actual native repeat flight (1.1.0 → 1.2.0)

**November 13, 2026 · GPOS/Projects/Pit Stop**
**Class:** Disconnected/disposable Windows field candidate; source/unit QA PASS; **not** native installed/restarted or live cloud deployed. No protected original changed.

## Mission & original evidence recovered
Owner says "let's go finally prove our upgrade workability" after selecting temporary PT / Industrial Graphite as product mark. This job prioritizes updater proof, **not** icon integration/design changes.

Original true executable platform: **Go native Win32 x64**, not C#/WinForms or HTML. Recovered authentic raw bytes of November 7 online client and November 8 RDC-free publisher kit, plus November 6 FIX01 and November 1 LAB02 from existing GPOS Library. New source is a copy, not original mutation.

SHA of exact original November 8 source ZIP: `363f64fb372d45a95805fe96d0a509b1a5fd1ad96d727e1ff71f6b40132ca5ac`.
Source `internal/upgrade/upgrade.go` byte-identical in candidate and original: SHA256 `bade4dbcb8430b03aad83ef299fd29e2d09cbc1271a26715d09c077b760e7f86`.

Source review found three real locks:
1. Win32 `initSelfFlight()` intentionally disables v1.1.0's self-update control.
2. `doSelfUpdate()` and helper enforce only v1.0.0 → v1.1.0; original helper also refuses prior test receipt/backup residue.
3. `onlinefetch.Download()` and live Supabase LAB01 Edge Function are exactly pinned to 1.1.0, with fixed path, digest and manifest. Live function `gpos-updates-pitstop-lab01` rechecked Nov 13: ACTIVE v1, exact legacy 1.1.0 and no catalog/current_version lookup. Original cloud function and storage were NOT modified.

## What actually changed in disposable copied source
- Added bounded `V2=1.1.0 → V3=1.2.0` repeat-flight version/receipt/backup naming, independently validated and protected. Historical `SELF_UPDATE_RECEIPT.json` and legacy `.LAST_KNOWN_GOOD.exe` are not overwritten.
- Native Win32 `CHECK FOR UPDATES` button is enabled on repaired v1.1.0 and remains present on v1.2.0. The button for v1.1.0 reviews exact compiled v1.2.0 release, validates independently embedded ZIP and helper hashes, and asks Owner YES/NO before invoking the existing Windows helper. In 1.2.0 it reports "UP TO DATE FOR THIS DISPOSABLE LAB" rather than pretending to contact a dynamic server.
- Original helper's process-restart/nonce/backup/rollback logic retained and adapted to versioned 1.1.0→1.2.0 sidecars. Exact location remains **PitStop_SelfUpdate_TEST_ONLY**, prevents touching protected files.
- Native Win64 x64 EXE 1.1.0 (repaired copy), native Win64 helper, and native 1.2.0 candidate package produced. Release ZIP was made via recovered `pitstop-pack` original producer.
- **No online 1.2.0 source:** The v1.2.0 archive is prebundled in the standalone disposable field kit. This is a deliberate isolated native repeat-flight test, **not** an implementation of future automatic downloads.
- Selected PT/Industrial Graphite icon is NOT embedded: no distracting native icon/resources change while testing repair.

## Exact offline evidence
`go test -count=1 -v ./...` PASS, including newly executed `TestNativeRepeatFlightFixture` against actual produced PE/ZIP; `GOOS=windows GOARCH=amd64 CGO_ENABLED=0 go vet ./...` PASS. Negative checks wrong product/digest/version, same-version, downgrade, no independent ZIP trust, no overwrite during repeated staging, and versioned receipt preservation PASS. Old original unmodified core byte comparison PASS. Win64 PE headers and exact ZIP manifest payload SHA validated independently by Python.

**Build artifact**: `GPOS_PITSTOP_NATIVE_REPEAT_1_1_TO_1_2_DISPOSABLE_FIELD_KIT_2026-11-13.zip` 7,030,396 bytes; SHA256 `d65efdeb404d06b4a87140056dddba06dba5bafe993f7f87bd38efdb8c0c62e7`.
- 1.1.0 repaired app SHA256 `34fefa5357299c5c45c16d3591099e2d1386cf54a20abeaef695eed307a018be`
- helper SHA256 `06820b0fc0e375868827a61f12d33b49282a1bf3ad6d2ad62c6588b35d07c635`
- 1.2.0 release ZIP SHA256 `7334acf7f3a7159e200a0e355d43a727d2f8b1b7e3d0b749532ff425228927e3`

## Actual open blocks
- 🟢 Recovered source, build, real artifact review, tests & no-original-overwrite.
- 🟡 Native Windows field launch/replacement/backup/ack still **NOT RUN** because Grandpa native Windows execution unavailable from this session. Owner can run one bounded disposable field trial from README. No claim of Windows PASS.
- 🟠 **Future automatic 1.3/1.4** remains unimplemented in this candidate. v1.1→v1.2 is still pinned test; a **real signed multi-version catalog** and secure publisher continuity must be implemented to make it permanent. Old installed v1.1 cannot self-bootstrap because its button is disabled; one-time bridge unavoidable. Online Supabase integration of v1.2 specifically NOT RUN.
- 🟣 Original installed apps, GPOS master, signer identity and existing cloud functions/objects untouched; any cloud publication and native product release requires separate Owner gate.
- 🔴 Do not claim full reusable online updater PASS or single-click production upgrade based on this lab.

## Next owner gate / minimal field step
ONLY if Owner chooses: extract the single standalone test kit into a **new** directory, open `PitStop_SelfUpdate_TEST_ONLY/GPOS_Pit_Stop_SelfUpdate_Flight.exe`, check displayed v1.1.0, click CHECK FOR UPDATES and approve only exact 1.1→1.2 disposable prompt. Verify 1.2.0 Window + `SELF_UPDATE_RECEIPT_1.1.0_TO_1.2.0.json` status `PASS_DISPOSABLE_REPEAT_SELF_UPDATE` + versioned LKG. Stop on any unexpected security warning or folder. Send window/receipt. This is a normal user physical/native gate, not a workaround for absent code. **This does not show cloud download**: cannot call that proven until separate signed dynamic catalog is built/published and used in real app.

## Crew actual effects
Jenny/Plastic Surgeon route: copied exact source, surgical native fixes and cross-compiled. Mario: identified fixed cloud endpoint seam; Supabase function verified read-only. Mayya/Donkey: local Go/negative and real compiled artifact QA. Jerry: eliminated manual version/hash entries from native test button; preserved earlier receipts. Marusya: exact source/build/field state. Dobby/Gertruda/Bone Smuggler: candidate lessons not yet awarded. **No installed separate Blue Dragon/Fairy/Windows runtime, no 13-human jury, no RDC, no Image Creator, no EXE installation**.

## 🦴 BONE WATCH / MINING FINDINGS
1. First successful one-shot update is not repeat-update proof until successor retains an operational update control, helper supports new versions, and remote publisher offers them.
2. Every repeat flight should preserve previous LKG/receipt using versioned names, not treat the earlier proof as disposable residue.
3. Source verification and native field proof are separate: no Win32 PASS without actual Windows screenshot/receipt and rollback observation.
No Bone or XP minted.
