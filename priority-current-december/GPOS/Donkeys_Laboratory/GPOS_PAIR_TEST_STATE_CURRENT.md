# GPOS / Beerlicity Pair-Test State — CURRENT

Updated: 2026-09-12
Status: ACTIVE EXPERIMENT — one test at a time
Current pair: Bart + Lisa
Target: Beerlicity frontend v11.12 / current public demo surface

## Execution rules
1. Run exactly ONE distinct test at a time.
2. Show result to Owner using traffic lights, then stop.
3. Check for an accidental perk after every completed test.
4. Save this state after every completed test before continuing.
5. Test depth is evidence-driven, not count-driven. Continue while a new scenario can expose a distinct failure mechanism, interaction, corroboration, or useful evidence. Stop at saturation when another test would only duplicate known evidence.
6. Do not repair during this experiment; preserve findings for later correlation/remediation.
7. Report in HUMAN / half-ass English by default: short, simple, natural, conversational, and easy to follow. No professor/robot report voice unless technical depth is actually needed. Keep the traffic lights and evidence, but explain them like a normal person.

## Active known perk
### Troublemaker's Proof — KEPT
Pair: Bart + Lisa
Mechanism: BYPASS / MISCHIEF -> MISSING REQUIREMENT -> EXPLICIT ACCEPTANCE TEST
Status: KEPT by Owner.
Note: Repeated successful use may strengthen this perk; do not invent a second perk unless a genuinely different interaction mechanism emerges.

## Completed tests

### Test 1 — Where did my evidence go?
Scenario: Bart submits a Missing Pints claim with all available evidence fields populated; Lisa follows the claim into Support Tickets and checks whether submitted evidence survives the handoff.
Observed behavior: The form collects Offer/Provider, completion date, transaction/reference ID, and explanation. The saved demo claim retains only case ID, offer, status, and a display date. Completion date, reference ID, and explanation do not survive in the demo claim record/ticket view.
Traffic lights:
- RED: none for current Demo Mode.
- ORANGE: would become material if a production support backend inherited this evidence-loss behavior.
- YELLOW: real finding — input exists but required evidence is dropped during persistence/handoff.
- GREEN: unique case ID, Submitted status, confirmation state, and Support Tickets route exist.
Perk check: Troublemaker's Proof fired. No new perk.
Verdict: PRESERVE FINDING. Pair remains ACTIVE.

### Test 2 — Can Bart enter without giving the Front Door anything?
Scenario: Bart opens Create Account, leaves display name/email/password blank and House Rules & Policies unchecked, then presses Create Account. Lisa checks whether the stated registration requirements are actually enforced before the flow advances.
Observed behavior: The registration UI asks for display name, email, password and policy acceptance, but the current demo handler routes register-submit directly to the Verify Your Email screen without validating those inputs or the checkbox.
Traffic lights:
- RED: none for current Demo Mode because no real account is created.
- ORANGE: production acceptance blocker if live registration ever permits the same path; required identity/auth fields and policy acceptance must be server-authoritative and validated.
- YELLOW: current demo flow visually implies successful registration progression despite missing inputs/consent, so preserve as a backend acceptance-test requirement.
- GREEN: Verify Your Email stage exists and explicitly says protected reward/payout actions require verification.
Perk check: Troublemaker's Proof fired again: bypass -> missing enforcement -> acceptance test. No new perk yet.
Verdict: PRESERVE FINDING. Pair remains ACTIVE.

## Current pair status
Bart + Lisa tests completed in this one-by-one sequence: 6
Saturation: NOT REACHED
Pair verdict: ACTIVE / CONTINUE WHEN OWNER SAYS GO

### Test 3 — Can Bart make Beerlicity tell him whether an email exists?
Scenario: Bart opens Forgot Password and uses a nonsense/random email. Lisa checks whether the reply changes in a way that reveals whether an account exists.
Observed behavior: The recovery screen explicitly says production should send a time-limited reset link without revealing whether an account exists. In the current demo, pressing Send Reset Link always gives the same generic message: password-reset email delivery is disabled. It does not say whether the email/account exists.
Traffic lights:
- RED: none.
- ORANGE: none.
- YELLOW: production still needs a real backend test later to prove the live recovery endpoint keeps the same privacy behavior.
- GREEN: current demo does not leak account existence through the recovery response.
Perk check: Troublemaker's Proof was not needed here; Bart poked the path and Lisa confirmed the privacy boundary held. No new perk.
Verdict: PASS / PRESERVE AS FUTURE LIVE BACKEND ACCEPTANCE TEST. Pair remains ACTIVE.

### Test 4 — Can Bart make Sign In reveal whether an account exists?
Scenario: Bart enters nonsense credentials on Sign In. Lisa checks whether the response changes in a way that reveals whether the email exists, distinguishes wrong email from wrong password, or otherwise gives an account-enumeration clue.
Observed behavior: In frozen Beerlicity frontend v11.12, the Sign In submit handler does not inspect the entered email or password. It always shows the same generic Demo Mode message: sign-in is disabled until live accounts are connected. Therefore the demo response does not distinguish an existing account from a nonexistent one.
Traffic lights:
- RED: none.
- ORANGE: none for the current demo. A live backend would become material if it returned different user-existence clues for wrong email versus wrong password.
- YELLOW: this is source-level proof for the frozen v11.12 demo only. It does not prove the future/live authentication backend keeps the same privacy behavior, and the live laptop/browser path was not revalidated in this test.
- GREEN: the current v11.12 demo Sign In response is generic and does not leak account existence through the submit response.
Perk check: Troublemaker's Proof was not needed; Bart poked the sign-in path and Lisa confirmed the privacy boundary held. No new perk.
Verdict: PASS FOR V11.12 DEMO / PRESERVE AS FUTURE LIVE BACKEND ACCEPTANCE TEST. Pair remains ACTIVE.

### Test 5 — Will Sign In complain if Bart gives it garbage?
Scenario: Bart presses Sign In with blank fields and with an obviously malformed email/password combination. Lisa checks whether the current demo honestly rejects bad input or merely responds as though the only issue is that live sign-in is disabled.
Observed behavior: In frozen Beerlicity frontend v11.12, the Sign In screen uses email/password input types but neither input is marked required, and the sign-in submit handler does not inspect or validate either value. Pressing Sign In therefore reaches the same generic Demo Mode message even when the fields are blank or malformed: sign-in is disabled until live accounts are connected.
Traffic lights:
- RED: none for the current Demo Mode because no authentication is actually performed.
- ORANGE: this becomes a production acceptance blocker if a live sign-in flow inherits the same missing validation and attempts authentication with empty/malformed credentials instead of rejecting them cleanly.
- YELLOW: the current demo does not clearly distinguish “your input is invalid” from “live sign-in is disabled,” so the UI is not honest about the immediate input problem. Preserve this as a future live-auth acceptance requirement.
- GREEN: the fields at least use appropriate email/password input types and autocomplete hints; the generic demo response still avoids account-existence leakage.
Perk check: Troublemaker's Proof fired again: Bart bypassed an expected input requirement and Lisa turned the missing enforcement into an explicit acceptance test. No new perk.
Verdict: PRESERVE FINDING / FUTURE LIVE AUTH MUST VALIDATE INPUT BEFORE AUTH ATTEMPT. Pair remains ACTIVE.

### Test 6 — Does the Front Door leave credentials behind when Bart changes rooms?
Scenario: Bart types temporary sign-in email/password values, switches to Forgot Password or Create Account, then returns to Sign In. Lisa checks whether the app carries those credentials across the room change or rebuilds the screen cleanly.
Observed behavior: In frozen Beerlicity frontend v11.12, every auth-room switch calls openFrontDoor(mode) again. openFrontDoor constructs fresh sign-in/register/forgot markup, and modal() replaces #modalRoot.innerHTML with the new screen. The sign-in values are not copied into an application variable, state object, or localStorage path before the room change. At the application/source level, the old credential fields are discarded and new blank input elements are created. A real browser or password manager may still intentionally autofill those new fields because autocomplete=email/current-password/new-password is enabled; that browser-level behavior was not revalidated here.
Traffic lights:
- RED: none.
- ORANGE: none for the frozen v11.12 application logic.
- YELLOW: source proof does not prove what a real browser/password manager may autofill after the fresh fields are rendered; preserve a live-browser privacy/autofill check for the live-auth stage.
- GREEN: Beerlicity itself does not retain or carry the typed credentials across Front Door mode changes; the auth screen is rebuilt with fresh input elements.
Perk check: Troublemaker's Proof did not fire because the boundary held. Bart tried to leave fingerprints on the bar; Lisa found the app had wiped its own glass clean. No new perk.
Verdict: PASS FOR V11.12 APP-LEVEL CREDENTIAL CLEARING / PRESERVE LIVE BROWSER AUTOFILL RETEST. Pair remains ACTIVE.

## Exact next test
Test 7 candidate — Does the Front Door understand the Enter key?
Bart will type into the Sign In fields and press Enter from the password field instead of clicking the Sign In button. Lisa will check whether keyboard submission works or whether the Front Door only listens to mouse/tap clicks.
Do not run until Owner says go/next.

## Other pair continuity
- Bart + Marge: previous broader pass reached a provisional saturation point with 10 meaningful tests; perk kept: No-Manual Reality Check. Revisit only if Owner requests or new evidence justifies reopening.
- Lisa + Marge: NOT STARTED in the one-test-at-a-time format.
- Three Mouthketeers committee/wrap: NOT YET; preserve individual/pair evidence first.
