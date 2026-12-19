# GPOS ORIGINAL PERSONAL MEDIA PLAYER — WRONG DOOR / ARCHAEOLOGY CHECKPOINT
Date: 2026-10-22 (America/Toronto)
Status: 🟡 STAGE 2/5 SOURCE RECOVERY; 🟣 DEVICE/BUILD/SIGN/INSTALL HOLD
Scope: original `com.gpos.mediaplayer`, code 16. Separate from commercial `com.gpos.rcplayer`, Retro Grand Console, and KeyGen.

## RESULT
Historical **COPY** receipts reveal a second, significantly larger source lineage: **97/97** successful source-copy commands from `Projects/GPOSMediaPlayerPlayPrepP2/` into `Projects/CommercialProducts/RetroGrandConsole/01_ANCESTRY/Commercial_Baselines/PlayPrepP2/` on 2026-10-05. The copied filenames include 16 Java classes, `res/drawable/ui_forge_player_ref.webp`, and `deps/libvlc-all-3.7.6.aar`. A further **97/97** successful COPY receipts took files from the Retro Grand Console ancestry into its Music edition source. Success proves the operation was reported successful at that time, **not** that the bytes are accessible now, nor that they match original personal code 16.

Historical latest successful READ receipts: PlayPrep P2 61 (including 16 Java); commercial RC 92 successful READs (34 Java receipts, potentially repeats); Retro Grand Console Music edition 32 successful READs. Full contents of missing original Java remain unmaterialized locally.

## LATEST SOURCE INVENTORY
The existing Batch 06 source archive was re-opened and ZIP-CRC verified: exactly **46** byte-verified original WRITE source-path members, including **10** Java classes. Six Java remain absent locally:
- MainActivity.java
- MediaControlService.java
- PlayerWidgetProvider.java
- PlaylistWidgetProvider.java
- SpectrumEngine.java
- UiForgeActivity.java

The following SHA-256 values were checked in read-only SQL as historic receipts and *not* copied locally this mission:

| Filename | Original latest WRITE SHA-256 | PlayPrep P2 latest READ SHA-256 | Comparison |
|---|---|---|---|
| MainActivity.java | 12981c444884d63e044b02b76d131a383e08f1c15e04fab918441e8c9c64d8ed | 309783b07be59c98174cc6bd7af17a94493c82e9e654afd237a39ee91ac3d58b | DIFFERENT |
| MediaControlService.java | 3171022da535a70fd6d43f1654c9ea10bf72e934ce4215935fa27b4df79ecaaa | 1a6cbf5d9d73c3e90771c58d9130d2f64408a3fce6128318f2270114cbf58e7a | DIFFERENT |
| PlayerWidgetProvider.java | b5d51280cdcbc62ed8d8b5f39c5f24d11637f5272b0e69331ada281b6b49c696 | 18f8997eaa11a0c1d3ce8a37b0559e18220c763fa775e025fdedd508f164b831 | DIFFERENT |
| PlaylistWidgetProvider.java | 3f063ec0add577698a971ad89e2df1de717a1b586821b1bf7476e5958690b826 | a72e5b290206d297bcc293e215fb3050dcf1b6b6f348740f6518bf3003def5a5 | DIFFERENT |
| SpectrumEngine.java | 5ff693eef3ed96a408b7ad075cb1e8255ac2b9e9c0db211d1e494e08f88d9abc | c8d6add41420cd141fa6bd071f9041f56bc32e7ff27dc3295170d7b6004b4771 | DIFFERENT |
| UiForgeActivity.java | e1def271da02eb71643ed1a24353dbf8ee1c380226bca483bf78a9c98a855457 | 4d66817fd1d724c844b89e5a9b762b4aa6c98b61475deb07a96fe151b9b36751 | DIFFERENT |

Important nuance: historical `MainActivity.java` latest original READ matches original WRITE (`12981c...`), and original `PlaylistWidgetProvider.java` READ (`329d4464e82cd9f30b525d16874e416fdc8de19ffdadf10f9f3f9fd0359bac96`) matches a commercial RC READ but not original latest WRITE. **Preserve READ and WRITE variants separately; commercial history can occasionally retain an original byte-identical variant, but cannot be substituted wholesale.**

## IMAGE / LIBVLC QUALIFICATION
- The latest original `ui_forge_player_ref.webp` WRITE is **invalid base64** (19,999 characters).
- The PlayPrep P2 `.webp` READ is **valid base64** and decodes to 14,926 bytes, SHA-256 `dbfee0a0689e5b81e8f1afc01efdfc13f637ac0936df316c808a0145e64d81b7`, but binary header is `f52d1b24b18c513901788394cca49f75`, **not** `RIFF....WEBP`. Original and P2 base64 payloads diverge at character 54. Hence the derived payload is **not proven a decodable WebP image**; reject as a replacement.
- P2 AAR latest READ decodes to 179,057 bytes with SHA-256 `2f0434689eca06bd4664292a38077b2ca5011993ca0a20aa161f07c4ffc6b28a`, but previous archive analysis found no ZIP End-of-Central-Directory. Historical COPY receipts confirm a purported AAR was copied; do not treat the recorded truncated READ as a usable AAR.

## ACCESSIBLE ARCHIVE SEARCH
- Library `/GPOS/Projects` has no Media Player project folder.
- Library `/GPOS/APKs` has only `TEST`, not a code16 rollback artifact.
- Library `/GPOS`: filtered recursive census of 107 ZIP/APK/7z/tar/rar archive items found no full original Media Player source snapshot or original APK. Existing Batch 03–07 evidence archives are available in root Library.
- Supabase `storage.objects`: one item total, zero paths named for Media Player / Retro Grand Console.
- Supabase backup-job receipts identify a **verified September 30 Windows rollback snapshot** at `C:\GPOS\BACKUPS\GPOS_SOURCE_ROLLBACK_20260930_151800`; that predates code16 October 2 source repairs and is **not** certified final code16. Location is historical on a device, not an accessible container file.
- October 4 reports confirm a protected code16 APK and 102-file source-clone baseline on Grandma. Those are **historical existence proofs only**, not bytes recovered here.

## DOOR VERDICT AND NEXT ACTION
🟢 **ARCHAEOLOGY DISCOVERY:** a 97-file descendant lineage, with independent historical READ fingerprints, is now mapped.
🟡 **SOURCE RECOVERY:** still 46/65 latest WRITE paths (10/16 original Java). No new exact original source bytes recovered during this archaeology pass.
🟠 **FALSE SHORTCUT REJECTED:** commercial/PlayPrep/RGC sources and malformed `.webp` cannot be silently promoted into original source code16.
🟣 **AUTHORIZED ACCESS HOLD:** A more direct recovery would require a new explicit authorization for a bounded **read-only** copy/export of the original 102-file snapshot or code16 APK from a protected location or device, if still available. No direct device, protected backup, Google Drive, production, key, install, or signing operation was performed or requested this run. Do not retry blocked raw-code export via alternative encoding without permission.

Priority if access becomes authorized: genuine original code16 source/APK first -> complete clean snapshot with immutable hashes -> derivative PlayPrep P2 only as a separately labeled donor -> existing Source Fairy file-package validation -> Donkey Lab -> eventual build/Owner gates. KeyGen top production priority unchanged.

## CREW + BONE WATCH
Flypaper/Pumpkin: identified repeated blocked-transfer door and switched to source-copy archaeology; Gertruda: historic lineage/rollback chronology; Dobby: exact hashes; Farnsworth: original vs derivative byte-identity challenge + negative image signature test; Jerry: prevents success-claim inflation; Marusya: this audit checkpoint. Source Fairy qualified for verified file packaging after actual bytes are available; she was **not executed** this pass, and no XP awarded. No new department or build was created.
