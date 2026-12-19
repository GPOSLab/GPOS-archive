# 7GR-AM-001 — PRECISION & RULE-AUTHORITY AMENDMENT

**Status:** ACTIVE CONTROLLED AMENDMENT / PENDING CORE PROMOTION  
**Date:** 2026-09-09  
**Baseline:** 7%GR CORE v0.3 / System Memory v0.9 / CGW95 L-021  
**Owner direction:** Ilya Komarov  
**Change type:** AMEND — clarification + new control layer; no silent retirement of existing rules

---

## 1. Trigger

Repeated real use of CGW95/7%GR in software planning, PDF/document production, manuals, cards, audits and project control exposed two recurring needs:

1. The phrase **“7% Golden Rule”** can be misunderstood as requiring a literal 7% numerical change.
2. The system needs to distinguish **how strong a rule is** from:
   - the current GREEN/YELLOW/ORANGE/RED state; and
   - Evidence Strength A/B/C/D.

This amendment exists to reduce ambiguity without discarding the proven 7%GR operating model.

---

## 2. KEEP

The following remain authoritative and unchanged:

- **Evidence before confidence.**
- **No evidence = no GREEN.**
- GREEN / YELLOW / ORANGE / RED remain governance states.
- PURPLE / BLUE remain annotation/context colors.
- Evidence Strength **A / B / C / D** remains evidence classification.
- Risk-proportional assurance remains mandatory.
- Baseline → change → measure remains the improvement loop.
- Recovery/reversibility remains part of consequential engineering.
- KEEP / AMEND / RETIRE remains the revalidation model.
- LAST CALL / Stop Check remains the anti-overengineering boundary.
- The best improvement may be **no change** when the current solution is already good enough for the defined next job.

---

## 3. AMEND — WHAT “7%” MEANS

**7% is a house-name for disciplined, evidence-based improvement — not a required numerical amount of change.**

A valid 7%GR result may be:

- **0% change** — keep a proven-good solution unchanged;
- a small adjustment;
- a large correction when evidence requires it;
- a qualitative improvement that cannot be honestly reduced to a percentage.

The target is not “change by seven percent.”

The target is:

> **Make the smallest sufficient evidence-backed improvement that materially helps the defined next job, then stop when further change no longer earns its cost or reduces meaningful risk.**

---

## 4. NEW — RULE AUTHORITY CLASSES

Do **not** use A/B/C for rule strength because A/B/C/D is already reserved for Evidence Strength.

Use these three authority classes instead:

### 🔒 INVARIANT — MUST
A hard requirement or boundary.

Failure can block release/progression where applicable.

Examples:
- no corrupted output;
- no hidden/clipped required content;
- no silent destructive action;
- no bypass of stronger safety/authority gates;
- preserve released history.

### 📐 STANDARD — NORMALLY SHOULD
A controlled default that should normally be followed because it improves consistency, usability, reliability or maintainability.

Deviation is allowed only when a reason is stated and the resulting outcome remains acceptable.

Examples:
- consistent margins and heading hierarchy;
- standard document-control fields;
- preferred project structure;
- normal review sequence.

### 🎯 TARGET — AIM
A preferred outcome, tolerance, style or quality objective.

Missing it is not automatically a failure if the defined next job remains adequately served.

Examples:
- preferred typography;
- desired layout density;
- first-pass document quality target;
- convenience/visual polish goals.

**Rule Authority and Governance State are separate dimensions.**

Example:
- A 🔒 INVARIANT may currently be 🔴 RED because it is violated.
- A 🎯 TARGET may currently be 🟢 GREEN because it was achieved.
- A 📐 STANDARD may be 🟡 YELLOW when a justified deviation remains under review.

---

## 5. NEW — PRECISION CONVERGENCE PRINCIPLE

Early iterations may have wider acceptable variation.

As repeated evidence accumulates, the process should become more predictable where tighter precision is useful and proportionate.

Conceptually:

**WIDE DISPERSION → CONTROLLED DISPERSION → TIGHTER REPEATABILITY**

This does **not** mean chasing artificial perfection.

Tighter tolerance is earned only when it materially improves:
- correctness;
- usability;
- reliability;
- safety;
- recoverability;
- maintainability;
- efficiency;
- or repeatability.

If tighter precision adds ceremony or cost without meaningful value, apply **LAST CALL** and keep the simpler proven process.

---

## 6. DOCUMENT / PDF APPLICATION

The document-production track is an immediate proving ground for this amendment.

Repeated defects such as:
- table-width problems;
- small fonts;
- clipping;
- bad page breaks;
- inconsistent margins;
- poor phone readability;
- inefficient print layout;

should not be corrected manually forever.

When a correction repeats and proves useful:
1. record the failure pattern;
2. fix it;
3. Taste the Batch;
4. confirm the improvement;
5. promote the lesson into a template, preflight check or reusable rule if justified.

The aim is that future outputs require fewer owner corrections and become more predictable on the first generation.

---

## 7. MANUAL IMPACT

### Chapter 1 — Official Vocabulary
**KEEP SEALED.**
No existing L-001–L-021 term is redefined by this amendment.

### Chapter 2 — System Architecture & Operating Model
**AMEND REQUIRED.**
Any stale statement that the real 7GR CORE “does not exist yet” must be superseded in the next controlled Chapter 2 revision because 7%GR CORE v0.3 is now authoritative.

### Future 7%GR explanation
Add:
- non-literal meaning of “7%”;
- Rule Authority classes: 🔒 INVARIANT / 📐 STANDARD / 🎯 TARGET;
- Precision Convergence Principle;
- separation between Rule Authority, Governance State, and Evidence Strength.

---

## 8. CORE PROMOTION GATE

This amendment may be used as an active controlled clarification immediately.

Promotion into **7%GR CORE v0.4** requires:
1. compatibility review against v0.3;
2. no collision with existing status/evidence semantics;
3. practical use in more than one work type where feasible;
4. confirmation that the added concepts reduce ambiguity or recurring friction;
5. updated machine-readable contract if required;
6. preservation of v0.3 as the prior known-good release.

Until promotion:
- CORE v0.3 remains the authoritative core;
- 7GR-AM-001 is the active amendment under test;
- no silent rewrite is permitted.

---

## 9. 7%GR VERDICT

🟢 **KEEP:** 7% Golden Rule identity and operating philosophy  
🟢 **AMEND:** explanation of what “7%” means  
🟢 **ADD:** Rule Authority layer  
🟢 **ADD:** Precision Convergence Principle  
🟢 **KEEP:** existing traffic-light and Evidence Strength systems  
🟡 **TEST:** cross-domain usefulness before Core v0.4 promotion  
🔴 **DO NOT:** retire 7%GR merely because the explanation became more precise

---

## 10. OWNER-FACING SHORT FORM

> **7% does not mean “change it by seven percent.”**  
> It means: improve only what materially helps, prove the improvement, preserve what already works, tighten precision when evidence earns it, and stop when more change stops buying real value.

**AMENDMENT COMPLETE — READY FOR PRACTICAL USE / CORE PROMOTION PENDING EVIDENCE**
