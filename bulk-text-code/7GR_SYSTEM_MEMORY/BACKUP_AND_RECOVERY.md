# BACKUP & RECOVERY RULE — 7%GR SYSTEM MEMORY v0.1

## Goal

The user must be able to keep an independent copy of the universal system memory and reuse it later.

## Backup package

Recommended naming:

`7GR_SYSTEM_MEMORY_YYYY-MM-DD_vX.Y.zip`

Each package should include:
- master index;
- decision log;
- team registry;
- idea ledger;
- project registry;
- backup/recovery rule;
- historical-backfill status;
- manifest with SHA-256 hashes.

## Preservation

1. Never silently overwrite a released backup.
2. New backups receive a new version/date.
3. Keep prior released backups.
4. Record what changed.
5. Verify hashes before calling a backup valid.
6. Important core/tooling releases should be referenced from the memory package.
7. A future Windows backup script may automate packaging only after the manual format proves stable.

## Recommended physical copies

When convenient, keep at least:
- one copy on the real Windows computer;
- one additional user-controlled backup location such as external storage or a private repository.

## Recovery principle

A backup is not considered useful merely because a ZIP exists.
It should contain enough index/history information for a future session to answer:
- What is current?
- What existed before?
- Why did we make this decision?
- What is built?
- What is parked/rejected?
- What should happen next?

A future restore drill can be added when the local Windows system exists.
