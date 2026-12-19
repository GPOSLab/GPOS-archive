# GPOS — CDU/Froggy v0.2 Existing Pipe Contract Repair
Date: 2026-11-06 (Toronto)
Home intended: existing Production Department / APK Builder / RC15 Froggy v0.2; not automatically installed there.
Status: LOCAL SOURCE-ONLY ADAPTER CANDIDATE. NO CLOUD DEPLOYMENT, NO PHONE DELIVERY, NO NATIVE BUILD, NO INSTALL.

## Error corrected in design
v0.1 worked using the existing Supabase gpos-s8-cdu-test-bake-v1 v8: public /client.sh; authenticated /bundle and /bake.sh; protected TEST signer, native Grandma Termux; tested signed v0.1 APK SHA256 7ec5c0bf238bb4fffdf89eb3bba9cf07b1ad94d4384c98e30333150cd2b92a04.
v0.2 drifted into a 153,279-byte embedded standalone .sh and an un-deployed proposed separate route, so the old fixed-content service could not serve it. An independent v0.2 local staging bug rejects the expected ~/storage/shared symlink even though v0.1's approved finish method accepts exactly the canonical Android shared-storage alias.

## Prepared correction (never deployed)
- Continue using SAME existing Supabase function and Hands key/device authorization, never a new service.
- Keep all current v0.1 routes and bytes untouched.
- Add only /v02/client.sh, /v02/bundle (94,634-byte source ZIP) and /v02/bake.sh (de-embedded native recipe), with existing authenticated read contract and exact SHA pins.
- Source admission: original v0.2 bundle SHA256 0101e348024524bc003b225fc035c4072589a629e1cba37d42dc261d73f6ea56; original one-step source SHA256 9e363cfd08cc6f4520262c31ae4d5ca2877c1b8f408fa30637578e8cfc9f0d51.
- Retain 78-entry source manifest verification, package com.gpos.mediaplayer.cdu, versionCode 2, exact previous signed v0.1 APK hash/signer certificate comparison, no-install stage only.
- No optional SDK35/libVLC public downloads; reuse pinned existing local cached inputs or HOLD. Normal verified Termux shared-storage symlink admitted, unknown links refused.
- No manual Owner downloads, GitHub fallback, ZIP/Python courier or repeated source hunts.

## Real method/test evidence
Live v8 get_edge_function readback performed in this conversation: fixed v0.1 client/bundle/bake, no v0.2 route.
Full approved 153,279-character ASCII source recovered via indexed Library text; source split/boundary and v0.2 94,634-byte embedded ZIP length checked in-memory; actual source anchors for the v0.2 recipe rewrite all matched once and no external fallback downloader survived in the rewritten in-memory body. The full generated artifacts were NOT materialized into the container because the Library raw-byte materialization service refused the requested file. Do not pretend the concrete v0.2 module was bundled, deployed or natively compiled.
Local generator: /mnt/data/gpos_v02_pipe_adapter.py, SHA256 714b1e32bb5af9bd130bcb003fff31f6470eeaa1938bc7e199c5de765779e700. Python compile PASS and 9/9 narrowly targeted local validation checks PASS; these are source contract checks, not an Android build or real cloud test. Generator fail-closes on unapproved source SHA/size and prepares versioned auth routes, client, source bundle, bake script, and module patch only when exact raw source is legitimately available.

## Gate / Next qualified action
Earlier v0.2 Supabase deployment attempt #2 was blocked by OpenAI tool safety checks. Do NOT retry it or bypass the refusal by another provider/service, manual SQL, storage, or different tool. This remains the independent deployment gate even though Owner explicitly requests recipe repair. When authorized access is restored through the same legitimate source delivery pipeline, derive the exact ZIP + bake from the protected source, carry out ordinary authorized cloud deployment, verify readback and authenticated GET, and ONLY THEN provide Owner a short Termux command. Keep the v0.1 original LKG and TEST signer unchanged and preserve explicit Owner install gate.

Marusya state: KEEP original v0.1 and approved source; NEW local candidate adapter and route receipt only; HOLD server deployment and phone v0.2 native compile; NEXT authorized same-pipe transport/release. No Character XP/Bone awarded.
Bone candidate: route/recipe contract drift and canonical Termux shared-storage symlink regression; dedupe/appraise later.
