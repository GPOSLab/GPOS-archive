# GPOS / Grandma Hands v0.3 — S9 Stage 6c field pass / Marusya checkpoint

Date: 2026-11-16, Toronto. Existing home: `/GPOS/Tool Room/Grandma Hands/`.

## Practical result
Owner supplied Termux screenshot at approximately 01:29 Toronto time showing the previously authorized private staging command completed with the exact receipt `S9_HANDS_V03_STAGED_ONLY_NO_SERVER`, followed by a shell prompt. This is physical S9-reported staging proof, not independent file reads from S9 or an executed local server. Original script checked signed GPOS Core delivery of the 14,127-byte ZIP SHA-256 `62f80820db0f96522d48ce05467c07a9051332d512b21c8a94814380dfd11caf`, ZIP CRC/manifest/entry hashes, then used exclusive private no-overwrite file creation under `~/GPOS/LocalTools/Hands_v0_3/`.

Original sources staged by that checked script: `hands_panel_v0_3.py` SHA256 `41501f85a4343151ab8109f198a583899a71bf13cea20620c6608d1fb71ddcd2`; `gpos_files_v1_1.py` SHA256 `f3f961ca253c65f66c10bf0a30297397ec1abb940aecf371447247e83172e57e`; `voice_controls_v0_2.js` SHA256 `af0ac21b2dbbd019b1a91b1d085025cf1c9a8253318a88189dd8fcf64c65c931`.

Independent cloud read-only query after screenshot confirmed S9 device enabled, `last_seen=2026-11-16 06:29:07.85+00` (01:29:07 Toronto); S9 job aggregate only one historical `done`, no queued/claimed rows returned. Cloud contact is evidence of authenticated staging fetch, not independent local file attestation.

## Milestones
Grandma overall automation 5/6 = 83% UNCHANGED. Stage 6a unsigned GET 401 real phone PASS, 6b signed ZIP hash real phone PASS, 6c private source staging real phone reported PASS; local Hands service / S9 browser pairing / ChatGPT deep-link crossing / TOOL006 end-to-end remain OPEN.

## Exact existing panel startup contract / security
Original immutable `hands_panel_v0_3.py` source re-reviewed. Only CLI `serve`. On launch, verifies GPOS shared root, file engine and voice SHA pins, starts token-protected `127.0.0.1:8765`, prints `GPOS_HANDS_LOCAL_READY=YES` and `GPOS_HANDS_BROWSER_URL=http://127.0.0.1:8765/t/<PRIVATE_SESSION_TOKEN>/`. This is an on-demand foreground server, NOT a cloud polling daemon, and it must NOT be activated under the prior staging-only GO. Private token in URL must never be pasted into chat, included in screenshots, uploaded or published. Inert `/handoff/status` and `/handoff/scan` only work in cookie-paired browser; an unpaired ChatGPT webview may correctly receive 403. Do not disable authentication or enable broad shell commands. Local `stop` has its own authenticated UI, and foreground Ctrl-C is another explicit shutdown method.

## Who / next action
GPOS has inspected source and independently verified cloud contact. Owner is at the separate protected authorization gate for on-demand local Hands startup and S9 browser pairing only. After GO, give one small SHA-checked startup action (no new downloads or installations); obtain non-secret `GPOS_HANDS_LOCAL_READY=YES` confirmation without exposing the private URL, then test cookie pairing and inert read-only status card. Do not claim full Stage 6 until an authenticated, authorized TOOL006-to-device route and actual useful receipt are proven.

## GPOS and DM opinions
GPOS GREEN for Stage 6c field receipt, YELLOW for browser integration, PURPLE Owner startup gate. DM agrees; a cloud-contact timestamp plus a staging receipt is sufficient to advance sub-stage, not full automation.

Jerry: keep heartbeat, responsibility and next step together; warn against photographing private URL. Marusya: maintain existing home and no false install/runtime promotion. Dobby/Gertruda/Bone Smuggler: candidate safety learning that localhost startup token leaks through screenshots; no Bone/XP.
