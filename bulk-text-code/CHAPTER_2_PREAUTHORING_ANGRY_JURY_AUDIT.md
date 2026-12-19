# CGW95 CHAPTER 2 - PRE-AUTHORING ANGRY JURY AUDIT

Target: Chapter 2 Working Blueprint / Handoff
Method: project-specific 13-perspective Angry Jury
Status: completed before RC1 authoring

## 1. Technical-document specialist - GREEN after required revisions
Finding: the 2.1-2.13 skeleton is coherent, but the chapter needs controlled normative words (MUST/MUST NOT/SHOULD/MAY), explicit cross-chapter ownership, and repeatable section patterns.
Action: add normative-language box; state Chapter 1 owns vocabulary definitions; Chapter 2 owns architecture/behavior; use consistent Purpose -> Rule -> Technical mapping -> Example/Failure pattern.

## 2. Legal/compliance-document reviewer - GREEN after required revisions
Finding: character names and house language can be mistaken for authority or affiliation; personal names should not appear in generic narrative.
Action: keep personal name only in formal publication metadata; retain third-party-reference disclaimer; state characters are mnemonic cues only.

## 3. Document-control/configuration-management specialist - ORANGE repaired in design
Finding: historical Library records include older material calling itself a current 7%GR CORE, while the current chapter boundary says the first real 7GR_CORE has not been created. A filename or README can therefore mislead a future operator.
Action: add explicit current-state authority rule; historical-file caution; candidate != baseline; existence/location/name != authority; unresolved conflicts trigger Stale Bread/WTFK/Fog of War rather than silent selection.

## 4. Software/systems architect - GREEN after required revisions
Finding: blueprint has good components but needs explicit authority/data-flow relationships, not just a list of zones.
Action: add system-zone map, authority matrix, input/output/boundary fields, and lifecycle entry/exit states.

## 5. Security/threat-model reviewer - GREEN after required revisions
Finding: approval, automation, character routing, and status colors must never imply hidden authority.
Action: define fail-closed behavior; GREEN != permission; Stamp #34 != bypass; automation only within pre-authorized bounded scope; missing authority -> HOLD/YELLOW/RED as appropriate.

## 6. QA/regression engineer - GREEN after required revisions
Finding: promises must be testable and failures need defined loops.
Action: every lifecycle stage gets entry/output/evidence/failure route; every audit gets PASS/FAIL/response/stop; regression failure causes reclassification and retest.

## 7. Evidence/audit specialist - GREEN after required revisions
Finding: evidence quality needs a hierarchy and conflict handling.
Action: define provenance, freshness, integrity, relevance, completeness, reproducibility, version identity; preserve conflicting evidence; strong claims require proportionate proof.

## 8. Operations/recovery specialist - GREEN after required revisions
Finding: rollback is unsafe when no trustworthy known-good state exists; interrupted work and partial writes need explicit handling.
Action: add HOLD, partial-state containment, recovery record, retest, and rule that Nostalgia is allowed only to a verified known-good state.

## 9. Integration/developer-handoff reviewer - GREEN after required revisions
Finding: handoffs need a stable schema and ownership field.
Action: define WHAT CHANGED / EVIDENCE / CURRENT STATE / WHAT REMAINS / NEXT ACTION / WARNINGS / DEPENDENCIES / OWNER.

## 10. Non-technical first-time reader - GREEN after required revisions
Finding: a beginner needs an immediate answer to "what are we building?", "what is Core?", and "do I have to learn all this?"
Action: use "project control and assurance system"; explain future Core as the locked cellar shelf for proven universal material; add no-memorization rule and 30-second orientation.

## 11. PDF/information-design/accessibility reviewer - GREEN design requirement
Finding: Chapter 1 experience showed tables become cramped when row height/padding is too small.
Action: use narrow/mobile-safe tables only; increased cell padding; vertical centering; cue cells centered; explanatory text left-aligned; text always accompanies symbols; avoid wide multi-column matrices.

## 12. Technical editor/terminology librarian - GREEN after required revisions
Finding: 7%GR, 7% Gold, and future 7GR_CORE can be confused. "Core" also appears casually in role descriptions.
Action: define the three terms once; reserve uppercase 7GR_CORE for the future controlled baseline; use "primary responsibility cue" for characters; Tom = Tom the Cat; registrar role name remains TBD.

## 13. Adversarial contrarian - GREEN after required revisions
Finding: dramatic audit names can become theater; old successful-looking packages can appear authoritative; a GREEN result can be mistaken for approval.
Action: add "audit name is not proof" rule, historical-file conflict example, status-vs-authority rule, and explicit stopping/consumer requirements.

# Pre-authoring verdict

GREEN - blueprint may proceed to RC1 authoring only with the above revisions incorporated.
No approval seal or Owner's Production Stamp #34 is permitted at this stage.
