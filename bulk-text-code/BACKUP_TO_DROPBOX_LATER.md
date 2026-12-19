# GPOS · Later Dropbox backup mission (NOT RUN)

**Scope when Owner authorizes:** newly built and recovered GPOS apps and reusable subsystems: Material Factory, Gecko, Chameleon, GPOS Universal Updater, Key Maker Windows+Android, Retro Grand Console, Pocket Helm, Windows Download Manager, Watchtower, and other verified active/recovered components. Reconcile with current GPOS cellar inventory at backup time; do not assume that every file exists now.

## Future backup operation
1. **Source Fairy + Marusya:** prepare source/branch/artifact inventory with verifiable GitHub or local paths, build status, package IDs, and SHA-256 digests. Mark MISSING honestly.
2. **Pumpkin/Flypaper:** classify `PUBLIC_METADATA`, `PRIVATE_SOURCE`, `ENCRYPTED_KEY_MATERIAL`, `NEVER_BACK_UP_PLAINTEXT_PASSWORD`.
3. **Barman:** Owner confirms target Dropbox folder, retention, quota and exact upload scope before write actions.
4. **Packaging:** versioned archives for each app/subsystem, protected originals unmodified; encrypt sensitive source/key archives with independent secret not stored in Dropbox; keep password recovery in owner's possession.
5. **Upload verification:** compare manifest + SHA-256 hashes after upload/readback; verify several restore samples. A file being visible in Dropbox alone is not proof of restoration.
6. **Marusya:** record CHECKPOINT with dates, file hashes, independent backups, recovery steps, and gaps.

## Suggested nonsecret inventory columns
`Product,Platform,BuildVersion,GitRef,SourceSHA256,ArtifactSHA256,Status,BackupDate,DropboxPath,RestoreProof,OwnerApproval`

## Key custody exception
Permanent Android `.p12` archives should not be casually included in ordinary app source backups. Back up only **already password-encrypted PKCS#12** files within an additional securely encrypted vault when Owner explicitly agrees; keep recovery credentials outside Dropbox. Verify two independent recoverable copies. Do not duplicate plaintext passwords in any inventory.

**Status:** PLAN ONLY — no Dropbox API calls and no file uploads.
