# GPOS UNIVERSAL FINGER v0.3.4 — FACTORY HAND RC BUILD CHECKPOINT

**Status:** 🟢 SOURCE RC BUILT / 🟢 STATIC DIRTY THIRTEEN 13/13 / 🟡 SAME-SIGNER APK BUILD + PHONE INSTALL HANDOFF PENDING / 🟠 WINDOWS EXECUTION SOCKET NOT YET QUALIFIED

## Build intent
Upgrade Universal Finger without broadening it into a generic remote-control shell. v0.3.4 adds exactly one new fixed route:

`gposuf://factory/f1-worker2-repair`

It accepts no query, fragment, user-info, port, filename, URL, path, command, hash, or other caller-supplied execution parameter.

## Fixed payload
- Name: `GPOS_F1_WORKER2_REPAIR.cmd`
- Bytes: 26255
- SHA-256: `ff1efd5ec81d5702b9f1d94428d7fbcac1f7a667e0fd178162e028c204687530`
- APK asset path: `assets/factory/GPOS_F1_WORKER2_REPAIR.cmd`
- Staging: Android MediaStore under `Downloads/GPOS_Factory/`
- Staging cleanup: exact returned MediaStore URI only; stale exact-name cleanup is restricted to files owned by this package.

The payload is sensitive because it contains a scoped worker credential. The checkpoint records its hash only and does not reproduce its contents.

## Runtime route implemented
`fixed deep link -> verify embedded payload SHA -> exact MediaStore stage -> Universal Finger accessibility -> Grandma PTT SEND FILE TO GPOS -> DocumentsUI Downloads/GPOS_Factory -> exact file -> PTT SAVED receipt -> exact phone staging cleanup`

After the authenticated file courier succeeds, v0.3.4 intentionally records:
`FACTORY_WINDOWS_EXECUTION_PENDING`

That is not a defect in truth handling: the current GPOS environment still has no qualified fixed Windows execution socket for this payload. v0.3.4 does not invent a generic shell or fake execution.

## Dirty Thirteen
- 🟢 `01_PREDECESSOR_MANIFEST_16_OF_16` — v0.3.3 full manifest validates 16/16 files
- 🟢 `02_PRESERVED_CORE_RESOURCES` — unmodified predecessor files remain byte-identical; exceptions are explicit v0.3.4 patch set
- 🟢 `03_VERSION_IDENTITY` — versionCode=7 versionName=0.3.4 output=v0.3.4
- 🟢 `04_MANIFEST_XML_WELL_FORMED` — AndroidManifest.xml parses as XML
- 🟢 `05_NO_INTERNET_PERMISSION` — INTERNET permission remains absent
- 🟢 `06_FIXED_DEEPLINK_ROUTES` — lab + file-ingress preserved; one fixed factory route added
- 🟢 `07_URI_PARAMETER_FAIL_CLOSED` — query/fragment/userinfo/port rejected
- 🟢 `08_EXACT_REPAIR_HASH_BOUND` — embedded payload exact SHA-256 and filename are hard-bound
- 🟢 `09_NO_GENERIC_EXECUTOR` — Finger source adds no shell/process execution primitive
- 🟢 `10_BOUNDED_MEDIASTORE_STAGING` — repair asset staged only through bounded MediaStore Downloads/GPOS_Factory
- 🟢 `11_EXACT_CLEANUP_GUARD` — cleanup requires MediaStore content URI; stale cleanup restricted to app-owned exact identity
- 🟢 `12_COURIER_ALLOWLIST_NARROW` — courier limited to Grandma PTT + DocumentsUI and fixed UI labels
- 🟢 `13_WINDOWS_EXECUTION_TRUTH_GATE` — delivery can go GREEN; overall factory route remains HOLD until a real Windows executor exists

Result: **13/13 PASS**.

## Source artifact
- ZIP: `GPOS_Universal_Finger_v0.3.4_FactoryHand_SOURCE.zip`
- ZIP SHA-256: `d1b8c21851ef89d86ec6507601140b59a4b25e9caf8bb79b14f4c604cfb23156`
- Hash manifest: `UF_v034_source_manifest.json`

## APK/signing boundary
The installed v0.3.3 must be updated with the same signing identity. The matching private signing key remains on Grandma under the existing GPOS APK Builder and is not present in this build container. Therefore this checkpoint does **not** mislabel a differently signed local/cloud APK as an Android update.

Final phone build must use the existing GPOS APK Builder/signing identity, then the normal Android Update/Install confirmation is the only intended Owner gate for the Finger upgrade.
