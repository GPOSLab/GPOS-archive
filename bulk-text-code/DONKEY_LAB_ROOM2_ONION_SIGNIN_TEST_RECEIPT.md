# 🧅 Donkey Lab — Room 2 — Onion Test Receipt

**Target:** Beerlicity frozen frontend v11.12 — Sign In garbage/blank input behavior  
**Method:** Onion Testing  
**Mode:** Inspection only; no repair; no backend mutation

## Layer 1 — Outer behavior
Bart + Lisa Test 5 had already established that blank or malformed Sign In input reaches the same generic Demo Mode message instead of an input-specific rejection.

**Result:** CONFIRMED from current GPOS pair-test record.

## Layer 2 — Interface structure
Frozen v11.12 source inspection found:
- email input uses `type="email"` and `autocomplete="email"`;
- password input uses `type="password"` and `autocomplete="current-password"`;
- neither input has `required`;
- the auth card is a `div`, not a `form`;
- the Sign In button is handled directly by JavaScript.

**Result:** The UI contains useful input types, but it does not establish a normal form-validation gate.

## Layer 3 — Submit mechanism
The `signin-submit` handler does not read either field value. It immediately shows:

`Demo Mode: sign-in is disabled until live accounts are connected.`

**Result:** Blank, malformed, or plausible-looking credentials all take the same demo code path.

## Layer 4 — Root cause / verified limit
The current demo intentionally short-circuits real authentication. Because the click path does not inspect values or submit through a validating form, the demo cannot prove production-ready email/password validation.

This is not a current real-auth vulnerability because the v11.12 demo does not authenticate anyone. It is a future live-auth acceptance requirement.

## Tool Room evidence
- Exact frozen baseline inspected: `BEERLICITY-FINAL-FRONTEND-v11.12.zip`.
- Existing Chromium was tried for a dynamic reproduction without installing anything.
- Managed Chromium blocked both localhost and local-file loading, so live browser reproduction on this bench was unavailable.
- That environment limitation is preserved separately from the Beerlicity finding.

## Acceptance requirement for future live auth
Before a real authentication request is sent:
1. email and password must be required;
2. malformed email must be rejected cleanly;
3. password presence/minimum policy must be enforced as applicable;
4. user-facing errors must remain generic enough not to reveal whether an account exists;
5. backend validation remains authoritative even if client validation exists.

## Traffic lights
- 🟢 GREEN — generic demo response still avoids account-existence leakage; Onion Testing found the exact frontend mechanism efficiently.
- 🟡 YELLOW — live/runtime auth validation remains unproven; managed Chromium prevented local dynamic reproduction on this bench.
- 🟠 ORANGE — production inheriting the same no-validation submit path would be an acceptance blocker.
- 🔴 RED — none for the frozen demo itself because no real authentication occurs.
- 🟣 PURPLE — deeper backend peeling is unnecessary for this finding unless a live-auth implementation is being tested.

## Verdict
**ONION TEST: PASS / USEFUL.**

The method materially improved the finding: it moved from “garbage input is accepted by the demo” to the precise mechanism and a bounded future acceptance requirement, then stopped before unnecessary backend archaeology.

**Perk check:** no perk awarded from one Onion run. Candidate evidence only.

**LAST CALL:** seal this Onion test unless new live-auth evidence reopens it.
