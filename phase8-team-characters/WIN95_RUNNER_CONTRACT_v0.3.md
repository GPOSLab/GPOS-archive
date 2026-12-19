# WIN95 GENERIC TEST EXECUTION FRAMEWORK / RUNNER CONTRACT v0.3

Status: RELEASE CANDIDATE — FALSE-GREEN HARDENED
Program ID: WIN95-007
Owner: WIN95
Coordinator: Chef

## Job

Execute one already-selected verified WIN95 test/analysis operation safely and reproducibly.

Runner is the execution spine.
It is not:
- Chef;
- Registry;
- Operations Clock;
- Updater;
- deployment machinery;
- a shell;
- a third-party plugin host.

## Fixed authority split

Chef -> selects/routs/correlates.
Registry -> defines program status/evidence/dependencies.
Runner -> verifies executable trust + executes fixed entrypoint.
Specialist -> owns domain logic/result.
Professor -> checks machinery.
Michelin -> release recommendation.
Publican -> final authority.

## Caller control

Caller supplies only a structured Runner Task.

Caller does NOT supply:
- catalog;
- Registry;
- script path;
- module path;
- entrypoint;
- command;
- shell;
- working directory.

Runner loads its installed Catalog from the fixed package path and verifies that Catalog against its own ACTIVE_VERIFIED Registry row.

## Package trust

Before program execution Runner verifies:
1. package MANIFEST exists;
2. CHECKSUMS exactly agrees with MANIFEST file_hashes;
3. actual package file set exactly equals sealed inventory;
4. every sealed file hash matches;
5. active Registry is itself a sealed file;
6. Runner executable/catalog/contract/task-schema/result-schema match its Registry evidence;
7. packaged Registry Scanner is sealed and Registry-bound;
8. Registry dependency graph is structurally valid;
9. Registry Scanner has no RED/HOLD/SKIP;
10. selected program is ACTIVE_VERIFIED and current;
11. selected script/adapter/contract/routing hashes match Registry;
12. exact task/input hashes are recorded;
13. specialist result is retained unmodified and hashed.

This protects against accidental/drift/tampering inside the declared sealed installation.

It is not a substitute for OS-level host security. A hostile actor able to rewrite the entire installation, trust material, and external package seal is outside this program's threat boundary.

## Registry validity

Runner rejects:
- duplicate Registry IDs;
- malformed dependencies;
- unresolved dependencies;
- self-dependencies;
- dependency cycles;
- stale/future ACTIVE_VERIFIED evidence for selected/self programs;
- blank selected/self `last_test_status`;
- Registry Scanner RED/HOLD/SKIP.

Existing explicitly-classified ACTIVE_ROUTINE yellows remain valid; Runner does not paint them GREEN.

## Program execution

Allowed invocation types remain fixed:
- `adapter_analyze`
- `chef_dispatch`
- `chef_correlate`
- `michelin_analyze`

No invocation type can execute a shell or caller-defined function.

## Updater boundary

Updater and Governed Apply are intentionally excluded.
Runner cannot become an approval bypass.

## Michelin boundary

Runner forces Michelin `package_root` to the exact current package.
Caller redirection is RED.

## Evidence/provenance

Each result records:
- exact task SHA256;
- exact input SHA256;
- package version;
- Registry version;
- Catalog SHA256;
- selected script/adapter/secondary hashes;
- program result SHA256.

## Side effects

Runner itself:
- reads sealed package files;
- imports verified local modules;
- returns structured results;
- optionally writes its explicit CLI JSON result file.

Runner cannot modify production, Ledger, Pints, payouts, Auth/RLS, policy, bans, or release state.

## Future integrations

Marusya and Maya plug in by:
1. becoming ACTIVE_VERIFIED;
2. adding catalog entries;
3. updating Runner Catalog hash in Registry;
4. running Runner regression/I5/I13 affected gates.

Runner architecture should not change merely because a new specialist is added.

## Stop rule

Do not add:
- arbitrary plugin discovery;
- command execution;
- per-specialist Runner branches beyond catalog invocation types;
- scheduling logic;
- risk-selection logic already owned by Chef.


## v0.3 false-GREEN hardening

Runner independently rejects:
- Registry dependency cycles/unresolved/self dependencies;
- future-dated or stale verification evidence for Runner/selected program;
- blank selected/Runner `last_test_status`.

These checks are deliberately narrow and close the three remaining failures from the v0.2 false-GREEN retest.
