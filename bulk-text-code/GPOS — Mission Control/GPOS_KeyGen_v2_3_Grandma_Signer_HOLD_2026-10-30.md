# GPOS KeyGen v2.3 — Grandma native bake signer HOLD

**Date:** 2026-10-30, Owner phone screenshot at 15:02 local (Toronto). **Workstream:** existing KeyGen / Lil Baker. **Status:** 🟢 SOURCE verified; 🟢 native compilation reached sign/verify step; 🔴 signer equality gate triggered; 🟣 install/release HOLD.

## Observed real device output
```
GPOS_V2=SOURCE_PIN_VERIFIED; BAKING_ON_GRANDMA
GPOS_ZIPALIGN_DEBUG_PASS
GPOS_V2_HOLD: STOP: v2 APK signer differs from v1
GPOS_V2_LAUNCH_EXIT=69
```
Owner screenshot `Screenshot_20261030-150212_Termux.jpg`. This is real S8 Termux evidence, not synthetic lab confirmation. Native unsigned assembly and an APK signature verification sequence ran far enough to reach the equality stop; no test APK was staged or installed. The wrapper's trap removes its temporary signed candidate.

## Existing wrapper contract
`GPOS_KeyGen_v2_3_One_Bun_Grandma_ShelfRoute_FIX01.sh`, pinned SHA-256 `c679c1b68d5d87dd152e968b8e0c7ed6463e5a275a987563c2851c11c6b43a11`. Uses local v1 APK `~/GPOS/LilBaker_KeyGen/runs/PERMANENT_gyk9wfnp/native-out/GPOS_KeyGen_PERMANENT_v1_SIGNED.apk` and existing `~/GPOS/KeyGen_Signer_Custody/GPOSKEY1_RELEASE_v1.p12`, alias `GPOSKEY1`. Both APKs are verified by `apksigner --min-sdk-version 28 --print-certs`, then `sed` extracts signer #1 SHA-256 fingerprints and compares. Failure may be a true mismatch or an extraction/missing-value discrepancy; raw fingerprints are not in the screenshot. Crucial separate identity: the in-app `gpos-keygen` permanent signing certificate `73b94ee9...` is NOT the Android APK signing certificate.

## Current limits and safe next action
Do not bypass signer gate, mint a replacement key, sign with the in-app key, uninstall v1, overwrite the protected APK, or install v2. Existing v1, signer, backups and release gates are protected. Next: one read-only on-device comparison of **(a)** archived v1 APK certificate, **(b)** local GPOSKEY1 PKCS12 public certificate fingerprint, **(c)** actual installed app APK fingerprint if Android 9 grants access. Print only public hashes, never passwords/private-key bytes or device token. Reconcile exact mismatch, then separately gate any rerun. No additional cloud deployment in this batch.

**GPOS:** 🟠 actual sign equality seam, restrict and diagnose. **DM:** Agree; independently verify installed-app identity and certificate parser before another bake. **Jerry:** rename generic error to specific mismatch vs parse failure after verified root cause. **Marusya:** Current signer HOLD, v2.3 not signed-and-staged. **Dobby/Gertruda/Bone Smuggler:** candidate reuse — check 3-way certificate identity before compiling; not awarded as Bone/XP.
