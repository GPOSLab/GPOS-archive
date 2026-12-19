# TOOL004 --- Reminder Over-Ready Accessory Pack

**Project:** Reminder\
**Active master:** v0.3 working phone prototype (Owner-confirmed)\
**Purpose:** 13 bounded accessories supporting TOOL004 without creating
new numbered tools.\
**Rule:** Working functionality is protected. Frozen design is
preserved. Unknown facts remain UNKNOWN until evidenced.

------------------------------------------------------------------------

## A01 --- Source Fingerprint

**Purpose:** Prevent source/version confusion.

Record before modification: - Project/version label: - Source
location: - Source archive filename: - SHA-256: - Android
applicationId: - versionName: - versionCode: - Gradle/AGP versions: -
Key source/resource tree: - Build timestamp: - Evidence linking source
to installed working build: - Status: UNKNOWN / MATCHED / MISMATCHED

**Gate:** No design transplant until source identity is sufficiently
established.

------------------------------------------------------------------------

## A02 --- Known-Good Snapshot

**Purpose:** Preserve an untouched rollback baseline.

Before serious modification: - Copy/ZIP original source. - Record
SHA-256. - Mark READ-ONLY / DO NOT MODIFY. - Record date/time and reason
for snapshot. - Record whether it is actually device-proven or merely
source-preserved.

Snapshot ID: Hash: Device-proven?: Notes:

------------------------------------------------------------------------

## A03 --- Frozen-Design Delta Sheet

**Purpose:** Enforce FROZEN BASELINE + AUTHORIZED DELTA.

**Frozen baseline:** current Owner-approved Reminder notebook/calendar
design.

Authorized deltas: 1. Transplant frozen design onto working Reminder. 2.
Preserve working reminder mechanics. 3. Add gradual mouse emergence:
hole → nose → head → partial body → full mouse. 4. Any later delta
requires explicit Owner authorization.

Unrelated layout/style changes: **NOT AUTHORIZED**.

For each change: - Element: - Baseline state: - Authorized new state: -
Exact controlling file/component: - Acceptance evidence: - PASS / FAIL /
HOLD

------------------------------------------------------------------------

## A04 --- Logic No-Touch Map

**Purpose:** Separate working mechanics from visual work.

Protect unless a functional defect requires an evidenced change: -
Reminder persistence/database - Alarm/scheduling logic - Notification
posting - Overlay/escalation timing - Boot/reboot rescheduling -
Permission handling - Calendar/date calculations - Oi Mate toggle
behavior - Existing proven navigation/function paths

For every touched protected file: - Why was touch unavoidable? -
Functional behavior before: - Functional behavior after: - Regression
evidence: - Owner authorization if scope expanded:

------------------------------------------------------------------------

## A05 --- UI Ownership Map

**Purpose:** Map each visible feature to deterministic Android
implementation.

  ---------------------------------------------------------------------------------------------------
  UI element          Screen       File/resource/component   Geometry/style   Change      Verified
                                                             owner            needed?     
  ------------------- ------------ ------------------------- ---------------- ----------- -----------
  Notebook            Calendar     TBD                       TBD              Yes         No
  paper/rules                                                                             

  Red margin          Calendar     TBD                       TBD              Yes         No

  Spiral/header area  Calendar     TBD                       TBD              Yes         No

  Month/year controls Calendar     TBD                       TBD              Yes         No

  Calendar grid       Calendar     TBD                       TBD              Yes         No

  Handwritten entries Calendar     TBD                       TBD              Yes         No

  Unfinished basket   Calendar     TBD                       TBD              Yes         No
  row                                                                                     

  Red + button        Calendar     TBD                       TBD              Yes         No

  Bottom navigation   Calendar     TBD                       TBD              Yes         No

  Mouse/hole/bubble   Overlay/UI   TBD                       TBD              Yes         No
  ---------------------------------------------------------------------------------------------------

**Rule:** Fill from actual source inspection; never guess ownership.

------------------------------------------------------------------------

## A06 --- Regression Card

**Purpose:** Fast functional check after each meaningful build.

-   [ ] App installs/updates successfully
-   [ ] App launches
-   [ ] Calendar opens correct month
-   [ ] Month/year navigation works
-   [ ] Day selection works
-   [ ] Reminder can be created
-   [ ] Reminder persists after app close/reopen
-   [ ] Notification arrives at expected time
-   [ ] Notification tap opens intended destination
-   [ ] Oi Mate toggle behaves correctly
-   [ ] Mouse escalation/overlay behaves correctly
-   [ ] Unfinished/task behavior remains functional
-   [ ] Reboot/reschedule behavior passes when that test is due
-   [ ] No new crash/ANR/obvious permission regression

Result: Build ID: Failures: Evidence:

------------------------------------------------------------------------

## A07 --- Mouse Stage Card

**Purpose:** Make gradual emergence deterministic.

Target progression: 0. Mouse hidden; mouse hole may be visible if design
requires. 1. Nose only. 2. Nose + partial face/head. 3. Head + partial
upper body. 4. More body emerging from same hole. 5. Full mouse.

Rules: - Must read as ONE mouse physically emerging. - No teleporting
between unrelated assets during emergence. - Timing/state changes must
be deterministic and testable. - Existing escalation behavior is
preserved unless explicitly changed. - Preview mode may use compressed
timing without changing production timing.

For each stage record: - Trigger/time: - Asset/state: -
Position/anchor: - Visibility/clipping: - Transition: - PASS / FAIL

------------------------------------------------------------------------

## A08 --- Build Receipt

**Purpose:** Eliminate "which APK/source did we test?"

Build ID: Source Fingerprint ID: Source hash: Git/commit if applicable:
versionName: versionCode: Build variant: APK filename: APK SHA-256:
Build timestamp: Changes since previous build: Build result: Installed
on device?: Regression Card result: Known defects: Owner status:

------------------------------------------------------------------------

## A09 --- Phone Test Card

**Purpose:** Standard physical-device proof.

-   [ ] Confirm intended APK/build ID
-   [ ] Install/update
-   [ ] Launch
-   [ ] Check required Android permissions/settings
-   [ ] Open calendar
-   [ ] Create test reminder
-   [ ] Close/reopen app and confirm persistence
-   [ ] Wait for notification
-   [ ] Test notification interaction
-   [ ] Observe mouse stages
-   [ ] Check navigation and unfinished/task area
-   [ ] Capture any mismatch with screenshot + build ID
-   [ ] Reboot test when scheduled for qualification

Phone/device: Android version: Build ID: Result: Evidence:

------------------------------------------------------------------------

## A10 --- Failure Capture Envelope

**Purpose:** Feed useful evidence to WHEEEEE instead of relying on
memory.

When failure occurs, capture: - Build ID - Exact screen/state - Exact
action immediately before failure - Expected behavior - Actual
behavior - Screenshot/screen recording if useful - Error text verbatim -
Relevant log excerpt if available - Reproducible? YES / NO / UNKNOWN -
First occurrence time - Does last known-good build reproduce it? -
Suspected layer: UI / logic / Android permission / build / device /
unknown

**Rule:** Capture first; diagnose second.

------------------------------------------------------------------------

## A11 --- Rollback Handle

**Purpose:** Return safely to last known-good state.

Last known-good Snapshot ID: Hash: Last known-good Build ID: APK hash:
Known-good test evidence:

Rollback sequence: 1. Stop further edits. 2. Preserve failing
source/build as evidence. 3. Restore known-good snapshot. 4. Verify
restored hash. 5. Build/install if needed. 6. Run minimum Regression
Card. 7. Record recovery result. 8. Resume only from an evidenced repair
plan.

------------------------------------------------------------------------

## A12 --- Owner Acceptance Card

**Purpose:** Technical PASS does not equal Owner acceptance.

Owner checks: - \[ \] Reminder still works - \[ \] Frozen
notebook/calendar design is matched closely enough - \[ \] No
unauthorized redesign - \[ \] Calendar geometry feels correct - \[ \]
Typography is correct - \[ \] Bottom navigation is correct - \[ \]
Basket/unfinished area is correct - \[ \] Mouse emerges naturally from
the hole - \[ \] Mouse behavior is useful rather than annoying - \[ \]
Overall phone experience is accepted

Owner verdict: - ACCEPT - RETRY-DELTA - HOLD

Owner notes:

------------------------------------------------------------------------

## A13 --- Release Bag & Tag

**Purpose:** Make the accepted Reminder reconstructable later.

Final release package should contain or reference: - Final source ZIP -
Source SHA-256 - Final APK - APK SHA-256 - Build Receipt - Source
Fingerprint - Frozen-design reference - Final authorized Delta Sheet -
Final Regression Card - Final Phone Test Card - Owner Acceptance Card -
Known limitations - Recovery/rollback reference - Release/version label

Release label: Date: Status: Library location: Final integrity check:
Owner acceptance:

------------------------------------------------------------------------

# Operating Order

**IDENTIFY SOURCE → A01 → A02 → A03/A04/A05 → MODIFY → BUILD → A08 → A06
→ A09 → A10 IF FAILURE → A11 IF ROLLBACK NEEDED → A12 → A13**

A07 runs specifically through mouse implementation/testing.

# Anti-expansion rule

These are accessories attached primarily to TOOL004. They do **not**
create TOOL006--TOOL018, new departments, new authority, or automatic
approval. Empty fields remain empty until real evidence exists.
