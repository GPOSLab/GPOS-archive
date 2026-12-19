# WIN95 JENNY — ARCHITECTURE & MIGRATION GUARD CONTRACT v0.2

Status: RELEASE CANDIDATE
Implementation: Jenny v0.4
Shortcut: JENNY
Parent: WIN95

## Purpose
Jenny is the architecture/migration proof layer in front of backend change.

She answers:
- Is the declared architecture snapshot complete?
- Do all affected components exist in that snapshot?
- Are dependency deltas reflected in the proposed graph?
- Are there cycles or dangling dependency targets?
- Is a removal/deprecation safe for live consumers?
- Does a migration start from the actual current ordered head?
- Is migration history internally consistent?
- Are compatibility and rollback claims backed by dedicated evidence?
- Does the change preserve frozen project boundaries?
- Which specialists/checks must Chef route next?

## Reusable core
Reusable across projects:
- dependency graph validation
- cycle detection
- dangling dependency-node detection
- affected-component / graph-footprint consistency
- dependency-add/remove delta consistency
- migration ID/history/head validation
- destructive migration recovery rules
- compatibility evidence
- rollback evidence
- frozen-boundary handling
- unknown-domain fail-closed routing
- project-adapter matching
- Chef-compatible finding output

## Project adapter
Project-specific rules live outside the core engine.

Beerlicity adapter currently defines:
- server financial authority
- Ledger integrity
- Auth/RLS boundary
- provider idempotency
- atomic payout boundary
- no financial localStorage truth
- risk-selected specialist routing
- forbidden automatic actions

Future projects replace these assumptions.

## Evidence requirements
General evidence_refs must be current.

HIGH/CRITICAL changes additionally require:
- architecture_evidence_refs

Compatibility marked PASS requires:
- compatibility_evidence_refs

Rollback marked PROVEN requires:
- rollback_evidence_refs

Migrations require:
- ordered known_migrations
- current_head
- head_evidence_refs
- predecessor == current_head
- current_head == final ordered known migration
- unique migration history
- migration_id not already present

A label such as PASS/PROVEN/current_head without dedicated evidence is never GREEN.

## Architecture rules
Jenny detects:
- dependency cycles
- referenced dependency targets missing as graph nodes
- affected components missing from graph nodes
- dependency additions absent from proposed graph
- dependency removals still present in proposed graph
- undeclared change footprint
- removal/deprecation with live consumers
- frozen-boundary violation/weaken/bypass
- unknown frozen-boundary action
- unknown HIGH/CRITICAL project domains

## Migration rules
RED:
- duplicate migration ID
- duplicate migration history
- missing predecessor
- current head absent from history
- current head not history tail
- predecessor not current head
- production auto-apply requested
- HIGH/CRITICAL destructive migration without proven recovery

HOLD:
- current head lacks evidence
- architecture snapshot lacks evidence
- compatibility PASS lacks evidence
- rollback PROVEN lacks evidence
- malformed migration/graph/footprint/assertion/action data
- unknown HIGH/CRITICAL domain

## Result meanings
GREEN — current declared evidence supports the analyzed architecture/migration claims
YELLOW — explicit residual uncertainty; reviewable
ORANGE — significant unresolved architectural risk
RED — evidence-backed unsafe condition
HOLD — evidence is insufficient, stale, malformed, contradictory, or unsupported

GREEN means only what Jenny analyzed. It is not release approval.

## Safety
Jenny may analyze and report.
Jenny may not:
- run production migrations
- mutate database state
- mutate Ledger/Pints/payouts
- approve release
- silently invent dependencies
- silently modify project architecture rules
- execute automatic bans/payouts/policy acceptance

## Chef handoff
Jenny outputs Chef-compatible evidence-backed findings:
- finding_id
- source=Jenny
- status
- subject_key
- root_cause_key
- summary
- evidence_refs
- evidence_current

Chef owns cross-check correlation/stop logic.

## Motto
Map the cellar before moving the barrels.
