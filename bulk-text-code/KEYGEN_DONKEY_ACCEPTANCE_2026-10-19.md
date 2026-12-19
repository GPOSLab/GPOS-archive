# GPOS Universal Key Generator — Donkey Acceptance Receipt
Date: 2026-10-19 (America/Toronto)
Status: GREEN for recovered archive integrity; YELLOW for emulator QA evidence; PURPLE HOLD on physical-phone deployment and production signing.

## Proven this inspection
- Provenance: GitHub Actions run 39196746369, artifact 12162336846, branch `gpos-key-maker-android9-https-session-v01`.
- Exact downloaded ZIP: `KeyGen_Android9_QA.zip`, 15,189,351 bytes, SHA-256 `cd927ae089a41a1851a7e2343b6d7f81b969b4702d327778e4c58fd5abda4f82`. Equals GitHub artifact digest.
- ZIP CRC inspection: PASS; 17 entries including 3 laboratory APK specimens. 
- Bootstrap: `gpos-v01-donkey.apk`, SHA-256 `3f0a198655b47b4fc17aa1ffd97d3965489d1352e6263189801c16b6b1d2f87a`.
- Correct update: `gpos-v02-donkey.apk`, SHA-256 `e4e449bc62c0006abd991470e76f086019d525c2fa0cc66a2c738a9ef33931e0`.
- Mismatched specimen: `gpos-v02-wrong-identity.apk`, SHA-256 `78da3e6486ebafe61cd3ecd4486ea7f43c4c2b64b2d702b9e760c44f156ad040`.
- Correct update's SHA-256, size (11,259,570), and signer fingerprint match `served-manifest-smoke.txt`; original/new signer fingerprint same (`0a706e8c...1310`) and intentionally wrong signer differs (`d683dbdf...14dc4`).
- Archived CI logs record correct HTTPS signed-manifest acceptance, APK hash/signer verification, Android native installer prompt, in-place v2 launch, and retained v1 marker; these are laboratory logs not a new emulator run.
- Archived wrong-signer Android installation result: INSTALL_FAILED_UPDATE_INCOMPATIBLE.

## Blocking / restricted facts
- Manifest `apkUrl` is `https://10.0.2.2:8765/gpos/private/v1/keymaker.apk` — Android emulator host loopback address, NOT a reachable public physical-phone update service.
- Manifest `expiresAt`: 2026-10-19 04:59:51 UTC = 2026-10-19 00:59:51 Toronto local. Already expired at inspection.
- Manifest private fixture and test signing identity are ephemeral; no production signer or release endorsement.
- No real Samsung phone install, launcher/function verification, nor live remote updating performed this turn.
- Android SDK `apksigner` not available locally; APK certificate identity here is based on archived test text and CI logs, not fresh cryptographic validation.
- No signing keys were read, generated, modified or exported.

## Next qualified step
1. Audit the current `gpos-key-maker-android9-https-session-v01` source and current workflow for package identity, release safeguards, and actual UI behavior.
2. Establish a fresh restricted HTTPS endpoint reachable from the selected device, with signed manifest, bounded lifetime and immutable hash; retain explicit Owner approval for test endpoint activation and installation.
3. Re-run lab anti-downgrade, wrong-signer, bad-hash, expiration, cancel, and data-preservation scenarios against fresh test configuration.
4. Run physical Android install/update test under Owner supervision; never replace unrelated apps or production signing keys.

## Opinions
GPOS: YELLOW for progression; PURPLE physical-device and release hold.
DM: Agree. Existing emulator PASS supports the candidate, but the manifest/host loopback make the current QA ZIP unsuitable as a phone-ready delivery.

## Bone Watch
Candidate reusable gate: Before presenting an updater APK for a device, test whether its manifest URL is device-reachable and unexpired; artifact validity is distinct from endpoint usability. No XP or unique Bone ID assigned.
