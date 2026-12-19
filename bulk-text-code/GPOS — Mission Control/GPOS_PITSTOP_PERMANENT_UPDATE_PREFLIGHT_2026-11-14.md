# GPOS PIT STOP — Permanent Update Preflight / Marusya Checkpoint
Date: 2026-11-14 America/Toronto
Existing home (intended): /GPOS/Projects/Pit Stop/
Scope: read-only local source/package, user field receipt and live Supabase function inspection. No credential generation, release publication, source overwrite, Grandpa access or installation.

## Owner objective
Keep ONE permanent PIT STOP folder on Grandpa. Future approved releases—including UI upgrades—are downloaded and installed from the existing in-app cloud-update button. Reuse qualified signing/release machinery for other GPOS applications after their own gates.

## Verified now
1. Actual packaged `GPOS_Pit_Stop_SelfUpdate_Flight.exe` (v1.3.0): SHA256 `6569a9cb460edd2fcac82711c1e53342911e21528858d5b6fab42ffa636bebe0`. Matches original released EXE and Owner-supplied real field receipt (`PASS_DISPOSABLE_SELF_UPDATE`, 1.2.0 -> 1.3.0).
2. Recovered LAB02 native Go source `internal/releasefeed/feed.go` contains hard-coded endpoint `/functions/v1/gpos-updates-pitstop-catalog-lab02`, product `gpos.pitstop.selfupdate.test`, channel `pitstop-lab02`, and pinned test Ed25519 public key `9PfwPlyhgdM0p73sz0719IvY4ZfpaKe0COuXyp9q5Dk=`. Actual original v1.3.0 EXE contains the endpoint/channel/test public-key strings. Current package retains inner folder `PitStop_SelfUpdate_TEST_ONLY` due to version-specific guard.
3. Live Supabase connected read-only Edge Function inspection: `gpos-updates-pitstop-catalog-lab02` ACTIVE version 1; its source explicitly returns HTTP 410 after `2026-11-30T23:59:59Z`; public TEST key and storage access in existing project. Code comment `NOT DEPLOYED` is stale: function status is ACTIVE.
4. Project historical checkpoint says the LAB02 private signing seed was local *disposable* custody, not a production signing key. No private signer/key files are present in the currently available ZIP packages or local inspection workspace. This does NOT prove no copy exists elsewhere; original signer custody is UNVERIFIED now.
5. KeyGen Oct 30 field checkpoint shows Android in-place v1->v2 update/launch. It does not show support for PIT STOP Ed25519 release-catalog signing or Windows permanent signer custody. Do not confuse Android APK signer, KeyGen's in-app permanent key and Windows update-signing key.

## Engineering implication: BRIDGE REQUIRED
The installed v1.3.0 trusts the LAB02 public test key and LAB02 versioned signed catalog, not a newly-created permanent key. Merely generating a new key or new Edge Function will NOT update existing v1.3.0.

A permitted in-place transition requires:
A. Verify custody/recoverability of the original LAB02 private test signing seed without exposing or sending the secret in chat.
B. Create the NEW permanent Ed25519 release-signing key locally under Owner-held protected custody; verify recoverable encrypted independent backups. Retain public fingerprint.
C. Prepare a bounded bridge version based on recovered protected source, with production public verification key, durable service endpoint, and old-to-new version trust; preserve existing updater/rollback and package identity as required. Do not publish until independently tested.
D. Publish a catalog entry for the bridge signed by the *old test private key* to LAB02 before November 30 expiry. Deliver bridge through the existing PIT STOP button with Owner YES and a real receipt.
E. After installing bridge, use the *permanent* signer and durable Supabase catalog for subsequent updates; test one next upgrade and rollback safety. No commercial approval inferred.
If the old private test key is irretrievable, the bridge cannot be trusted by v1.3.0 under its present protocol. Owner must approve a ONE-TIME controlled manual bootstrap instead (not recurring ZIP replacements).

## Current lights / opinions
GPOS: GREEN real LAB02 field pass; ORANGE signer-custody bridge dependency; PURPLE no permanent production release.
DM: Agrees; prioritize old signing-seed recovery before generating or installing new credentials. Keep no private key material on Supabase or in chat.
Jerry: one folder, single cloud update button, no repeated downloads, no misleading `NOT DEPLOYED` live source comment in next revision.
Marusya: this checkpoint is additive, not a write to the existing external project home; supersedes no protected originals.
Bone-mining candidates: signer-custody check must precede a key-rotation bridge; app trust cannot be changed solely at the server. No Bone or XP assigned.

## Exact next action
Determine whether original LAB02 test private signing seed exists in authorized local Owner custody or a recoverable protected prior source/archive. Do NOT upload the secret to chat; request only yes/no status or a safe fingerprint/public key if found. Keep original PIT STOP, LAB01, Supabase and Android KeyGen unchanged until explicit Owner gate.
