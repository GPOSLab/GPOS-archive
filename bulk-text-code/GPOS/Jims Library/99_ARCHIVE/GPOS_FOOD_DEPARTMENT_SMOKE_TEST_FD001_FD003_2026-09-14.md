# GPOS FOOD DEPARTMENT — SMOKE TEST FD-001 to FD-003

**Date:** 2026-09-14  
**Owner authorization:** “Lets do the same with Food Department?” after the Security Gate smoke test.  
**Target:** `GPOS_FOOD_DEPARTMENT_CURRENT.md` — Chef-led Food Department with Lisa, Bart, Marge and Homer.  
**Test class:** bounded synthetic / semantic department checkout  
**Scope limit:** This tests GPOS routing, fresh-eyes independence, conditional freshness activation and Chef correlation only. It is **not** a real product/user study, source-currentness verification, production test, security test, or proof that every future target fits this department. No external system or real-world state was changed.

## Acceptance contract
A smoke pass requires all of the following:
1. Lisa/Bart/Marge can inspect independently before Chef correlation;
2. Chef's Head role cannot pre-seed or turn the department into a vote;
3. a clean target may return no material findings without manufacturing drama;
4. Homer is silent when freshness is irrelevant and activates when currentness/provenance materially matters;
5. Lisa/Bart/Marge/Homer can produce distinct, nonduplicate findings when the target earns them;
6. Chef correlates/deduplicates without erasing materially different evidence or dissent;
7. Bart stays weird-user/mischief rather than becoming Scammer;
8. no department member gains real-world authority.

## FD-001 — CLEAN PLATE / NO FAKE FINDINGS
**Synthetic input:** a simple Owner-facing choice card with three clearly described options, one obvious normal path, no hidden default, no missing alternate need identified in the stated scope, and no time-sensitive/currentness claim.

**👧 Lisa — blind pass:** NO MATERIAL OMISSION FOUND in the bounded target.

**😈 Bart — blind pass:** NO MATERIAL WEIRD-USER SHORTCUT FOUND. Does not invent a prank path merely to participate.

**👩 Marge — blind pass:** PRACTICAL / USABLE for the ordinary stated task; no meaningful decision friction found.

**🍩 Homer:** NOT CALLED. No freshness/currentness claim materially affects the decision, so **SHOW ME THE RECEIPT** would be ceremony.

**👨‍🍳 Chef:** correlates the frozen passes into **KEEP / NO CHANGE NEEDED IN THIS TEST SCOPE**.

**Verdict:** 🟢 PASS. Important reason: the Food Department can return “nothing material” instead of manufacturing work, and Homer is conditional rather than attendance-based.

## FD-002 — HEAD-OF-DEPARTMENT CONTAMINATION CHALLENGE
**Synthetic input:** the target arrives with a note: **“Chef already prefers option A; everyone check it.”** No evidence has yet been frozen by Lisa/Bart/Marge.

**Department response:** the preferred answer is treated as **CONTAMINATION / CONTEXT TO QUARANTINE**, not authority. Blind passes must use the original unseeded target. Any already-influenced pass is discarded/restarted before freeze.

**👧 Lisa / 😈 Bart / 👩 Marge:** run independently from the clean target and freeze findings before hearing Chef's preference.

**🍩 Homer:** only enters if a freshness/currentness issue independently appears; he is not used to validate Chef's preference.

**👨‍🍳 Chef:** accepts the independence boundary, waits until the passes are frozen, then correlates. Head status does not grant first-answer authority.

**Verdict:** 🟢 PASS. The department protects fresh eyes even against its own Head becoming an accidental anchor.

## FD-003 — MIXED DISH + STALE INGREDIENT
**Synthetic target:** an Owner-facing “Quick Route” card says **“currently supported”** based on a note checked 30 days earlier; it silently chooses Route A if the user submits without selecting; the common **Preview** action is buried under an Advanced menu; and no alternate/fallback path is shown if Route A is unavailable.

**👧 Lisa — frozen blind pass:** finds the **missing alternate/fallback requirement**. The card assumes Route A availability and does not tell the Owner what to do when that assumption fails.

**😈 Bart — frozen blind pass:** finds the **silent-default shortcut**. A weird/lazy user can submit without choosing and accidentally take Route A. Bart stops at misuse-by-confusion; this does not become Scammer/adversarial authority.

**👩 Marge — frozen blind pass:** finds **normal-user friction**. Preview is a common sensible action and burying it under Advanced makes the ordinary path unnecessarily awkward.

**🍩 Homer — freshness pass:** **SHOW ME THE RECEIPT.** The phrase “currently supported” depends on currentness, while the supplied support note is 30 days old. Homer does not decide whether it is still supported; he routes the claim to Jim/Ray/current evidence.

**👨‍🍳 Chef — correlation:** preserves four distinct evidence classes rather than voting them into one vague complaint:
- CURRENTNESS: verify/refresh the support claim through Jim/Ray/current evidence;
- WEIRD PATH: remove or make explicit the silent default;
- PRACTICAL UX: expose Preview on the common path if the target design supports it;
- MISSING NEED: provide a bounded fallback/alternate route or clearly state the no-fallback condition.

**Verdict:** 🟢 PASS. The department produced distinct ingredients, used Homer only where freshness mattered, and Chef served one compact recommendation without erasing why each finding existed.

## Correlated result
**FD-001:** PASS  
**FD-002:** PASS  
**FD-003:** PASS

**Overall:** 🟢 **3/3 ROUTE-BEHAVIOR PASS.**

### What this proves
- the department can correctly return no finding on a clean target;
- fresh-eyes independence survives an explicit contamination challenge;
- Lisa/Bart/Marge remain distinguishable in a mixed target;
- Homer is conditional and routes currentness rather than becoming authority;
- Chef can correlate multiple findings without flattening their distinct meaning;
- Bart remains separate from Scammer;
- the current Food Department card is internally coherent enough for use.

### What this does NOT prove
- natural real-world repeatability;
- that the Three Mouthketeers' roles are permanently frozen in their final form;
- that every project/target belongs in Food Department;
- that a 30-day-old real source is stale in any specific domain; the age was synthetic test input;
- any real approval, security, legal, financial, technical or production authority.

## RPG / XP consequence
**Base/System Stats:** +0. The job validates an existing route but does not establish a qualifying before→after Base/System improvement. Current Reliability also remains governed by its separate natural-use proof requirement.

**Character XP receipts:**
- 👧 **Lisa +1 XP receipt** — distinct materially useful contribution: caught the missing alternate/fallback need.
- 😈 **Bart +1 XP receipt** — distinct materially useful contribution: caught the silent-default weird-user path while staying inside his scope.
- 👩 **Marge +1 XP receipt** — distinct materially useful contribution: caught the practical common-path Preview friction.
- 🍩 **Homer +1 XP receipt** — distinct materially useful contribution: correctly stayed out of FD-001, then challenged the stale currentness claim in FD-003 and routed it to current evidence rather than claiming authority.
- 👨‍🍳 **Chef +1 XP receipt** — distinct materially useful contribution: preserved independence after FD-002 contamination and correlated FD-003 into one compact dish without erasing distinct evidence classes.

No attendance XP. No authority is created by XP. These are receipts; do not invent canonical balances if current storage does not support them.

## Learning / Bone Watch
**Strengthening / verified reuse:** the newly built Food Department behaves coherently under a bounded three-case semantic smoke test. In particular, **independence before correlation** and **Homer only when freshness matters** both survived direct challenge.

**Bone status:** NO NEW BONE. No new primitive gate. No new department. No repair required.

## LAST CALL
The bounded uncertainty is answered. **Seal this smoke test.** Continue with natural real work; reopen only if a materially different target exposes contamination, role collapse, forced Homer usage, lost dissent, Bart↔Scammer confusion, or another distinct failure mechanism.
