# GPOS AntiSKID / TOOL006 — Sanity connection, source-only local candidate

**2026-10-29 Toronto | no production activation | existing GPOS machinery only**

This is a bounded **modified front door for existing TOOL006 Slice03**, not a new Sanity Department, Sanity Fairy, standalone tool, or ChatGPT-wide automatic hook.

## Problem repaired

Previous explicit local AntiSKID front door's normal and intentionally failed-QA runs both ended with top-level `VERIFIED_EXPLICIT_LOCAL_ENTRYPOINT`. This was misleading when the QA incident deliberately remained unresolved. The console also used `EXPLICIT_ENTRYPOINT_PASS` regardless of unresolved QA state.

## Surgical change

Add `anti_skid_sanity_connection` at the existing delivery-reconciliation point, **after the prior AntiSKID worker-effect verifier, and before the existing Chat Catcher intake**. It checks already-proven scope, worker count, absence of fake chat authentication, frozen CURRENT disclosure, no GPOS production mutation, and consistency of QA incident status. It returns an auditable method receipt; it **does not** dispatch any new actor/worker or change authorization.

A routine handoff receives `LOCAL_SANITY_VERIFIED` and `VERIFIED_EXPLICIT_LOCAL_ENTRYPOINT`. A deliberately unresolved QA incident receives `LOCAL_QA_INCIDENT_UNRESOLVED_HOLD`, including the console's final status. The original lower-level Slice02 worker self-test still says PASS for its tested worker operations; do not misinterpret that as overall incident closure.

## Source reproduction

The supplied `GPOS_AntiSKID_SanityConnection_SourceOnly_2026-10-29.py` replaces only `gpos_tool006_frontdoor_slice03.py` in a **disposable extraction** of the preserved original `GPOS_TOOL006_Interconnection_Slice03_2026-10-25.zip`; carry forward the exact existing AntiSKID pre-work `SCOPED_CURRENT/` snapshot from the protected October 29 candidate first. It is deliberately not a standalone program. Do not install it on Grandma, Grandpa, KeyGen or any production target. 

Precondition: offline Linux environment with existing LAB06 Linux worker, original Slice03 component tree, original Slice02 adapter, original Chat Catcher v0.2 and Learning Runtime v0.5; no new app, SDK or network.

The provided `.diff` shows the exact minimal source delta from the earlier `GPOS_AntiSKID_TOOL006_Slice03_Prework_SourceOnly_2026-10-29.zip`. All other files are merely the receipt/tests for this disposable trial.

## Proof and limits

- Real local normal LAB06 worker: four verified successes, Sanity local PASS.
- Real local deliberately negative LAB06 worker: five successes, one expected QA refusal, Sanity incident HOLD; no false top-level PASS.
- Donkey 16 changed-seam synthetic adversarial checks PASS (no additional worker launches).
- Separate same-sandbox independent source/return audit 28/28 PASS.
- Prior AntiSKID pre-work seven refusals and postwork 22 mutations are historical unchanged evidence; **not rerun**.
- No authenticated ChatGPT conversation origin, auto-routing to roles, new Fairy, installed Sanity Dept, live CURRENT freshness, new lesson approval, Owner signing/release permission or successful production change.
- Existing R-014F remains OPEN for later naturally triggered cross-project proof.

**NEXT:** In normal authorized GPOS jobs, use existing Mission Control Sanity/claim scan and evidence routes without Owner reminding; record real unprompted application. Do not simulate a native ChatGPT arrival hook or request Owner manual file juggling.
