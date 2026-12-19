# GPOS RC15 / Froggy — Grandma five local version-1 source workspaces
Date: 2026-11-07 America/Toronto
Home: existing /GPOS/Production Department/APK Builder/v1-intake/RC15_Froggy_v02_Authenticated_Shelf_2026-11-04/

## Field evidence from Owner screenshot at 02:11
Read-only `grep -H -o 'android:versionCode="[0-9]*"' "$HOME"/GPOS/LilBaker/CDU_SOURCE_*/CDUMediaPlayerTEST/AndroidManifest.xml` printed FIVE local AndroidManifest.xml files, ALL `android:versionCode="1"`:
- CDU_SOURCE_2NNTp6mM
- CDU_SOURCE_9JDfVJ63
- CDU_SOURCE_KCXPGVPh
- CDU_SOURCE_PIVdjsXo
- CDU_SOURCE_RLzEZSk1
No version 2 manifest observed within this specific glob; does not prove no other source elsewhere on device. No modifications were made by either inspection command. Earlier failed file handoff terminal text is historical; not the result of this grep.

## Source-of-truth independent check (ChatGPT-container archive, not Grandma)
Read-only decoded original v8 Supabase source BUNDLE_B64 74 source entries; authentic prior v0.1 source ZIP has SHA256 f03beeb0ae1b5b66bcfbd71753bf5ca66df12e27f54e3e9c1eebe64af9e91505. Original MainActivity.java SHA256 e9bd909568012cc39b944d738c38d608e548126dbf2938c90ce4c935274c5b3b; AndroidManifest.xml SHA256 1b2354fbbed983e57582eab5ae1ec9c6de7e6d8a39d5d213a7bbaf7ff5e8f37c. These pins allow comparison without changing phone files. Presence of five files is not full content verification.

## Next
Owner to run short read-only MainActivity SHA comparison for the five candidates; preserve originals, do not delete/edit/download/build yet. Once source baseline verified choose copy-on-write v0.2 worktree; approved two-feature patch delivery remains a separate local transfer problem, not solved by the existence of v0.1 source. No cloud deployment attempted; no native v0.2 APK.

GPOS 🟢 known local v0.1 manifests; 🟡 byte identity and patch delivery unverified. DM agrees.
Bone Watch: Local workspace retention confirmed for five version1 source paths; candidate for dedupe, no Bone/XP awarded.
