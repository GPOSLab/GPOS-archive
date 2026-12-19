# WIN95 MICHELIN STAR GATE — RELEASE / MATURITY CONTRACT v0.2

Status: RELEASE CANDIDATE
Implementation: Michelin v0.5
Shortcut: MICHELIN / STAR
Parent: WIN95

## Purpose
Michelin is the final independent maturity/release recommendation gate for the exact packaged WIN95 CD in a declared scope.

Michelin does not ask whether the documentation *says* GREEN.
Michelin asks whether the exact package, Registry, bound artifacts, raw test evidence and release-health evidence support GREEN.

## Authority
Michelin may:
- read sealed package metadata and files
- run the packaged Registry scanner
- verify hashes and artifact bindings
- verify evidence freshness
- inspect raw I5/deep/I13/CC13 records
- classify bounded routine/yellow states
- produce GREEN / YELLOW / ORANGE / RED / HOLD recommendation
- produce Chef-compatible findings

Michelin may NOT:
- approve its own release
- mutate production
- modify Ledger/Pints
- execute payouts
- ban patrons
- accept policy/consent
- silently change rules

Final human authority remains Ilya / Publican.

## Exact package integrity
The Star Gate requires:
- one active Registry
- MANIFEST file inventory
- CHECKSUMS inventory
- exact agreement between actual package file set and sealed inventory
- no unlisted extra files
- no missing inventoried files
- exact file hashes

A testing cache, temp artifact, duplicate active Registry or other unlisted file is a real package-integrity failure.

## Registry integrity
Michelin independently checks:
- duplicate program IDs
- dependency list structure
- self-dependencies
- unresolved dependencies
- dependency cycles
- packaged Registry Scanner result
- required program/routine states
- evidence freshness
- explicit classification for every non-verified routine/yellow/skip

Known RED outranks HOLD in the displayed state.
HOLD still blocks release.

## Evidence binding
Important executable programs are bound to exact packaged bytes through Registry hashes.

Important secondary artifacts are also bound:
- project adapters
- contracts
- routing policies
- Michelin's own final engine/adapter/contract/evidence when in FINAL mode

Registry evidence sources must resolve to packaged evidence where required.

## Raw gate verification
Release-health summaries are never sufficient alone.

Michelin independently checks raw:
- I5
- deep 52
- I13 / CC13
- Updater CC13

Nested rows must agree with totals.
A 52/52 summary with one failed nested row is RED.
A GREEN CC13 with duplicate reviewers or failed Senior check is RED.

## Routine yellows
An ACTIVE_ROUTINE is not automatically a defect.

A routine/yellow may remain non-blocking only when:
- explicitly allowlisted by project policy
- rationale is substantive
- Registry status still matches
- evidence is fresh
- packaged Registry Scanner has no unclassified blocker

This prevents cosmetic greenwashing while allowing intentionally non-compiled routines to remain routines.

## Advisories
Known non-blocking deployment advisories remain visible.
New/unclassified advisories block final GREEN until classified.

## Release result
GREEN:
- exact declared package passed all required evidence checks
- no RED/HOLD/ORANGE/YELLOW release finding remains
- bounded accepted advisories may still be listed separately

YELLOW:
- not final-release GREEN; requires explicit acceptance

ORANGE / RED / HOLD:
- release is not ready

`release_ready=true` is a recommendation to proceed to human-controlled freeze, not release approval.

## Standing gates
Michelin itself must pass:
- I5
- deep 52
- I13 / CC13
- Jerry final external package seal

## Stop rule
Once the exact package passes the Star Gate and final package seal, do not invent another permanent audit layer merely to increase the count.

Reopen only for genuine new evidence:
- architectural change
- security finding
- dependency/platform change
- provider/legal requirement
- production incident
- external user evidence

## Motto
A star is earned by the evidence, not painted on the door.
