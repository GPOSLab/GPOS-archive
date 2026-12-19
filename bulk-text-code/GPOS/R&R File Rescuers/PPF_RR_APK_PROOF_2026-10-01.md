# PPF — R&R File Rescuers — First Real APK Proof

Date: 2026-10-01
State: 🟢 FIRST REAL APK CLOUD BUILD + BYTE VERIFICATION GREEN

## Proven route
ChatGPT / GPOS -> private GitHub isolated branch -> GitHub hosted runner -> PPF v0.1 -> Gradle Android build -> PPF receipt -> GitHub artifact -> GPOS verification.

No Codex, Grandpa, Termux, Owner ZIP handling, or manual Owner download/unzip was required.

## Build evidence
- Workflow run: 36932206826
- Branch: ppf-lab-v0.1
- Project: R&R File Rescuers
- Action: build
- PPF version: 0.1.0
- Exit code: 0
- PPF build duration: 60,740 ms
- Gradle result: BUILD SUCCESSFUL; 32 actionable tasks, 32 executed
- APK path: app/build/outputs/apk/debug/app-debug.apk
- APK bytes: 8,381
- APK SHA-256: 8a2cadac661b0e7925db787adc661b5679af8b9f314dea55a2b93ead86163f31
- Receipt SHA-256 claim matches actual APK bytes exactly.

## Structural verification
- file(1) identifies Android package (APK)
- APK contains an APK Signing Block
- ZIP integrity: no errors
- classes.dex: OK
- classes2.dex: OK
- AndroidManifest.xml: OK
- resources.arsc: OK

## Current boundary
This proves cloud build/package artifact production, not Android install/runtime behavior and not actual file-recovery capability. The current R&R app is still a Sacrificial Lamb skeleton.

## Next exact proof
Retrieve the persisted APK through the GPOS file road without Owner file shuttling; then, only when installation is desired, hand off the APK to Android and prove launch/runtime separately.
