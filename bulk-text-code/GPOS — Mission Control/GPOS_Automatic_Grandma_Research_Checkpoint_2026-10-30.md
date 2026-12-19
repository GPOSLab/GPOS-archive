# GPOS — Automatic Grandma | research and decision checkpoint
Date: 2026-10-30, America/Toronto. Status: RESEARCH / DESIGN ONLY; no phone code, permission, install or deployment change authorized or performed.

## Owner need
Samsung Galaxy S8 on Android 9 touchscreen is increasingly unresponsive, requiring harder tapping and creating finger pain by evening. This is a physical accessibility and usability problem, not mere optimization. Minimize any Owner tapping/pasting/screenshots, protect installed apps and keys. User wants smallest useful upgrade to EXISTING GPOS; Pocket Helm is a candidate, not prerequisite.

## Current demonstrated capability
- Manual Grandma Termux: Bash/Python and Android tools, signed KeyGen v2 test APK with historical v1 signer, Android in-place update launched and new UI visible October 30. In-app permanent-key restore/regression NOT yet confirmed.
- Manual folder creation, hashes, no-overwrite copies; KeyGen and Micrathene original APK copies confirmed; experimental GPOS Player FirstBun APK copied to Test. GPOS Player's original installed-package-matching archived APK remains unresolved.
- Existing shared GPOS folders and private Termux paths must be preserved; established canonical APK TEST / RELEASED / ARCHIVE approval rules remain in force. Owner favors visible minimal Applications, Downloads, APKs, Test and protected private working paths.
- Supabase Grandma Relay connected read-only management inspection (2026-10-30): gpos-s8-hands-v1 version 3 ACTIVE, code allows only PING/TOOLS; gpos_s8_hands_v1_devices enabled true, last_seen 2026-10-27 01:19:42 UTC; last 3 actions Oct 23 completed. ACTIVE backend != live S8 autonomous worker.
- gpos-s8-keygen-lilbaker-v1 version 16 ACTIVE and gpos-keygen-v2-source-shelf version 5 ACTIVE; manually invoked on phone in real prior testing.
- Older Grandma Supervisor v4 / Termux:Boot sources reported auto-start historically; do NOT infer current Galaxy S8 boot service status from previous device/period.
- Recovered Pocket_Helm/SOURCE actually Watchtower/Production Instruments Go source: 11 offline packages tested, no qualified installed phone helm.
- Remote Desktop Commander connected device is Windows DESKTOP-ERC405G OFFLINE, not S8 phone.

## External evidence
- Official Termux:Boot docs: startup scripts in ~/.termux/boot, add-on needs matching Termux signing source and first launch; battery/wake-lock design matters. https://github.com/termux/termux-boot
- Official Termux:Widget lets scripts under ~/.shortcuts be launched via widget/shortcut, but still touch; source/signing compatibility matters. https://f-droid.org/en/packages/com.termux.widget/
- Official Genymobile scrcpy: Android >=5, control via USB keyboard/mouse without installing phone app; normally USB debugging; OTG control without USB debugging, no mirroring in OTG mode. https://github.com/Genymobile/scrcpy and https://github.com/Genymobile/scrcpy/blob/master/doc/otg.md
- Samsung official guidance: USB OTG mouse for visible-but-unresponsive Galaxy screens. https://www.samsung.com/us/support/answer/ANS10002919/

## Proposed priority and gates
P0 immediate strain relief: external USB-C OTG mouse, optionally scrcpy on host PC; avoid repeated forced taps. Secure user data/backups and protect signers before physical failure. No blind resets, uninstall or key export.
P1 no new APK: inspect current Boot availability, battery constraints, use current Bash/Python to perform read-only inventory/hash/report and safe additive known-folder copy under explicit policy. One short once-per-device bootstrap rather than repeated paste loops.
P2 extend existing authenticated S8 Hands through minimal allowlisted fixed jobs (HEALTH, INVENTORY, FOLDER_AUDIT, VERIFIED_COPY, optionally BUILD_TEST after later gate) and signed/pinned receipts. No arbitrary shell, no remote generic filesystem, no secrets in logs, no unattended deletes/moves/install/signing/release. Device polling/autostart is distinct from cloud ACTIVE and must be proven on S8.
P3 when needed: Termux:Boot if not already installed and compatible; optional Termux:Widget if a one-tap shortcut is useful, but user prefers zero taps. Respect battery/storage limits, test stop/restart/manual STOP.
P4 Pocket Helm only after an actual minimal deployment and validated need; source label does not prove a working phone app. Central Update Manager remains a separate later concept, no new factory.

## Specialist synthesis
Ray/Gertruda read current routes; Jenny/Mario handle handoff and minimal allowlist; Lil Baker remains existing builder; Jerry keeps touch friction first; Marusya preserves state; Donkey/Farnsworth prove negative/positive behavior and data preservation; Team Karren audits battery/network/storage; Dobby/Gertruda/Bone Smuggler gather reusable findings. No fake role execution claimed.

## Proposed first practical implementation after explicit Owner permission
Read-only P0 S8 local inventory (boot integration status, available local tools, storage/memory/battery policy, GPOS critical paths, current task execution), then implement one authenticated fixed job from existing road with minimal/no touch, and verify a real receipt. No risk-changing action without separate Owner approval.

## BONE WATCH
Candidate: failing touchscreen should re-prioritize remote/boot accessibility before feature expansion. Candidate: cloud ACTIVE is not device RUNNING; keep independent health proof. Candidate: minimization should include battery, credential and safe STOP interlocks. No Bone ID or XP assigned.
