# GPOS Material Factory — Universal Updater Integration

**FACTORY STATUS:** 🟢 Android 9 emulator PASS · 🟡 Physical Samsung phone test pending · 🟡 Permanent signing pending

## Mission
Integrate the phone-proven GPOS Universal Updater into the Material Factory UPDATE button, keeping the existing Gecko v0.2 + Chameleon v0.2 workspace and renderers unchanged. No new standalone top-level factory was created.

## Verified production gates
- Protected original Material Factory sources restored from independently hashed reference source ZIP.
- Gecko/Chameleon regression: **21/21 PASS**, protected engine SHA equality preserved.
- Native bridge: UPDATE header → internal GPOSUpdateActivity using proven strict certificate/manifest checks and Android PackageInstaller.Session.
- Native paired release APK build and one-signing-certificate gate: **GitHub Actions 38838978925 PASS**.
- Independent HTTPS manifest, APK SHA-256 and invalid token rejection: **38839339677 PASS**.
- Real Android 9 (API 28) emulator: **38839946131 PASS**. Opened Material Factory; clicked its UPDATE header; tapped CHECK FOR UPDATE → INSTALL UPDATE → Verify and install → Android Install. System package manager confirmed versionCode **1 → 2** and reopened Material Factory.

## Binary receipt
Package: `com.gpos.materialworkshop.updaterlab`

- Bootstrap v0.1: **478616 bytes** · SHA-256 `eeffad2a75137b3dec299e4623b6b8252fd396d34ae89e99399ac72a95c59b51`
- Update v0.2: **478616 bytes** · SHA-256 `6aedd6481bd3f29a04490af8e963ff04d6165231e32c77cf579c3f36441a29c1`
- Matching signer certificate SHA-256: `5479eaa99f95c8b95907c6f6cf06b07fe34cceade14880bc672e18d201a04ae5`

Source and reusable component contract: private GitHub repository `GPOSLab/GPOS-Reminder-Dispatch`, isolated branch `gpos-mf-universal-updater-lab`, folder `mf-updater-lab`.

## Physical phone flight test
1. Keep the existing Material Factory installed. Install the separate **Material Factory Update LAB** v0.1 APK once.
2. Launch that LAB app. Tap its top **UPDATE** button, then **CHECK FOR UPDATE**.
3. Select **INSTALL UPDATE**, choose **Verify and install**, and approve Android's **Install** confirmation.
4. Wait for installation to finish. Reopen the LAB app, tap UPDATE again, and verify its updater screen reports **v0.2 LAB** and **Already up to date**.

## Restrictions
The LAB channel is temporary (expires **2026-10-22 23:59 UTC**) and the v0.1→v0.2 pair uses an ephemeral signing certificate. This success does **not** establish secure permanent signing for future releases. Existing Material Factory package `com.gpos.materialworkshop.cham02lab` is **not** replaced or updated by this isolated LAB installer. No paid server or new subscription was created. Android always requires the Owner's installation consent.

**Next gates:** Owner physical Samsung proof, permanent secure release signing/hosting, then qualify a durable updater for Material Factory and other GPOS products.
