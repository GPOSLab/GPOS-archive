# GPOS Micrathene S07R — Grandma visible APK routing correction
Date: 2026-10-25. Status: DELIVERY RULE CORRECTED, PHONE COPY UNVERIFIED.

## Defect
A native S07R test APK was built and debug-signed in Termux at
`~/GPOS/Micrathene/LocalBuilds/S07R-R01.Zr83DX91/Micrathene-Local-S07R-R01-DEBUG.apk`.
The launcher initially looked in LilBaker/Runs (incorrectly), and the output was not promoted to the canonical user-visible shelf. These are packaging/handoff mistakes, not reported Android compilation defects.

## Governing folder authority
`GPOS_GRANDMA_PHONE_FOLDER_HIERARCHY_CURRENT.md` (2026-10-03):
- Shared visible root: `Internal storage/GPOS/`
- Debug/test APKs: `Internal storage/GPOS/APKs/TEST/<ProjectName>/`
- Approved S07R destination: `Internal storage/GPOS/APKs/TEST/Micrathene/`
- Release artifacts only after separate stage-13 and Owner gate.
- Do not put ordinary production artifacts in root Android Downloads.

## Actual reported APK
Android 9 phone run reports build/sign/badging checks passed:
- SHA-256 `575be56bc576b5616a5dba8a6596215e92aa6901b84e772863b0cd9ff6763c89`
- Package ID `com.gpos.micrathene.s07test`
- No installation; installed S02 protected.

## Repair applied to additive S07R Lil Baker relay
`gpos-s8-micrathene-s07r-lilbaker-v1`, version 4, ACTIVE; deployment SHA-256
`9d9023b9aaad0e5c705d7dd17e60a92c34e6731f914e411c3369bebff7e4135b`.
Readback confirms the native build receipt now checks the real LocalBuilds path, then verifies package identity and hash, copies to user-visible `GPOS/APKs/TEST/Micrathene/` using a hash-based filename, refuses overwrite collisions, and checks destination SHA-256. It never installs an APK. The source archive/bake-script pins and S02 endpoint remain unchanged.

## Critical present-state limitation
Relay v4 affects **future executions only**. The existing APK has NOT been verified as copied into shared storage; do not claim it is there until the on-phone copy command succeeds. Do NOT rebuild it just to perform a copy. Source remains a reconstructed S07R TEST candidate, not original S07.

## Follow-up
Copy the **existing** exact APK from private LocalBuilds to the shared GPOS test shelf using SHA-256 verification, non-overwrite, no install. Owner supplies/observes Termux copy confirmation; independent runtime qualification still HOLD. Do not repeat this misplaced-artifact defect in other GPOS builds.
