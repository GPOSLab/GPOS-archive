# TOOL002 --- ANDROID READINESS ACCESSORY PACK --- 13 ACCESSORIES

**Parent tool:** TOOL002 --- Android Readiness Inspector\
**Purpose:** Extend TOOL002 from static Android-project inspection into
clearly separated preflight, build, deployment, device-evidence, and
receipt checks.\
**Critical rule:** **STATIC PASS ≠ BUILD PASS ≠ APK PASS ≠ INSTALL PASS
≠ DEVICE PASS ≠ FUNCTION PASS.**

------------------------------------------------------------------------

## T2-A01 --- USB / ADB Probe

Checks: - Physical USB connection present - `adb` available - Device
appears in `adb devices` - Authorization state is `device`, not
`unauthorized`/`offline` - Intended device identified - Connection
remains stable during a short recheck

Record: Device: Serial: ADB state: Connection: Result: PASS / FAIL /
HOLD

------------------------------------------------------------------------

## T2-A02 --- Developer-Mode Checker

Checks: - Developer options enabled - USB debugging enabled - Device
authorization accepted - Relevant USB mode/settings identified - Any
OEM/device-specific restriction recorded

**Rule:** Do not infer settings merely because the phone once connected.

Result: Evidence: Required Owner action:

------------------------------------------------------------------------

## T2-A03 --- Android Toolchain Gauge

Inventory: - Java/JDK path and version - Gradle wrapper
presence/version - Android Gradle Plugin version - Android SDK path -
compileSdk - targetSdk - minSdk - required platform installed - required
build-tools installed - environment/path conflicts

Compatibility result: Missing component: Result: READY / DEGRADED /
BLOCKED

------------------------------------------------------------------------

## T2-A04 --- Project Anatomy Scanner

Verify actual project structure: - `settings.gradle` /
`settings.gradle.kts` - root build file - Gradle wrapper - `app/`
module - app build file - `AndroidManifest.xml` - Java/Kotlin source -
`res/` - package/applicationId relationship - expected
receivers/services/activities where applicable

**Rule:** Inspect actual artifact; never infer project completeness from
ZIP filename.

Result: Missing/unusual items: Evidence:

------------------------------------------------------------------------

## T2-A05 --- Dependency Preflight

Check: - Dependency declarations parse - Repositories are defined -
Required local files/libraries exist - Plugin/dependency versions are
compatible enough to attempt build - Offline/network-sensitive
dependencies identified - Obvious duplicate/conflict conditions flagged

Result: CLEAR / WARNING / BLOCKED Notes:

------------------------------------------------------------------------

## T2-A06 --- Clean-Build Adapter

Controlled sequence: 1. Record source fingerprint. 2. Preserve
known-good source. 3. Run appropriate clean operation. 4. Run intended
assemble/build task. 5. Capture exit code. 6. Capture first material
error if failed. 7. Do not confuse stale output APK with newly produced
APK.

Build command: Exit: Duration: Result: PASS / FAIL

------------------------------------------------------------------------

## T2-A07 --- APK Locator & Tagger

After successful build: - Locate produced APK(s) - Identify
debug/release/variant - Record filename - Record size - SHA-256 -
package/applicationId if verified - versionName/versionCode if
verified - build timestamp

**Rule:** Never say "the APK" when multiple candidates remain
unresolved.

APK identity: Result: VERIFIED / AMBIGUOUS / NONE

------------------------------------------------------------------------

## T2-A08 --- Install / Upgrade Probe

Check: - Intended device selected - Existing package presence - Install
vs update path - Signing compatibility - versionCode downgrade
conflict - package-name conflict - install command result - app appears
installed afterward

Result: PASS / FAIL / HOLD Failure category: Evidence:

------------------------------------------------------------------------

## T2-A09 --- Permission Inspector

Compare: - Manifest-declared permissions - Android-version
requirements - Runtime-granted state - Notification permission/state -
Alarm/scheduling-related restrictions when applicable -
Battery/background restrictions when materially relevant

**Rule:** Declared permission ≠ granted permission.

Result: Blocked capability: Owner action if required:

------------------------------------------------------------------------

## T2-A10 --- Logcat Catch Bucket

For crash/device failure: - Clear or timestamp boundary before test when
appropriate - Reproduce one controlled failure - Capture bounded
relevant log window - Record package/process - Preserve exception/error
text - Avoid dumping irrelevant giant logs into diagnosis

Build ID: Action: Time: Relevant log: Suspected layer: Result:

------------------------------------------------------------------------

## T2-A11 --- Notification Test Plug

Controlled proof chain: 1. Confirm intended build. 2. Confirm
notification permission/state. 3. Create a short-delay test reminder. 4.
Record expected trigger time. 5. Allow app to enter realistic state. 6.
Observe delivery. 7. Test notification interaction. 8. Record actual
time/result.

Expected: Actual: Delivery delta: Interaction: Result: PASS / FAIL /
INCONCLUSIVE

------------------------------------------------------------------------

## T2-A12 --- Reboot Survival Plug

Controlled qualification: 1. Create a future test reminder/state. 2.
Record it before reboot. 3. Reboot device. 4. Confirm app/device
recovery. 5. Verify scheduled state is reconstructed/preserved as
designed. 6. Observe eventual trigger where practical. 7. Record
evidence.

**Rule:** Use when reboot behavior is in project scope; not required on
every development build.

Result: Evidence: Failure:

------------------------------------------------------------------------

## T2-A13 --- Readiness Receipt

Produce separate evidence states:

  Layer                       Status    Evidence
  --------------------------- --------- ----------
  Static project inspection   UNKNOWN   
  Toolchain readiness         UNKNOWN   
  Clean build                 UNKNOWN   
  APK produced/identified     UNKNOWN   
  Install/update              UNKNOWN   
  Device launch               UNKNOWN   
  Permissions                 UNKNOWN   
  Core function               UNKNOWN   
  Notification delivery       UNKNOWN   
  Reboot survival             UNKNOWN   

Allowed status: **PASS / FAIL / NOT TESTED / NOT APPLICABLE /
INCONCLUSIVE**

**Final wording must name the layer.**\
Examples: - "Static inspection PASS; build NOT TESTED." - "Build PASS;
device function NOT YET PROVEN." - "Notification device test PASS on
this build/device."

Never collapse all layers into an unqualified "TOOL002 PASS."

------------------------------------------------------------------------

# Operating Sequence

**A01/A02 → A03 → A04/A05 → A06 → A07 → A08 → A09 → A10 if failure → A11
→ A12 when qualification requires → A13**

# Boundaries

-   These are accessories to TOOL002, not new numbered tools.
-   TOOL002 does not claim device proof from source inspection.
-   TOOL002 does not modify application behavior merely to force a PASS.
-   Owner-required laptop/phone actions must state exactly what to do,
    why, what evidence to return, and what happens next.
-   Unknown remains UNKNOWN.
-   Preserve artifacts and evidence before destructive troubleshooting.
-   **RUSH SLOWLY.**
