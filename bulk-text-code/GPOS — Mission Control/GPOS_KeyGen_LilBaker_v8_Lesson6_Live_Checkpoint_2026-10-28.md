# GPOS — KeyGen / Lil Baker | Lesson 6 real live correction

**October 28, 2026 · Marusya checkpoint**

## 🍺 In beer English

The bakery kept using an old recipe that we had already proved would jam the bottle-alignment machine. **The existing online Lil Baker source-delivery service has now been repaired, from v7 to v8.** The recipe and its delivery checker were updated together, and the live service readback matched the expected source.

**This does not install or update the KeyGen application on Grandma.** The phone's working LAB06 stays untouched. It does not prove the final protected-key-to-Android-signing test.

## Evidence

| Item | Grounded result |
|---|---|
| Existing service | `gpos-s8-keygen-lilbaker-v1` |
| Before | ACTIVE v7 |
| After | ACTIVE v8, independently read back |
| Old builder SHA256 | `8a36f8fdb705633b68e05bfa40798455a50b6c0d9591944e06fecc4bf2f61f9e` |
| New builder SHA256 | `bf9d43f06941ea02d87116cd65159bd45f2c84365640a7c0265fdd99f613ea0d` |
| Old delivery client SHA256 | `d8bfe50d42d29192fac191c9bf9a0f670b87b05553c92488dd02335b7ed319e1` |
| New delivery client SHA256 | `55273dec29dd9073e8988931b7062db23d59010ac464bc399673d4072b9f2165` |
| New full `index.ts` SHA256 | `23150994f7b117de2c66d7ab7540c7a937516472e57f0e58f44f4d147530de0e` |
| Original source commit pin | `d03750cb2c6ee2433bb88bd8c1c33dd1872a1ea3` |
| Original icon SHA256 | `ba5561c4983430c27323d9f5d7a242631943fb9eee10eac6f9a70e1fe5aa806a` |

The provider deployment additionally returned SHA256 `bb78d2fa89340ea2f522fcc92587b1d4145c9b5427d18b3d7a8b8d7d64b98492` for its own deployment representation; do **not** confuse that with the `index.ts` hash.

## Actual work and crew-method boundaries

**Gertruda / Dobby:** recovered the real online v7 recipe and exact source pins. **Jenny / Lil Baker:** corrected `zipalign -f 4` to `-f -p 4`, Android 9 official `apksigner` verification, binary-manifest SDK checks, and valid v2-or-v3 acceptance. The authenticated existing delivery client now permits exact recognized v7 → v8 recipe migration without deleting its older allowlist.

**Donkey / Farnsworth / Karren methods:** live before-and-after hash admission, source serialization round-trip, exact original auth/custody anchors and eight pinned recipe components; a separate second live readback confirmed `ACTIVE v8`. These are tool-backed checks, **not independent humans or native Android field tests**.

**Marusya:** Existing LAB06 `0.6-shared-form-lab` and original signers are preserved. v7 source version remains identified by the provider deployment history; exact v7 rollback bytes were not separately exported to an independent archive in this turn. Keep this recovery limitation visible.

**Spike:** no new permanent key, APK install, release, phone command, GitHub workflow or user Python download. All relevant Owner HOLDs remain.

## What is still unfinished

The tested v8 service is the older **LAB04 remote recipe**, not an update to **LAB06** on Grandma. Official physical Android9 signing through the new `GPOSKEY1` recovery-to-Lil-Baker bridge is still unproven. The cloud source readback proves deployed bytes, **not** a successful authenticated phone delivery, native build or APK install. Do not force another downloaded `.py` script on the Owner.

## Next action

GPOS should use one qualified authorized isolated Android runner, if available, to check the authenticated v8 delivery contract and one disposable protected-key Android signing pass. If no such runner is available, HOLD and preserve the current good installation. Do not return to GitHub without specific Owner authorization.

**GPOS opinion:** GREEN for live source correction, YELLOW for native sign readiness.  
**Independent DM opinion:** YELLOW — genuine integration progress, but still not a completed KeyGen.  
**BONE WATCH:** Older correct hashes can belong to wrong recipes; also, a repaired recipe must ship with updated delivery identity pins. Candidate learning only, no invented Bone or XP.
