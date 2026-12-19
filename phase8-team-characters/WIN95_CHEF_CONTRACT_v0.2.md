# WIN95 CHEF DISPATCH & CORRELATION ENGINE — CONTRACT v0.2

Status: RELEASE CANDIDATE
Implementation: Chef v0.3
Shortcut: CHEF

## Purpose
Chef is WIN95's traffic controller. It reduces audit overload while preserving risk coverage and contradictory evidence.

## DISPATCH
Chef selects the smallest sufficient set of existing checks from explicit:
- work ID
- risk: LOW / MEDIUM / HIGH / CRITICAL
- affected domains
- milestone/release flags
- explicitly requested/excluded checks

Chef never infers that a selected check passed.

### Control readiness vocabulary
VERIFIED_CONTROL
ROUTINE_CONTROL
TRIAL_CONTROL
UNAVAILABLE_CONTROL

These describe the checker, not the result of running the checker.
GREEN is reserved for actual current correlated evidence.

### Fail-closed dispatch
- malformed Registry/routing/work item -> HOLD
- duplicate Registry ID/name -> HOLD
- unknown HIGH/CRITICAL domain -> HOLD
- unknown LOW/MEDIUM domain -> REVIEW
- required control explicitly excluded -> HOLD
- PLANNED required/requested control -> HOLD
- audit budget exceeded -> REVIEW, never silently trim a required control
- stale/unknown coverage never becomes READY by assumption

### Gates vs reviewers
Reviewers are people/lenses.
CC13 is a gate/procedure and is reported separately under `gates`.

CC13 triggers:
- milestone
- prepublication
- release
- explicit_cc13

Night Shift is scheduling context, not a duplicate audit family.

## CORRELATE
Chef groups findings only by explicit `root_cause_key`.
Text similarity alone never merges findings.

Chef preserves:
- source
- finding ID
- subject
- evidence reference
- highest severity
- independent source count
- contradictions

Severity precedence:
RED > ORANGE > YELLOW > BLUE > GREEN

Twelve GREEN opinions cannot erase one evidence-backed RED.

### Evidence rules
- evidence_refs required
- evidence_current=true required for current confidence
- stale GREEN -> HOLD
- duplicate finding IDs -> HOLD
- GREEN conflicting with RED/ORANGE/YELLOW on the same normalized subject -> contradiction / HOLD

### Residual yellow stop rule
Chef may recommend STOP_WITH_DOCUMENTED_RESIDUALS only when:
- no RED
- no ORANGE
- no contradiction
- no stale evidence
- every remaining YELLOW root cause is explicitly listed as an accepted residual risk

Otherwise: CONTINUE_FIX_OR_RESOLVE.

## Safety
Chef cannot:
- execute production mutations
- modify Ledger/Pints/payouts
- approve releases
- manufacture evidence
- make PLANNED controls look available
- turn checker readiness into a result
- silently discard a minority RED
- add Group E/F/G after CC13 without genuinely new risk evidence

## Reusable-project boundary
Unknown project domains must be explicitly routed through a project adapter/routing rule.
Chef must not assume Beerlicity rules apply to unrelated projects.

## Motto
Use the smallest sufficient brigade.
Correlate evidence, not opinions.
