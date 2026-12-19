# GPOS FILE INGRESS AUTONOMY — CURRENT — 2026-10-04

**Status:** 🟡 v0.3.3 LAB GREEN / FILE-COURIER RUNTIME PROOF PENDING / REMOTE TRIGGER SOCKET MISSING

## Current proven state
- Universal Finger v0.3.3 is installed on the phone. Installed APK SHA-256: `992c7c8c38dc12e74e4d22f75ffa790cb609695bed452436ce7e78b0fba87a4a`.
- Installed signing certificate SHA-256 remains `83893767887569a19a3d48382db0ab92fcf229e9be679f083aeb33add0ad3d9e`.
- Live six-step regression on installed v0.3.3 returned `status=GREEN`, `code=LAB_GREEN`, `steps=6`.
- v0.3.3 contains fixed deep-link routes only:
  - `gposuf://selftest/lab`
  - `gposuf://selftest/file-ingress`
- File-ingress deep link is hard-bound to `GPOS_FILE_INGRESS_TEST.txt` and SHA-256 `aecaaef65b85ac07e8b9fd827b97b8b994dae9263a39d78f39e88f51f5a1e506`.
- No caller-supplied filename, SHA, coordinate, package, URL, credential, or arbitrary action is accepted by that route.
- Grandma PTT remains the only component holding the private 8790 file-ingress credential; Universal Finger does not hold or expose it.

## Existing specimen
- Test specimen name: `GPOS_FILE_INGRESS_TEST.txt`
- Bytes: 189
- SHA-256: `aecaaef65b85ac07e8b9fd827b97b8b994dae9263a39d78f39e88f51f5a1e506`
- Earlier proof established an exact staged copy under shared Downloads.

## Current exact blocker
The file-courier test itself is ready, but the currently active Grandma Relay50 has no qualified fixed action that invokes `gposuf://selftest/file-ingress` through Android's normal VIEW/deep-link path.

The older `UNIVERSAL_FINGER_SELFTEST_START` action uses `am start` with caller extras and previously failed at Android's UID/security boundary; v0.3.3 intentionally replaced that design with fixed deep links. Do not weaken that repair, revive caller-supplied extras, create a generic shell, or disguise another action as the courier trigger.

Therefore the end-to-end courier test must remain HOLD until either:
1. a qualified bounded Grandma action exists whose only effect is opening the fixed `gposuf://selftest/file-ingress` deep link, or
2. the Owner performs the one fixed deep-link launch manually as the explicit human trigger.

Once triggered, require hard runtime proof before GREEN:
- Universal Finger drives Grandma PTT and the Android picker.
- Exact test specimen is selected.
- Grandma PTT uploads using its private credential to Artifact Ingress :8790.
- Universal Finger writes `FILE_COURIER_GREEN` with the expected SHA and a PTT `✓ SAVED ...` receipt.
- Server-side artifact receipt/hash matches the expected SHA.
- Only after verified downstream success may temporary shared-Downloads staging be removed.

## GPOS DOWNLOAD HYGIENE — OWNER RULE

**Status:** 🟢 STANDARD ROUTINE

Owner rule: the personal Android Downloads folder must not become GPOS long-term storage or a trash bin.

Default GPOS file routine:
1. Prefer dedicated GPOS staging under `Internal storage/GPOS/Downloads/` or another project-owned GPOS path.
2. Use personal Android Downloads only when an Android picker/security boundary genuinely requires it.
3. Any GPOS file temporarily placed in personal Downloads must be exact-name/hash scoped and treated as disposable staging.
4. After a verified downstream receipt/hash proves the handoff succeeded, automatically remove the exact temporary staging copy.
5. Preserve only final/released artifacts in the proper GPOS project/APK/archive location; do not retain duplicate installer/test debris.
6. Never perform broad cleanup, wildcard deletion, or delete unrelated user files.
7. If cleanup cannot be proven safe, leave the file and report HOLD rather than guessing.
