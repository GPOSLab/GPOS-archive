# GPOS Pocket Bakery — Design Preflight + XP Evidence Bridge (additive v1)

**Owner request:** Use established GPOS Production Factory specialists for real icon/application work, including Material Factory, Gecko/Chameleon, Blue Dragon, Plastic Surgeon and Donkey Laboratory. Make the preflight reusable inside the *existing* Bakery, and connect evidence-grounded XP receipts to post-job Marusya/Bone Watch closeout.

**Disposition:** **LOCAL CANDIDATE: 16/16 independent local Python checks PASS; NO LIVE BAKERY HOOK / AUTOMATIC DISPATCH / RPM / APK OR XP BANK WRITE.** This is **one additive preflight module** located next to the existing `gpos_bakery_artifact_policy.py`, not a new department, replacement factory, or deployment system.

## What actually ran

1. Pulled actual previous `GPOS_LAB06_CHEF_SUPERVISOR_FINAL_2026-10-24.md`, `GPOS_LAB06_XP_CATCHUP_RECEIPT_2026-10-25.md`, and Bakery artifact-policy source directly from established GPOS Library. SHA256 pinned below.
2. Imported **eight existing earned +1 XP receipts** (Luigi, Source Fairy, Evidence Fairy, Archive Fairy, Delivery Fairy, Donkey, Farnsworth, Barrymore Fairy). Each comes from one distinct material contribution in LAB06, as evidenced by its original independently inspected source receipt. These were **already earned** before this bridge; `new_xp_issued=0`, no per-character bank reconciliation or level-up.
3. Tested a new *real Micrathene coin V03 design* preflight with exact local PNG and production-receipt SHA pins. Two source/continuity evidence checks verified. Blue Dragon certified export, Android size/phone QA, Owner acceptance and signed release remain **HOLD**, as they should.
4. Tested corrupt hash, forged existing XP source pin, duplicate same-seat XP, previous-earned XP dedup, missing/false witness, attendance-only XP, path traversal, symlink, bad target (RELEASE/ARCHIVE/INSTALL/DELETE), TEST-only rule, absent crew evidence, and read-only bytes: **16/16 PASS**.

## How to use the module (isolated read-only)

Keep all input/proof paths relative to an isolated workspace; no direct links to signing keys, phone storage or arbitrary parents. The separate existing artifact-policy module must remain alongside the bridge. Running the tool reads only pinned proof files and emits JSON to stdout by default.

```shell
python3 gpos_bakery_preflight_xp_bridge_v1.py \
  --workspace . \
  --card sample_micrathene_owl_v03_card.json \
  --ledger prior_receipts_lab06_reference.json
python3 -m unittest -v test_gpos_bakery_preflight_xp_bridge_v1
```

## Integration contract / boundaries

- **Preflight:** use one existing real job card and select only the relevant actual producers. Each role has a concrete tool and material effect with a SHA-pinned receipt or asset. A missing role/evidence produces HOLD rather than invented signoff. Source proof PASS does not imply artistic beauty, phone runtime or product approval.
- **Bakery:** only `SOURCE_ONLY`, `LAB`, or `TEST` admission; TEST calls existing Bakery `admit('candidate','TEST')`; this module provides **no release/archive/install/delete path**. The live Lil Baker on Grandma does not invoke this module yet. An authorized integration would wire it as a pre-build read-only check and preserve the current path/signing/Owner protections.
- **XP:** past earned receipts imported as **references** and protected from re-minting. Distinct new contributions with validated proof + independent proof only reach `ELIGIBLE_FOR_INDEPENDENT_XP_REVIEW`; the module never prints or writes new earned XP. After independent review, Marusya may prepare a distinct dated earned-receipt for the existing RPG record, one per material role/job/method/evidence; no attendance, repetition or farming, no global XP totals, no system stat changes.
- **Bone Watch:** use existing Bone Notebook criteria: Owner-visible practical finding, Found By, Use, Socket, Evidence, Status and Next Proof. Mining and XP are related but separate: a useful Bone does not award XP automatically and a verified repair can earn XP without inventing a new Bone.
- **Cross-chat:** Library persistence lets later project chats *retrieve and invoke* the bridge; it does not supply autonomous runtime or immediate cross-chat notifications. No new automation.

## Exact historical source hashes

- Prior LAB06 XP receipt: `f74d92c712c4f7e064ed259dfcc86aae9c6df2593080ae3b9c26dbb1397c3c7d`.
- Chef LAB06 supervisor receipt: `29f88f4c9eecc9fc969dff732d5aaa46948a37071bf59c0deaa845fd611976c9`.
- Material Factory/Gecko Owl Concept V03: separate original sources protected; this package contains copied artwork bytes for read-only checks only.

## CREW FIRED / truthful contribution

- **Gertruda/Dobby provenance methods:** source was actually fetched and SHA-pinned; original Library records were not edited.
- **Donkey negative-testing method:** local Python test module physically executed, 16/16; not a phone/android native UI PASS.
- **Marusya:** this durable handoff candidate documents verified inputs, safeguards and the exact missing live hookup.
- **Chef/Marge/Blue Dragon/Plastic Surgeon/Farnsworth:** roles specified in preflight, but **no independent worker execution or signed approval on this bridge**.

**Release:** HOLD. **S02:** untouched. **RPG historical balances:** untouched. **New XP:** 0. **Owner visual acceptance:** pending.

**MARUSYA NEXT:** A later authorized GPOS Bakery run can insert this verified code into its existing read-only preflight entrypoint and exercise it on a disposable job before any default activation. Keep separate LAB06 worker promotion gates as HOLD.

**BONE WATCH:** Reusable seam: preflight evidence and RPG evidence-grade XP are checked at the same post-job receipt socket, but neither licenses the other. Found by Owner; candidate tested locally; natural cross-chat activation and live Bakery invocation remain open.
