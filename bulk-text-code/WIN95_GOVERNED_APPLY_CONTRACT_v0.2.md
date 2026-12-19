# WIN95 GOVERNED APPLY — CONTRACT v0.2

Status: ACTIVE DESIGN CONTRACT
Implementation: Governed Apply v0.3
Parent: WIN95 Updater
Build team: Updater Team
Final authority: Ilya / Publican

## Scope
Generic Governed Apply updates only an explicitly guarded `win95_tooling_only` managed root.
It is not a Beerlicity production deployer and does not modify Supabase, live site data,
Ledger/Pints/payouts, patron accounts, production migrations, policy acceptance, or bans.

## Mandatory chain
REGISTRY -> SCAN -> DISCOVER -> PROPOSAL -> STAGING v0.4 PASS
-> ROLLBACK v0.3 PROVEN PASS -> STRUCTURED PUBLICAN APPROVAL -> GOVERNED APPLY

## Final safety gates
- Proposal remains immutable NOT_APPROVED / NOT_INSTALLED.
- Separate bounded approval record binds Proposal + Staging + Rollback + rollback manifest + exact apply manifest.
- Script cannot cryptographically prove human identity; real deployment must protect approval creation with authenticated human control.
- Managed root, root guard, Registry and target paths reject symlink aliases.
- `.win95-backups` and `.win95-transactions` reject symlinks/out-of-root control paths.
- nonblank project ID required.
- exact current known-good target hash required immediately before replacement.
- exact Proposal-bound candidate hash required.
- exact rollback-tested target footprint required.
- generic engine supports one existing script/file replacement only.
- no direct execution of freshly installed candidate code.
- every target requires exact post-apply SHA256 verification.
- exact post-apply Registry name/baseline are approved in the apply manifest.
- known-good Registry Scanner validates the committed Registry.
- retained known-good backup is never auto-deleted.
- transaction journal is self-sealed with SHA256.
- incomplete PREPARING/PREPARED/APPLYING transaction blocks all new applies.
- preparation failure is journaled and sealed.
- temporary candidate files are cleaned after failure.
- Registry/guard/target state is rechecked after snapshot and immediately before writes.
- failed post-write checks restore target + Registry and verify rollback.

## Result states
APPLIED     = exact approved tooling candidate installed, static post-checks passed, Registry Scanner accepted commit.
ROLLED_BACK = Apply began but failed; target and Registry were restored and verified.
HOLD        = no managed update occurred because evidence/gate/state was insufficient.
FAILED      = Apply and verified rollback could not both complete.

## Jerry Final Tiny-Leak Gate
A Governed Apply version is not promotable until Jerry's dedicated end-pass is clean.
v0.3 final result: 13/13 clean.

## Reality boundary
ACTIVE_VERIFIED means the updater mechanism and its test evidence are verified in the controlled WIN95 test environment.
It does not mean arbitrary future updates are safe.
Every future candidate still travels through the complete evidence/approval chain.
