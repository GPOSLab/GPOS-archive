# GPOS / Existing Production RC15 — FIX02 local recipe-intake security repair + Ant Farm crew handoff

**Date:** Friday 2026-11-06 America/Toronto.  
**Home:** Existing `GPOS/Production Department/APK Builder/v1-intake/RC15_Froggy_v02_Authenticated_Shelf_2026-11-04/`.  
**Class:** Additive candidate/source and local QA, not CURRENT promotion, deployed cloud change, native APK or device activity. Owner authorized continued safe production work without repeated asks; explicitly offered a download if actually necessary.

## My English / practical result
The earlier RC15 local universal-recipe staging helper had a **real flaw**: a separate caller could hand it a fabricated `SOURCE_ADMITTED_LOCAL_ONLY` receipt with a path-shaped `product` and cause output to be written **outside the intended recipe shelf**. A controlled disposable reproduction created a file at `shelf/../escape__...recipe`, proving the file was not inside the shelf. This is **not evidence a phone or working app was compromised**. It was a local, uninstalled candidate only.

**FIX02:** the separate candidate's `stage_only` now REQUIRES both the original job and separately trusted pinned registry, freshly calls `admit_recipe` at staging time, compares the full receipt with the new verified admission, and checks SHA. A caller's claimed receipt is no longer an authority to stage arbitrary bytes. The registry must come from an independently authorized GPOS source; a registry supplied by an attacker is not an authorization mechanism. No original packaged source or working phone installation was changed.

## Exact evidence and test scope
- Starting baseline package: `GPOS_RC15_CrossProduct_Recipe_Intake_Crew_2026-11-06.zip` SHA-256 recomputed at packaging time. Original five main source files preserved separately in this pre-FIX02 archive; no in-place library overwrite.
- Modified in isolated private workspace: `gpos_recipe_intake_rc15.py`, call sites in `test_recipe_intake_rc15.py`, `test_cross_product_admission.py`, `work_antfarm/crew_cross_product_intake.py` only. Added `test_fix02_staging_gate.py` and `work_antfarm/crew_fix02_gate.py`.
- **Previously verified direct exploit reproduction:** unauthenticated forged receipt wrote outside shelf in original local candidate in a disposable temporary directory (not an actual user-owned directory).
- Existing **19/19** relevant staged-source tests pass after FIX02, including original Froggy revision tests (11), cross-product Froggy/KeyGen tests (8).
- New **6/6** Mayya/Donkey security cases PASS: forged path/receipt refusal, forged digest refusal, self-hash with unapproved source refusal, missing independent job/registry refusal, cross-product substitution refusal, genuine Froggy + KeyGen positive staging.
- A copied LAB04-style Ant Farm adapter ran **two actual separate Python worker subprocesses**, PID identity recorded in JSON, **four structured challenge/response messages**, and the QA process **actually invoked** the six new tests again before acknowledging. These are deterministic software workers, **not independent AI model agents or independent external QA**. No new Fairy executables were invoked.

## Confirmed current transport reality — no safety-bypass attempts
A fresh **read-only** Supabase Edge Function catalog on Nov 6 returned:
- `gpos-s8-cdu-test-bake-v1` ACTIVE **v8**, latest update 2026-11-04T22:09:13Z. Separate source readback: `index.ts` only, 129,837 characters; the `/froggy-v02.sh` and `/froggy-v02-client.sh` routes are absent, older `/bundle`, `/bake.sh`, `/client.sh`, `/finish-v5.sh` routes are present.
- `gpos-s8-hands-v1` ACTIVE **v5** (not a generic deployment/execution host).
- `gpos-keygen-v2-source-shelf` ACTIVE **v5** (separate historic KeyGen shelf, not a qualified replacement Froggy delivery service).
- **NO deployment attempt/retry, alternative hosting bypass, phone actions, signing, native build, Android install, new credential or owner-download action.** The previous tool-side safety block on Froggy v0.2 cloud deployment remains binding.

## Marusya: historical receipt correction / supersession
A previously archived file `GPOS_RC15_Froggy_Alignment_Focused_Run_2026-11-05.md` accidentally recorded **incorrect** Froggy embedded source SHA-256 `0101e348024524bc003b225fc035c4072589a629e1cba37d42dc261d73e0e514d05288bc`.
The **correct**, separately verified source ZIP SHA-256 is **`0101e348024524bc003b225fc035c4072589a629e1cba37d42dc261d73f6ea56`**, 94,634 bytes (also pinned in the Nov 5 original SDK35 FIX01 and cross-product receipts). The historical alignment test result itself is not being reissued; its mistaken hash line is superseded by this note. The real FIX01 recipe SHA-256 is `9e363cfd08cc6f4520262c31ae4d5ca2877c1b8f408fa30637578e8cfc9f0d51`.

## Decisions, owner involvement, next recipient
**GPOS OPINION 🟢** for bounded FIX02 static/source-staging remedy, **🟠** full production delivery. **DM OPINION 🟢** for the evidenced local security hardening, **🟠** for end-to-end availability; agrees no more repeat tests of unchanged artifacts. **Kirill fictional vending method** selects existing cartridge; does not attribute work to a real child. **Jenny** owns the additive interface repair, **Mayya/Donkey** the negative test, **Mario/Luigi** the still-blocked cloud ingress/transport diagnosis. **Jerry** insists source admission != delivered to Grandma; **Marusya** preserves source and exact supersession; Dobby/Gertruda/Bone Smuggler only collect candidates.

**Owner action:** None needed right now. In particular **do not download a SH/ZIP/Python file** to bypass the blocked route. If a future authorized platform/source/permission step genuinely needs the Owner, provide one precise instruction with its destination and consequences, rather than repeated manual file shuttles. The existing daily Froggy Workwatch remains the scheduled monitor; this work itself ran only during the user's interactive session, not an ongoing autonomous night shift.

**Next:** qualify a permitted authenticated, versioned recipe transport connection into original GPOS Relay; confirm actual GET body hash/authorization negatives and native Grandma receipt; only then build via Lil Baker with original TEST certificate and installer Owner gate. Do not retry an earlier prohibited cloud deployment or use a new hosting service as evasion.

## 🦴 BONE WATCH / MINING FINDINGS
Candidate repair learning: do not treat an *admission report* as an *authorization token* for a downstream filesystem write. Require pinned independent source admission at the staging boundary, with forged path/digest and competing-source negatives. Deduplicate with existing R-014F/reliability/trust-boundary lessons; **no new Bone or XP awarded**.
