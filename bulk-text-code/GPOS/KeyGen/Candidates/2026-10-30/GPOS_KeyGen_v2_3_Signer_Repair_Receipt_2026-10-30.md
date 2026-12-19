# GPOS Key Generator v2.3 — signing mismatch recovery checkpoint

**Evidence:** Owner Grandma Termux screenshot 2026-10-30 local 15:26: `GPOS_V2=SOURCE_PIN_VERIFIED`, `GPOS_ZIP_ALIGN_DEBUG_PASS`, `GPOS_V2_HOLD: STOP: v2 APK signer differs from v1`, `GPOS_V2_LAUNCH_EXIT=69`.

## State
- v2 source pin and native bake path advanced to alignment/signing. The wrapper claimed cert mismatch, but did not display digests and its comparison also fails on empty parser output. Therefore actual cryptographic mismatch is NOT independently proven.
- Old v1 installed application, encrypted signing key backup and its contents were not mutated by the wrapper. v2 signing workspace was cleaned at exit. v2 **unsigned native APK** is expected to remain in the private Lil Baker run location, but its continued presence must be checked on-device.
- No signed v2 APK staged; no Android update installed; RELEASED remains untouched.

## Scoped repair
`GPOS_KeyGen_v2_3_Signer_Repair_NoRebuild.sh` SHA256 `cfa2863d4b9d54500a9bec563b8246975a9825a1c9d0c23c1488cc7c5d810ea2` (4248 bytes) reuses exactly one already-baked unsigned v2 APK. Checks local v1 package/version and v2 package/version, compares v1 APK certificate SHA-256 against the SHA-256 of the DER certificate exported from the *existing* GPOSKEY1 PKCS12 keystore. Does not export the private key, make another signer, recompile v2, install, or touch backup files. If identical, align, sign and verify v2 certificate against v1, copy only to canonical `GPOS/APKs/TEST/KeyGen`, fail on collision. Real signer mismatch, unparseable certs, or multiple unsigned candidates HOLD.

## QA evidence
- Bash syntax parse PASS.
- Local isolated mocked test scenarios: matching signer -> stage PASS; actual signer mismatch -> HOLD/no staged APK; two candidate unsigned APKs -> HOLD/no staged APK. **Mocks are not Android runtime** and no live signer bytes were accessed here.
- Next practical action: Grandma execute the pinned authenticated finish script ONCE. Interpret outcome before further action. Use KeyGen v1 Settings Update only if the phone reports signed-and-staged.

## Crew and standing policy
Jerry: preserve no-download and no-rebuild workflow, clear failure messages. Marusya: do not overwrite v1, installed key, signer or current release. Bone watch candidate: certificate text parsing failure must be discriminated from real signer lineage mismatch before reporting it. No Bone or XP claimed. Owner retains final installation gate.
