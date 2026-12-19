# GPOS Micrathene — C02 recovery and next real build gate

**Date:** 2026-10-25  / **Classification:** Additive project evidence receipt; NOT a replacement for `00_CURRENT/GPOS_MICRATHENE_C02_FACTORY_CURRENT_2026-10-25.md`.

## Mission control: exact scope

Continue the existing Micrathene **S07R corrective C02** for Grandma (Samsung Galaxy S8, Android 9/API28). No S08/S09, no new oven or GitHub, no manual phone ZIP transfer. Protect working S02. Distinct test package `com.gpos.micrathene.s07test`. No install, auto archive, deletion, production signer or release approval.

## Evidence actually checked during this handoff

- Read the canonical C02 current checkpoint, source manifest, previous NAVFIX/routing record, approved production cycle, R-014F continuity and Grandma folder hierarchy from GPOS Library.
- Materialized **only a working-audit copy** of the original C02 ZIP from the canonical project Library. Fresh SHA-256: `0aeff211163eb737f534c46f5aeec19d4ec663241ad042b92512d06efdde9a09` (exact match). `zipfile.testzip()` CRC: PASS; 24 unique entries; all inside `MicratheneBrowser_S07_RECOVERY_Source/`; uncompressed bytes 184113.
- Inspected `build-local.sh` and C02 `AndroidManifest.xml`. Manifest declares Android min/target SDK 28 and exact test package. This is source observation, not native APK compilation.
- Read back existing Supabase Edge Function `gpos-s8-micrathene-s07r-lilbaker-v1`: ACTIVE v7, deployment SHA-256 `3178294a1500c110a2fd1e9996a9eba28e8abe6edd861235cff2f373d67b2eac`. Inspected the actual embedded C02 client: authenticated bounded `/bundle` intake; exact archive pin; existing local oven; APK package inspection; hash-verified copy to Grandma's visible `GPOS/APKs/TEST/Micrathene/`; expressly no installation, release, archive, overwrite or cleanup. Did not expose any device credential.
- Independently executed **existing** `gpos_bakery_artifact_policy.py` via its original test suite `test_gpos_bakery_artifact_policy.py`: **4/4 PASS**, including TEST routing, checksum/collision guard, symlink guard and prevention of installation/RELEASED/ARCHIVE promotion.
- Read-only phone transport evidence: `gpos_s8_hands_v1_devices.enabled=true`, last seen `2026-10-23 23:21:24 UTC`. The last three bounded diagnostic jobs were 2026-10-23 PING/TOOLS/PING. The Hands queue officially accepts only `PING` and `TOOLS`, not an arbitrary remote build. Desktop Commander target was OFFLINE. No phone execution, C02 native compile receipt, installed C02, or C02 Android9 runtime proof was obtained in this handoff.

## Product and departments: truthful state

- Source / Ray-Gertruda lens: **GREEN for identity/provenance only**, original full S07 not falsely asserted recovered.
- Bakery / Jenny-Mario lane: **YELLOW, native first C02 bake pending**; no new relay or branch deployed.
- UI Forge M7.1: prior 4 geometry GREEN and deliberate malformed UI RED remain preserved; not renewed as native proof.
- Ad Shield: Android WebView interception cannot generically guarantee first-party YouTube-ad elimination; product effect remains UNPROVEN.
- Screen-off media: foreground notification plus 30-min bounded wake lock does not guarantee embedded/protected site playback; product effect remains UNPROVEN.
- Art School / Blue Dragon: original icon executable inaccessible; no approved refined MB export; artwork HOLD.
- Donkey / Jerry / NDT Guy / Kirill / Ned / Scammer: previous host policies 80+73 remain documented; phone field QA NOT EXECUTED in this handoff.
- Team Karren: existing artifact shelf mapping code tested; C02 APK inventory on Grandma NOT OBSERVED.
- Farnsworth: no independent Android testing or real checker signoff. Spike/Owner release gate **HOLD**; no signatures fabricated.
- Marusya: this is a subordinate audit receipt; canonical CURRENT authority left unchanged until physical build receipt.

## Exact next work order — single bounded owner-invoked bake

On Grandma's Termux, run **only after checking that a prior C02 native bake has not already completed**:

```bash
mkdir -p "$HOME/GPOS" && curl -fsSL --retry 2 --max-time 45 'https://jovkiokgorpwfblcmyce.supabase.co/functions/v1/gpos-s8-micrathene-s07r-lilbaker-v1/client.py' -o "$HOME/GPOS/GO_MICRATHENE_S07R.py" && printf '%s  %s\n' 'c686602f32ec1f22184eb3fc9799106076ce52679aea89e7e77153511c061fb4' "$HOME/GPOS/GO_MICRATHENE_S07R.py" | sha256sum -c - && python3 "$HOME/GPOS/GO_MICRATHENE_S07R.py"
```

Required receipt: native Android/Termux build log ending with exact APK package inspection, `CANONICAL_GPOS_TEST_APK`, matching APK SHA-256 readback, `APK_NOT_INSTALLED; OWNER_GATE_HOLD`. If compile fails, inspect exact `BUILD_LOG.txt`, repair same C02 only, and apply two-strike rule. Do not blindly rerun or bypass relay. Any C02 APK remains TEST ONLY.

## Post-build acceptance (not yet performed)

On Samsung Galaxy S8 Android 9: open and repeat Go/search; HTTPS direct links; tab switching; ChatGPT; YouTube legitimate playback and observed ads with Shield on/off; third-party advertisement examples and per-site exception; local bookmark/address autocomplete; physical portrait/landscape five-control comfort; media audio with screen locked; notification STOP and 30-minute bound; PiP; battery/temp and accessibility. Original Blue Dragon icon acceptance must be a separate authorized design output before any release claim. Preserve S02 and require all qualified production/Owner gates before release.

## Bone watch / mining findings

1. **BONA FIDE execution boundary:** the Hands diagnostic queue cannot run a native bake; dispatching raw arbitrary commands to the old relay would violate the qualified road. This is a handoff dependency, not permission to grow remote authority.
2. **Source vs product seam:** even freshly verified SHA, CRC, 24 files, API28 manifest and 4 policy tests do not demonstrate Android WebView runtime acceptance.
3. **Artifact routing seam:** test shelf is a verified code contract, but a phone-visible published C02 APK requires an actual native receipt, not a host assertion.

No newly approved Bone, XP, creative final cut, signer signature, or production release recorded.
