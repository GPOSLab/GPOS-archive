# GPOS Lil Baker KeyGen native intake — current controlled candidate
Date: 2026-10-24 America/Toronto

## Chef / Mission Control (reuse, no new department)
- Chef + Jenny: existing KeyGen LAB04 formula and work order; original build logic unchanged.
- Source Fairy + Ray/Gertruda + Dobby: read-only pinned source identities, 22 protected Git blobs from exact immutable commit.
- Delivery Fairy + Mario/Luigi Plumbing: existing S8 authenticated `gpos-s8-media-source-v1` delivery road, **not currently configured for KeyGen**.
- **Lil Baker:** specifically owns on-S8 recipe receipt, guarded source staging and calling the existing LAB04 build script.
- Maya/Donkey/Jerry/Farnsworth: 12 offline bounded ingredient receiver cases and security review.
- Tom/Spike: do not weaken existing S8 key route or expose private source; NO production sign/install/new public endpoint without gate.
- Marusya: exact artifact/report; preserve original LAB04 and prior APK builds.

## What actually exists in this candidate
`lil_baker_stage.py` validates a server-supplied internal ZIP **automatically** (end user does not manually download or unpack one). It accepts only the known S8 HTTPS endpoint, uses existing `s8.key` via request header, rejects redirects, ZIP traversal, ZIP symlinks, expanded-size overflow and preexisting destination. It verifies the SHA-256 of six exact original recipe files, all 22 protected source Git blob SHA1s and exact frozen main/lab03 source file set, then atomically publishes into a fresh folder. It never runs downloaded source before pin validation.

`lil_baker_go.sh` runs the receiver and delegates to the existing LAB04 build script if the candidate transport is deployed and source verifies. It never installs the APK and doesn't use release keys.

## Real result
- 12/12 synthetic disposable intake scenarios PASS, including normal, changed source/recipe, missing source/recipe, changed commit, overwrite protection, traversal, symlink, recovery and byte parity.
- Synthetic fixtures are deliberately NOT original GitHub source and do NOT prove full KeyGen source receipt on S8. The 22 real expected Git blobs are frozen in the existing LAB04 `SOURCE_PINS.json`; immutable original branch was previously verified read-only. No Android compiler was executed today.
- **KeyGen route in `gpos-s8-media-source-v1`: NOT DEPLOYED; existing media delivery code unchanged.** The currently deployed S8 function has no KeyGen source path; `lil_baker_go.sh` therefore is **NOT** a working one-command S8 instruction yet. Giving it to Owner as runnable would be false.

## Exact next operation / approval boundary
Provision the **additive, authenticated KeyGen-only ingredient route** into the *existing* S8 source delivery Edge Function, with all current media routes byte-for-byte preserved. Build the server ingredient bundle from the exact private GitHub immutable commit and exact original LAB04 recipe, protect it with existing device-key authentication, then one harmless staging-only device check and one Owner-invoked disposable native build. This is a **live server deployment**, distinct from local lab work; requires the appropriate Owner authorization before mutation. Do not create a new cloud project, duplicate service, GitHub token, Google Drive or generic command runner.

## MY ENGLISH
The little baker's hands are working at the counter. The food-delivery pipe still needs KeyGen ingredients before he can bake. No ZIPs for the Owner; internal ZIP is a worker-to-worker transport container.

## BONE WATCH
Reuse existing bounded stage/verify pattern; no Bone, XP, release or automatic production promotion.
