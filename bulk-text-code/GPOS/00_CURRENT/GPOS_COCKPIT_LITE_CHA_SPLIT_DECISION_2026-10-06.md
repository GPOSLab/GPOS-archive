# GPOS COCKPIT LITE / CHA APP SPLIT — CURRENT DECISION — 2026-10-06

**Status:** 🟢 OWNER DECISION / CURRENT DIRECTION

## DECISION
Cockpit will return to its original lightweight role as the GPOS operational control tower. Crooked Hand Artist (CHA) will get its own Android application for creative/image workflow.

This supersedes the earlier direction of putting full subsystem/workflow UIs directly inside Cockpit.

## COCKPIT LITE — KEEP
Cockpit remains the canonical place to FIND and OPERATE GPOS at a high level:
- overall GPOS health / Mission Pulse;
- subsystem directory / registry so the Owner does not lose where things live;
- subsystem status cards / health / version / heartbeat / latest receipt / current task;
- Worker2 status;
- bounded wake/recovery actions;
- job status and receipts;
- selected qualified operational controls;
- navigation/deep-link buttons such as OPEN CHA where useful;
- in-app updater;
- no arbitrary command box.

Cockpit may show every subsystem in an index, but it should not embed every subsystem's full specialist workflow.

## COCKPIT LITE — REMOVE / DO NOT EXPAND
After replacement paths are proven, remove or stop expanding specialist creative UI inside Cockpit:
- CHA candidate galleries;
- artwork viewing as a primary workflow;
- prompt entry;
- generation/editing workflow;
- creative KEEP/REJECT workflow;
- other subsystem-specific deep interfaces better owned by dedicated apps.

Do not delete working features before their replacement path is proven.

## CROOKED HAND ARTIST ANDROID APP
CHA gets its own phone application as the creative front end.
Expected CHA-app responsibilities include:
- prompt entry;
- candidate generation workflow;
- candidate gallery / preview;
- larger image viewing;
- candidate identity / slot / hash;
- later KEEP / REJECT once exact candidate-bound control is qualified;
- image creation/editing workflow appropriate to CHA;
- status/receipts relevant to CHA;
- its own updater using the normal GPOS signed-update pattern.

## SAFE TRANSITION ORDER
1. Freeze the currently working Cockpit line as LKG/current proof.
2. Build and prove the dedicated CHA Android app path.
3. Preserve Cockpit operational controls/status while CHA replacement is being proven.
4. Only after CHA replacement is GREEN, strip duplicated creative UI from Cockpit.
5. Keep Cockpit as a lightweight directory/control tower with links into specialist apps.
6. Do not delete assets, evidence, or working CHA/Cockpit paths during the transition.

## ARCHITECTURE MEANING
Cockpit answers: **What is GPOS doing? What is healthy? What is stuck? Where do I go? What bounded operational action can I take?**

CHA app answers: **What image work am I doing? What candidates exist? What do I want to create/edit/keep/reject?**

Fast rule:
`COCKPIT = OPERATE / FIND / STATUS`
`DEDICATED APP = DEEP SPECIALIST WORKFLOW`

## CURRENT CONSEQUENCE FOR SUBSYSTEM DIRECTORY IDEA
The earlier Owner goal — “show me all GPOS subsystems so I don't lose them” — remains GREEN, but implementation changes:
- Cockpit Lite contains a subsystem registry/directory and status cards.
- Tapping a subsystem opens its lightweight detail/status page or launches its dedicated app where one exists.
- Cockpit does not absorb every subsystem's complete UI.

## SAFETY / SCOPE RULE
New specialist features discovered after a release gate should normally go to the specialist app / next version, not reopen Cockpit Lite, unless they are genuinely operational-control features or defects in Cockpit's control-tower role.
