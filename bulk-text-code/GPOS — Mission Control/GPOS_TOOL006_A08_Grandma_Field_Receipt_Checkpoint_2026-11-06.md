# GPOS / TOOL006 / A08-A09 — Grandma real `gpos status` evidence intake
**As of:** 2026-11-06 America/Toronto (phone screenshot 22:10 local; recorded command 2026-11-07T03:09:52Z)
**Status:** 🟢 screenshot-transcribed field receipt SHA matches original observed 64-hex digest; 🟢 14/14 focused offline intake checks; 🟠 newer November 6 RouteGuard source unavailable for byte-level merge; 🟣 phone deployment, broader worker authorization, Froggy build/sign/install remain unchanged Owner gates.

## My English
Grandma ran a working `gpos status` function in Termux and printed `PIN_MATCH` for original Hands client and original CDU v0.1 bakery. We recovered the visible receipt text from the Owner's screenshot, reconstructed its exact UTF-8 LF bytes, and independently recomputed the screenshot's recorded SHA-256. TOOL006's original Oct25/RC01 local admission method and the new bounded A08 evidence method both accepted this one status event when invoked in an isolated Linux test. This is NOT authenticated phone-to-host delivery and NOT native TOOL006 execution on the phone.

## Exact evidence
- Owner screenshot `Screenshot_20261106-221006_Termux.jpg` (provided in current conversation; do not claim direct Termux filesystem access).
- Receipt file as shown: `/data/data/com.termux/files/usr/tmp/GPOS_STATUS_s7n3qgCD` (phone-only pathname, not accessible to this container).
- Screenshot transcribed receipt SHA-256, independently recomputed: `860b9b7a43901c4d456c38adcea92b32415b6a229ec0d2575fa10f2d9daf3097`.
- Observable fields: `hands_client=PIN_MATCH`, `cdu_v01_bake=PIN_MATCH`, `selected_method=EXISTING_COMPONENT_SHA256_CHECK`, `tool006_native_dispatch=NOT_RUN`, `froggy_v02_build=NOT_RUN`, `signing=NOT_RUN`, `installation=NOT_RUN`, `verdict=GREEN_READ_ONLY_COMPONENT_VERIFICATION`.
- Protected Oct25 TOOL006 archive SHA-256 `611bc27d8f816dee24fa185f51fd2dd4a4f91e05822f1c5df8f21a83ff96b769`, 82 entries, CRC PASS and unchanged.
- Previous RC01 adapter frontdoor SHA-256 `dca337a6f5c1755b3783feabbedde9a68e2861cda94e2bd8bbca13f218c2f644`, retained in disposable local copy; **not** newer Nov06 RouteGuard.
- New bounded A08 read-only evidence method SHA-256 `31032fa36e84ea6ff559c079d27dc0c457493797a2559ace7c3325214f196ddc`.
- Actual execution: original RC01 `admit('gpos status')` called locally, then A08 method verified the screenshot-transcribed SHA-pinned receipt. Fourteen focused unittest cases PASS. Fail cases: hash mismatch, malformed pin, semantic forgery even with a matching recomputed digest, duplicate field, wrong command, invalid timestamp, missing LF, symlink, missing file, too-large input. No network, no devices remotely controlled.

## Distinctions and protection
`SCREENSHOT_HASH_REPRODUCED` does not prove an authenticated transport, a native TOOL006 process on ARM, independently executed AI character/Fairy agents, an installed current RC1 controller, or a v0.2 player APK. Do not use the older Oct25 Slice03 as current or convert its source-only method into a second factory. Unavailable current Nov06 RouteGuard bytes means byte-level reconciliation is **HOLD** rather than imagined. The active old CDU source shelf remains tied to v0.1 and the prior blocked cloud deployment cannot be retried or bypassed.

## Marusya / NEXT
KEEP original phone Hands, Lil Baker, CDU v0.1 signer, October TOOL006 original, newer RC1 known receipts, current Froggy RC15 workcard. NEW additive offline evidence method + exact screenshot-hash witness. NO current authoritative home or device altered. NEXT: recover exact current Nov06 TOOL006 RC1 source under existing authorized source/transport route, then integrate only the A08 verification method with its native admission/receipt postcondition and qualify an actual phone worker connection. No more `gpos status` loops or Owner manual ZIP courier. If current RC1 bytes/host aren't available, return HOLD, not a duplicate controller.

## 🦴 BONE WATCH / MINING FINDINGS
Candidate: an Owner-observed field receipt can be independently byte-verified from a screenshot containing all content and its hash, but this does not grant execution authenticity or cross-host identity. Separate A08 evidence acceptance from native worker execution and route permissions. Dedupe/appraisal pending. No new Bone or XP.
