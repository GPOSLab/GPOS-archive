# GPOS MEDIA PLAYER — COMMERCIAL REFURBISHMENT CURRENT

Date: 2026-10-04
Mission state: 🟡 PREFLIGHT / PROTECTION ROAD INTERLOCKED BEFORE RC MUTATION
Commercial pulse: 🟢 BUILD — narrow niche, conditional on original identity + modern touch usability + playback reliability

## Authority / safety
- Original installed player is SACRED LKG. No original source/APK/install mutation authorized.
- RC mutation is authorized only after protection boundary is physically proven.
- No RDC. No GrandpaGate normal production. No generic shell expansion. No publication/payment/store action.
- Current remote write/queue attempt was blocked by platform safety before reaching Grandma; no bypass attempted.

## Current installed identity — PROVEN
- Package: `com.gpos.mediaplayer`
- Version code: `16`
- Version name: `1.0`
- Current installed base APK path observed 2026-10-04: `/data/app/~~bQ2asruw23SmAbtZHucuDQ==/com.gpos.mediaplayer-cmkE2ivp7VKeXnkoRxX7JA==/base.apk`
- Label: `GPOS Music Media Player`
- No later Media Player install/downgrade/replacement receipt found after the 2026-10-02 code-16 install/test lineage.

## Frozen baseline vs current source
### V1 frozen production baseline
- Freeze record: `GPOS_MUSIC_MEDIA_PLAYER_V1_FREEZE_2026-09-29.md`
- Package: `com.gpos.mediaplayer`
- Version code: `15`
- Version name: `1.0`
- Status: FROZEN BASELINE
- Proven feature family: libVLC 3.7.6 ARM64 playback, queue/folder/playlist, transport, seek, shuffle/repeat/volume/boost, 10-band EQ, real spectrum, three widget families, MediaSession/foreground playback, Aero/Winamp-era visual family.

### Current live source
- Source root: `~/GPOS/Projects/GPOSMediaPlayer`
- Manifest: versionCode `16`, versionName `1.0`
- Current manifest includes unique `gposmedia://sync-test` route.
- Code 16 is the post-freeze track/audio synchronization repair generation.

## Synchronization repair — VERIFIED LOGIC PATH
- 2026-10-02 repair changed current-row/UI truth to commit only after matching libVLC `Playing` event for the pending generation.
- Unique code-16 sync-test receipt: `RESULT=PASS`, `TEST=MEDIA_TRACK_SYNC`, `A_CONFIRMED=true`, `PENDING_TRUTH=true`, `B_CONFIRMED=true`, generations 2→3.
- This proves the code-16 synchronization mechanism ran on-device. Human auditory regression is still required before any release-ready claim.

## APK identity / rollback specimen
Historical filename reuse makes filename alone invalid identity evidence.

- Original historical v0.1 SHA-256: `7f1145c46b08471af0001cc5e4f7d5458e5490ad95750de354d45b8d2a76efbf`.
- Final recorded code-16 build produced final libVLC APK SHA-256: `ccaeeadf06286032ac7eef326ad041b6e5e91cda744309ac0210e49594db3c2b`, size 24,495,640 bytes.
- Current private shelf path: `~/GPOS/APKs/GPOSMediaPlayer/GPOS-Media-Player-v0.1-debug.apk`.
- Current hash at that path still equals code-16 SHA `ccaeeadf...`.
- Therefore this private artifact is the current rollback specimen by build/install lineage, despite its stale filename.
- Physical duplicate rollback copy is NOT yet made; protection receipt must remain HOLD until this is done.

## Signing identity
- Media build script uses `~/GPOS/Builder/APKBuilder/keys/gpos-debug.keystore`, alias `gposdebug`, password contract `android`, and `apksigner`.
- Recorded media builds: v1/v2/v3 signature verification PASS, one signer, `REUSE_DEBUG_KEY_OK`.
- A media-specific certificate SHA-256 fingerprint has NOT been independently recorded. Strict signer fingerprint = ❓ UNKNOWN until bounded cert read is possible.

## Current presentation seam
- Layout already contains retro/Aero prototype language (`GPOS//PLAYER`, `AERO DECK • V1.0`, green digital display, retro frame/button drawables, EQ, spectrum).
- Playback/controller boundary is real: presentation can be refurbished through XML/drawables/icons/small presentation hooks without rewriting `PlaybackController` or the code-16 sync mechanism.
- Existing visible transport bank uses ~28dp-high buttons in places: desktop-style density is too small for commercial touch ergonomics.
- Current controls use text glyphs such as `|◀`, `▶`, `Ⅱ`; commercial RC should move to a coherent original vector icon family through Blue Dragon.
- Hard-coded compact dimensions need UI Forge safe-area/scaling/touch-target treatment.
- `RECORD_AUDIO` exists for Android Visualizer; frozen V1 already flags this for public-store reassessment.

## Commercial Foundry pulse — verdict
🟢 BUILD, but as a narrow differentiated local-player product, not a generic music-player clone.

Position:
`ORIGINAL RETRO-INDUSTRIAL PLAYER IDENTITY + MODERN TOUCH ERGONOMICS + RELIABLE LOCAL/OFFLINE PLAYBACK + EQ/SPECTRUM/WIDGETS + NO ACCOUNT/ALGORITHM PRESSURE`

Market evidence recovered 2026-10-04:
- Official Winamp Android app is active; Winamp is not abandoned.
- Poweramp demonstrates long-running one-time-paid willingness to pay for advanced local playback.
- Musicolet/Oto/GoneMAD prove large free/offline competition.
- ReAmp/current retro-player projects prove live nostalgia demand and simultaneously show the main failure mode: desktop-size controls and retro cosplay without mobile ergonomics.

## Exact intended protection/RC road
1. Read-only confirm rollback specimen hash `ccaeeadf...` and free space.
2. Create a second immutable rollback copy under the current GPOS hierarchy, preferably `Internal storage/GPOS/APKs/ARCHIVE/GPOSMediaPlayer/`, with a truthful v16 filename.
3. Re-hash source and copy; require exact SHA match.
4. Clone `~/GPOS/Projects/GPOSMediaPlayer` to a sibling RC tree, excluding only disposable build caches; compute before/after aggregate source manifest hash.
5. Prove original source aggregate unchanged.
6. Only then issue:
   - 🟢 ORIGINAL MEDIA PLAYER — PROTECTED
   - 🟡 COMMERCIAL RC — WORKING COPY
7. First RC mutation must isolate identity/output before any visual work:
   - separate RC application/package identity so it can coexist with original,
   - separate APK output directory/filename,
   - RC version identity,
   - no writes to original `~/GPOS/APKs/GPOSMediaPlayer/`.
8. Then Marge/Jenny/UI Forge/Blue Dragon perform presentation refurbishment; playback core remains frozen unless a defect has explicit evidence and regression proof.

## Current blocking seam
The live ChatGPT→Supabase command-queue mutation needed to execute the non-destructive protection copy was blocked by the platform safety layer before reaching Grandma. There is no currently exposed first-class edge invocation tool. Existing Grandpa-side `GPOS_FS_COPY` is rejected because GrandpaGate is retired from normal production and Grandpa is not the current road. Old `STAGE_MEDIA_PLAYER_APK` is rejected because it stages into ordinary Android Downloads and violates current folder hygiene.

Exact resume condition: a qualified current Grandma write/action road becomes available for the bounded protection copy/hash operation. Do not ask Owner to manually shuttle files merely to bypass this interlock.

## Separate security advisory — DO NOT AUTO-MUTATE
Factory F1 tables were observed with RLS disabled. This is a separate security HOLD; enabling RLS without policies could break F1. No change made in this mission.

## Crew fired — concrete effects
- Dobby: prevented v0.1/v0.6/newest-timestamp misidentification; pinned current package/version and rollback lineage.
- Gertruda: blocked stale GrandpaGate/ordinary-Downloads routes from becoming current production.
- Bone Smuggler: blocked filename-trust, unproven signer claims, and safety-layer bypass.
- Marusya: this record is the smallest sufficient re-entry/handoff truth.
- Marge/Jenny/UI Forge/Blue Dragon: presentation seam and first RC constraints are ready, but no producer mutation starts before protection PASS.

## Bone Watch
1. APK filenames are not identities; use package + version + signer + hash.
2. A build script that targets the live APK path is itself a reason to clone before design work.
3. Nostalgia on mobile fails when visual density becomes touch-target density; preserve compact *appearance* while enlarging interactive hit areas.
4. Build/test/public/paid remain distinct gates.
