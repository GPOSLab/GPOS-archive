# C2 — 13×13 — TECHNICIAN SYSTEM MAPPER — v0.1

**Target:** TSM-001 Technician System Mapper  
**Date:** 2026-09-09  
**Mode:** C2 / 13×13  
**Purpose:** Deep pre-build review of the parked concept. This is design assurance, not operational authorization.

## Legend

- **G = GREEN** — sound principle / safe to preserve or design around.
- **Y = YELLOW** — feasible but requires evidence, design work, verification or organizational constraints.
- **R = RED** — prohibited boundary for this capability.

## A. Authority / Regulatory Boundary

1. 🟢 **G** — Approved source remains explicit authority.

2. 🟢 **G** — Derived view is labeled non-authoritative aid.

3. 🟡 **Y** — Exact approved-data classes and organizational rules must be mapped before real deployment.

4. 🔴 **R** — No automatic maintenance approval or return-to-service decision.

5. 🔴 **R** — No generated value may override a published limit/tolerance/pressure.

6. 🟡 **Y** — Source revision/currentness check must exist before consequential use.

7. 🟡 **Y** — Conflicting sources must force HOLD/WTFK reconciliation.

8. 🟢 **G** — System must preserve distinction: source fact vs technician annotation vs machine inference.

9. 🟡 **Y** — Any procedure-like output needs a visible source reference and human verification gate.

10. 🔴 **R** — No claim that generated checklist itself is approved maintenance data.

11. 🟡 **Y** — Organization-specific quality procedures may impose additional gates.

12. 🟢 **G** — Training/explanatory mode can be separated from maintenance-use mode.

13. 🟢 **G** — Authority boundary can be encoded as a hard architectural invariant.

## B. Source Provenance / Revision Control

1. 🟡 **Y** — Capture document identity, revision, date and figure/page.

2. 🟡 **Y** — Record whether source is approved, reference-only, training, or unknown.

3. 🟡 **Y** — Store source fingerprint/hash where permitted.

4. 🟡 **Y** — Preserve page/region anchors for every extracted fact.

5. 🟡 **Y** — Detect missing pages/partial scans before interpretation.

6. 🟡 **Y** — Warn on unreadable revision blocks.

7. 🟡 **Y** — Support superseded-source marking without deleting history.

8. 🟢 **G** — Never silently overwrite prior derived maps.

9. 🟡 **Y** — Link derived output to exact source snapshot.

10. 🟡 **Y** — Support manual comparison between revisions.

11. 🟡 **Y** — Mark technician-added notes as separate evidence layer.

12. 🟡 **Y** — Mark machine-inferred relations separately from explicit source relations.

13. 🟢 **G** — A provenance-first data model is compatible with GPOS Evidence Before Confidence.

## C. Image / OCR / Extraction

1. 🟡 **Y** — Digit recognition must be confidence-scored.

2. 🟡 **Y** — Decimal points, minus signs and units require special verification.

3. 🟡 **Y** — Item numbers and callouts require source-region anchoring.

4. 🟡 **Y** — Arrows/flow direction require geometry-aware extraction.

5. 🟡 **Y** — Color cannot be assumed to be authoritative source semantics.

6. 🟡 **Y** — Handwriting and print must remain distinct layers.

7. 🟡 **Y** — Unreadable text must return UNKNOWN, not guessed completion.

8. 🟡 **Y** — Rotated/warped photographed pages require correction or rejection.

9. 🟡 **Y** — Symbol libraries may vary by OEM/manual and cannot be globally assumed.

10. 🟡 **Y** — OCR confidence alone is insufficient for safety-critical values.

11. 🟡 **Y** — Human confirmation UI is required for critical extracted values.

12. 🟢 **G** — Extraction can start with non-critical structural labels in a harmless prototype.

13. 🔴 **R** — No autonomous execution from unverified OCR output.

## D. Semantic Graph / Data Model

1. 🟢 **G** — Represent components as nodes with stable local IDs.

2. 🟢 **G** — Represent ports/connections as explicit edges.

3. 🟡 **Y** — Represent directionality as explicit/derived/unknown, not a single undifferentiated field.

4. 🟡 **Y** — Support pressures/flows/units as sourced attributes.

5. 🟢 **G** — Separate source objects from technician-note objects.

6. 🟢 **G** — Separate inferred relationships from explicit relationships.

7. 🟡 **Y** — Support multiple circuit memberships for shared components.

8. 🟡 **Y** — Handle valves whose state changes topology.

9. 🟡 **Y** — Handle temporary test equipment not present in component IPL.

10. 🟡 **Y** — Handle dashed/optional/conditional paths.

11. 🟡 **Y** — Handle external boundary connections and facility/test-stand equipment.

12. 🟢 **G** — Keep the model small enough for explainable traceability.

13. 🔴 **R** — Do not collapse uncertainty into a falsely complete graph.

## E. Units / Numbers / Numerical Integrity

1. 🟡 **Y** — Store original unit exactly as source.

2. 🟡 **Y** — Any unit conversion must preserve original plus converted value.

3. 🟡 **Y** — Conversions need deterministic tested math, not free-text inference.

4. 🟡 **Y** — Ranges need inclusive/exclusive semantics where source specifies them.

5. 🟡 **Y** — Approximate values must remain marked approximate.

6. 🟡 **Y** — Gauge ranges must not be confused with required test pressures.

7. 🟡 **Y** — Nominal, limit, setpoint and observed value need separate types.

8. 🟡 **Y** — Zero/negative/sign-sensitive values need second-pass validation.

9. 🟡 **Y** — Thousands separators/decimal separators need locale handling.

10. 🟡 **Y** — Pressure reference type (gauge/absolute/differential) cannot be assumed.

11. 🟡 **Y** — Temperature compensation/context cannot be invented.

12. 🟢 **G** — Exact-value verification can be implemented as a dedicated hard gate.

13. 🔴 **R** — Never infer a missing numeric limit from neighboring values.

## F. Circuit / Topology Reasoning

1. 🟡 **Y** — Distinguish source-explicit path from inferred continuity.

2. 🟡 **Y** — Account for valve state when tracing flow.

3. 🟡 **Y** — Account for check valves/restrictions/filters where symbols are known.

4. 🟡 **Y** — Do not infer real-world pressure from diagram adjacency alone.

5. 🟡 **Y** — Allow multiple possible paths under uncertainty.

6. 🟡 **Y** — Support inlet/return/fill/test/measurement groupings as labels, not universal assumptions.

7. 🟡 **Y** — Trace interruptions should be surfaced as gaps.

8. 🟡 **Y** — Cross-page connectors require explicit linking.

9. 🟡 **Y** — Off-sheet references require source navigation, not invented completion.

10. 🟢 **G** — Path highlighting is a useful technician-facing derived view.

11. 🟡 **Y** — Troubleshooting suggestions must identify which edges/components are source facts vs reasoning.

12. 🔴 **R** — No automatic fault isolation claim without validated system model and evidence.

13. 🟢 **G** — Topology reasoning is feasible as a later bounded module.

## G. Human Factors / Technician View

1. 🟢 **G** — Color grouping has demonstrated practical value in E-TSM-001.

2. 🟢 **G** — Text labels must accompany color so meaning survives grayscale/color-vision differences.

3. 🟢 **G** — One-page bench view should prioritize connections and values needed at point of work.

4. 🟡 **Y** — Dense schematics need zoom/reflow strategy on phones.

5. 🟡 **Y** — Wide diagrams may require landscape/sectioned views rather than shrinking text.

6. 🟢 **G** — Legend must distinguish source, technician annotation and machine inference.

7. 🟢 **G** — Critical values should be visually tied to source anchors.

8. 🟡 **Y** — Interactive highlighting should never hide unselected branches without clear indication.

9. 🟡 **Y** — Checklist sequencing must not imply source sequence unless source explicitly defines it.

10. 🟢 **G** — Print outputs should follow existing PDF strict-release principles when formally released.

11. 🟢 **G** — Undo/rollback of annotations should be simple.

12. 🟡 **Y** — Normal-technician usability testing is required before promotion.

13. 🟢 **G** — The tool should reduce cognitive load, not decorate the schematic.

## H. Safety / Failure Modes

1. 🟡 **Y** — Wrong port mapping is a primary hazard to test against.

2. 🟡 **Y** — Wrong pressure/tolerance extraction is a primary hazard to test against.

3. 🟡 **Y** — Wrong valve state inference is a primary hazard to test against.

4. 🟡 **Y** — Stale/superseded source is a primary hazard to test against.

5. 🟡 **Y** — Dropped off-page continuation is a primary hazard to test against.

6. 🟡 **Y** — Ambiguous symbol interpretation must force YELLOW.

7. 🟡 **Y** — Missing unit must force YELLOW.

8. 🟡 **Y** — Contradictory values must force WTFK/HOLD.

9. 🟡 **Y** — Confidence display must not be mistaken for authorization.

10. 🔴 **R** — No direct equipment actuation from interpreted schematic.

11. 🔴 **R** — No bypass of independent inspection/QA required by organization.

12. 🟢 **G** — Failure-mode catalogue can be built before any operational prototype.

13. 🟢 **G** — Safe-fail behavior is to withhold a conclusion, not to guess.

## I. Privacy / IP / Data Handling

1. 🟡 **Y** — Determine ownership/permission before ingesting manuals.

2. 🟡 **Y** — Default real maintenance data to private/local handling where required.

3. 🔴 **R** — Do not publish proprietary pages as examples without authorization.

4. 🟡 **Y** — De-identify company/customer/serial/work-order data in development datasets.

5. 🟡 **Y** — Define retention/deletion for source images and derived artifacts.

6. 🟡 **Y** — Separate personal notes from enterprise technical records.

7. 🟡 **Y** — Access control may be required for shared deployments.

8. 🟡 **Y** — Audit who exported/shared derived technical maps if organizationally required.

9. 🟡 **Y** — Synthetic/de-identified schematics should be preferred for public demos.

10. 🟢 **G** — The concept can be prototyped without using proprietary content.

11. 🟡 **Y** — External model/service use must be explicitly permitted for the data class.

12. 🟢 **G** — No data needs to be added to universal CORE.

13. 🔴 **R** — No silent reuse of private technical documents for unrelated purposes.

## J. GPOS Architecture / Integration

1. 🟢 **G** — Fits as Workbench/domain capability rather than universal CORE.

2. 🟢 **G** — Does not require a new Master Map stage.

3. 🟢 **G** — Can inherit Evidence Before Confidence and RYG gates.

4. 🟢 **G** — Can use existing controlled-change doctrine if later implemented.

5. 🟢 **G** — Can use Dirty Fingers/read-only mode for initial source inspection.

6. 🟢 **G** — Can use Camera/audit language for reviewable derivation logs.

7. 🟢 **G** — Can use WTFK/HOLD for contradictory source evidence.

8. 🟢 **G** — Can use Stale Bread for revision/currentness concerns.

9. 🟢 **G** — Can use Phone/Laptop lanes for view-generation vs heavy processing.

10. 🟡 **Y** — Needs a dedicated domain profile rather than aviation rules leaking into universal logic.

11. 🟡 **Y** — Needs interface contract with document parser / graph engine / renderer.

12. 🟡 **Y** — Needs clear storage boundary if implemented in WIN95 environment.

13. 🟢 **G** — Parking now avoids premature monolithic expansion.

## K. Audit / Versioning / Rollback

1. 🟢 **G** — Every generated map should have its own version ID.

2. 🟢 **G** — Source snapshot and derived version should be linked.

3. 🟢 **G** — Edits should be attributable where practical.

4. 🟢 **G** — Prior outputs should remain recoverable.

5. 🟢 **G** — No silent overwrite of released/approved internal aids.

6. 🟡 **Y** — Difference view between map versions should be available later.

7. 🟡 **Y** — Source revision changes should invalidate or revalidate dependent maps.

8. 🟡 **Y** — Critical extracted-value changes should be specially highlighted.

9. 🟢 **G** — Rollback to known-good derived view is architecturally straightforward.

10. 🟡 **Y** — Exported print/PDF should embed source/revision metadata.

11. 🟡 **Y** — Audit logs must be privacy-proportionate, not surveillance for its own sake.

12. 🟢 **G** — Evidence receipts can record test results and promotion decisions.

13. 🟢 **G** — Change history fits GPOS Seal the Barrel / Nostalgia model.

## L. Testing / Validation

1. 🟢 **G** — Create a ground-truth set from authorized/synthetic schematics.

2. 🟡 **Y** — Score text extraction separately from topology extraction.

3. 🟡 **Y** — Score numeric-value accuracy separately and more strictly.

4. 🟡 **Y** — Score port/component linkage accuracy.

5. 🟡 **Y** — Score directionality accuracy.

6. 🟡 **Y** — Score source-anchor completeness.

7. 🟡 **Y** — Test unreadable/blurred/rotated inputs.

8. 🟡 **Y** — Test conflicting annotations and source values.

9. 🟡 **Y** — Test multi-page/cross-reference diagrams.

10. 🟡 **Y** — Test grayscale print and mobile readability.

11. 🟡 **Y** — Run technician usability review against actual bench workflow.

12. 🟡 **Y** — Define stop thresholds before calling any version operational.

13. 🟢 **G** — A harmless prototype can be objectively measured before any maintenance-use claim.

## M. Deployment / Scope Control

1. 🟢 **G** — First prototype should be read-only and non-operational.

2. 🟢 **G** — First prototype should use synthetic/de-identified/authorized data.

3. 🟢 **G** — First deliverable should be source map + traceability, not troubleshooting automation.

4. 🟡 **Y** — Checklist generation comes only after extraction accuracy is demonstrated.

5. 🟡 **Y** — Troubleshooting reasoning comes after validated topology representation.

6. 🔴 **R** — Hardware control remains out of scope.

7. 🔴 **R** — Maintenance sign-off remains out of scope.

8. 🟢 **G** — No new project stage is needed.

9. 🟢 **G** — No new universal vocabulary is needed.

10. 🟢 **G** — Reopen from PURPLE only on explicit evidence trigger.

11. 🟡 **Y** — C3/Angry Jury should be run before any operational pilot.

12. 🟡 **Y** — A security/privacy review is required before using real proprietary datasets.

13. 🟢 **G** — LAST CALL: stop at a small proven mapper before adding broad AI-maintenance ambitions.

## C2 count / interpretation

- Total checks: **169**
- GREEN: **55**
- YELLOW: **101**
- RED: **13**


The large YELLOW population is expected: the idea is still pre-build and many controls are implementation requirements, not defects. RED items are intentional hard boundaries, not failures to “fix.”


## C2 verdict

**🟢 KEEP THE IDEA / 🟣 REMAIN PARKED / 🟡 BUILD NOT YET AUTHORIZED.**

C2 confirms that the idea has strong practical value and a clean GPOS architectural home, but it must be developed as a **traceable representation tool**, not as an autonomous maintenance authority. The safe smallest future prototype is: **authorized or synthetic source → extracted source map → explicit source anchors → human verification → technician-facing visualization.**


### Required gates before any future prototype leaves PURPLE

1. authorized/de-identified test dataset;
2. source revision/provenance model;
3. exact-value verification gate;
4. UNKNOWN/HOLD behavior for uncertainty;
5. private/proprietary-data handling decision;
6. read-only architecture;
7. measurable ground truth;
8. C3/Angry Jury before any operational pilot.


## Progress / scope control

- **Concept definition after C2:** ~75%
- **Operational implementation:** 0%
- **GPOS overall roadmap completion:** unchanged

🔔🍺 **LAST CALL on expansion for now:** the idea is defined deeply enough to preserve. Do not add features until real evidence triggers Back to the Future revalidation.
