# JOINT BASKET — UFO FACTORY RAW PASS v0.1 — CURRENT

**Date:** 2026-10-03  
**Status:** 🟢 FACTORY ASSEMBLY + APK BUILD GREEN / 🟡 OWNER INSTALL + VISUAL CHECK PENDING  
**Patient:** Joint Basket v0.2.1  
**Original package:** `com.gpos.jointbasket`  
**Experiment package:** `com.gpos.jointbasketfactory`  
**Original app mutated:** NO

## Current Joint Basket LKG
Fresh phone-side released APK:
- path: `Internal storage/GPOS/APKs/RELEASED/JointBasket/GPOS-Joint-Basket-v0.2.1.apk`
- bytes: 29,082
- SHA-256: `85028f0219b0c185fffa4bed98beb3bb3674a2dcdce95a2329dae3cfb061e043`

## Factory inputs
- CHA: real 512x512 artifact, SHA-256 `4413139E8EBCE5EA9A214747FB9979A935FECC8947E37EDEC7C1F2FE0D0ECE85`; generic, not Joint-Basket-specific.
- Blue Dragon: real `BlueDragon.bdicon.json`, 4,942 bytes, SHA-256 `EDF9F8A7FD794CA9E6255BA0EEDEC0824336CE60200A4F077F925691F7EE6E66`; generic, not Joint-Basket-specific.
- UI Forge: existing Joint Basket v0.2.1 pass from branch `joint-basket-v0.2`; app-specific layout language and static validation.
- UFO: physical assembly of the real inputs into a separate visual experiment.

## Raw factory output
Visible project: `Internal storage/GPOS/Projects/STANDALONE/UFO/JointBasketFactoryPass/v0.1/`

Test APK: `Internal storage/GPOS/APKs/TEST/JointBasketFactoryPass/GPOS-UFO-Joint-Basket-Factory-Raw-v0.1-debug.apk`

APK package: `com.gpos.jointbasketfactory`  
APK bytes: 410,274  
APK SHA-256: `cdf298e2b28d0ff31bf783a64e1030a444d0b34a9930c5de432656d0a07c0c92`

Signing: APK Signature Scheme v2 + v3; one signer. Builder marker: `GPOS_APK_FACTORY_OK`.

## Install handoff
Supervisor v4 receipt: `INSTALL_HANDOFF_OK rel=APKs/PREVIEW_APP/GPOS-UFO-Joint-Basket-Factory-Raw-v0.1-debug.apk`

Staged installer: `Internal storage/GPOS/Downloads/GPOS-GPOS-UFO-Joint-Basket-Factory-Raw-v0.1-debug.apk`

Human Android gate remains: Owner taps Install → Open → visual receipt/screenshot. Do not claim installed/runtime/visual GREEN before Owner confirmation.

## What this proves
This is a RAW FACTORY PASS, not a production redesign and not a functional Joint Basket clone.

It proves the protected Joint Basket LKG can remain untouched while Joint Basket-specific UI Forge structure plus physical CHA and Blue Dragon outputs are combined through UFO and packaged into a separate Android APK.

Current gaps exposed by the real pass:
1. CHA lacks an app-concept → app-specific artwork prompt adapter.
2. Blue Dragon lacks an app-concept → production icon-family/export adapter.
3. UI Forge M7.2.x does not yet emit the native Joint Basket application source tree from a design.
4. UFO connects real outputs; it does not invent missing taste or producer capability.

## Next exact action
Owner installs/opens the separate preview APK and supplies a visual observation/screenshot. GPOS judges the raw spit-out and uses concrete visible defects to define the smallest next factory adapters.

## CREW FIRED
- Gertruda: forced fresh v0.2.1 LKG hashing instead of stale checkpoint trust.
- Jerry: found the existing Joint Basket UI Forge pass and the Supervisor private-vs-visible install-path seam.
- Dobby: preserved original app, assembled exact physical assets, and test-staged the separate APK.
- NDT Guy: separated assembly/build/install handoff/runtime/visual proof layers.
- Chef: kept this as one raw preview APK instead of mutating production logic.
- Marusya: this file is the durable current handoff.

## BONE WATCH
**A first factory pass should expose mismatch, not hide it.** Generic producer outputs can prove the plumbing while simultaneously proving that app-specific prompt/export adapters are the next missing capability.
