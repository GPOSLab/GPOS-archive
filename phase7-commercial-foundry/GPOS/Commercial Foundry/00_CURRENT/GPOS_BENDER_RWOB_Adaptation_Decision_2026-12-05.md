# BENDER — RWOB adaptation decision / strategic candidate

**Date:** 2026-12-05 Toronto  
**Record type:** Owner direction + bounded architecture proposal  
**Status:** DECISION_ONLY / HOLD — no implementation or integration authorized

## 1. Owner direction

Owner explicitly directed that Recovery Without Borders (RWOB) must be included as an intended adaptation environment for BENDER: “dont forget RWOB ...we have to adapt BEnder for them also”. This records the requirement to include RWOB in BENDER planning. It does not approve a build, connection, data transfer, deployment, permission change, or replacement of any existing RWOB system.

## 2. Existing RWOB operating reality

The recovered RWOB training sources establish:

- RWOB is a Canadian federal not-for-profit connector in mental health advocacy, substance-use recovery and supportive housing. Its mission lines are “No one walks alone” and “No one is left without a next step.” RWOB is not a charity, treatment provider or emergency service.
- **Muse** is RWOB's existing AI operator for intake, CRM and much of its coordination. GoHighLevel is the CRM and communications platform; Muse manages contacts, pipelines, tags, workflows and opportunities.
- RWOB work is conducted in RWOB systems and accounts. The Team Request form is the established route for requesting Muse work; task completion is recorded on the department task board. If a contact conversation exists in GoHighLevel, replies go through GoHighLevel Conversations, not Gmail.
- RWOB communications are draft-first. A named human must approve the exact draft before an email is sent on RWOB's behalf or content is released externally/published. Partner content also needs the partner's approval.
- Member identity, story, contact details, attendance and involvement are confidential. Member lists are not exported or copied outside the CRM; RWOB material is not copied into personal or external systems. Access is role-scoped.
- Volunteers are not clinicians. They do not diagnose, counsel, provide therapy, advise on medication/detox/treatment plans, grade crisis risk, or handle crises alone. Crisis disclosures are escalated to a Lead/Khade; immediate danger is directed to 911 and 9-8-8. RWOB is not an emergency service.
- M3 Safeguarding and Crisis Basics and M4 Privacy and Member Data are hard prerequisites for member-facing volunteer roles.

## 3. BENDER adaptation hypothesis — DM recommendation, not yet Owner-approved architecture

Treat BENDER as a possible **bounded back-end processing and verification capability** for selected RWOB-approved tasks. Muse remains the RWOB-facing operator and existing workflow owner. BENDER would not replace Muse, independently contact members, administer GoHighLevel, alter RWOB records, or send/publish communications.

A first investigation should use only synthetic tasks and public, non-sensitive material. Potential low-risk examples include checking public-page links and factual consistency, preparing synthetic volunteer-training scenarios, or validating public event/webinar information against approved source records. These are candidates only; RWOB must select and authorize any real use.

The handoff concept is: Muse/authorized RWOB owner selects a bounded task → BENDER receives only the approved minimum input → BENDER returns a typed result, source/evidence references and limitations → Muse/authorized RWOB reviewer checks it → the existing RWOB approval and task-board process remains in control.

## 4. Non-negotiable RWOB boundaries

1. **No member data outside RWOB systems.** Default-deny any transfer of member/applicant identities, contact lists, attendance, stories, disclosures, photos, agreements or sensitive records to GPOS, personal systems, or external model/API services. Any future in-system processing requires explicit RWOB authorization, role-scoped access and a reviewed privacy design.
2. **No clinical or crisis function.** BENDER must not diagnose, counsel, assess/grade risk, recommend treatment/medication/detox, or act as an emergency service. Crisis disclosures remain on RWOB's human escalation path and the published crisis routes.
3. **No autonomous member contact or publication.** BENDER may not send messages, reply to contacts, publish, or release partner content. Exact-draft human approval and correct RWOB channel rules remain in force.
4. **No authority substitution.** Muse, RWOB Leads/Managers, Khade, Carby and the existing named approvers retain their RWOB responsibilities. GPOS/BENDER gains no RWOB account, CRM access, credential, permission or decision authority by this record.
5. **No workarounds.** Do not copy RWOB records to personal accounts, export member lists, bypass the Team Request process, or widen access because a BENDER integration would be convenient.

## 5. Existing BENDER evidence and limits

- BENDER Job Card LAB07 demonstrated a bounded local worker handoff on one host with synthetic work. It did not prove a remote/untrusted worker, physical distributed worker, authenticated production transport, TLS/enrollment, tenant isolation, quotas/retention, distributed lease/retry, crash-atomic claim/binding, or live Core integration.
- BENDER × Qwen Selection LAB01 was an isolated synthetic evidence-selection exercise with 25/25 same-author local checks; it did not perform native model calls, prove semantic generalization, or authorize remote/customer work.
- Blind Accountant LAB02 recorded one bounded local real-model experiment on a synthetic scenario. It did not establish matched controls, generalization, external/customer use, RWOB suitability, or remote integration.

Therefore, existing BENDER machinery is a donor for investigation, not a qualified RWOB service. No production readiness or RWOB compatibility is inferred.

## 6. Next exact action

Recover the current RWOB Muse, Team Request, GoHighLevel, approval and privacy contracts. Compare them with the exact BENDER LAB07 job/attempt/input/result/receipt contract. Propose one synthetic, non-sensitive end-to-end task contract with explicit identity, authorization, minimum input, output validation, failure/STOP behavior, evidence retention and human approval. Return the proposal to Owner and the appropriate RWOB authority before any implementation or connection.

## 7. Authority and disposition

- **Owner direction recorded:** RWOB must be included in BENDER adaptation planning.
- **GPOS recommendation:** investigate Muse-mediated, bounded back-end assistance, starting with synthetic/public non-sensitive tasks.
- **RWOB approval:** not evidenced by this record; required before any RWOB system access, workflow change, data processing or deployment.
- **Implementation/tests/connection/deployment:** NOT AUTHORIZED / NOT RUN.
- **Database classification:** DECISION_ONLY; release gate HOLD. Registration of this decision does not qualify BENDER, approve RWOB use, approve learning absorption, or change any existing project CURRENT.

## 8. Source anchors

### RWOB governing/training sources
- `Volunteer Training — M1 Welcome to RWOB.md` — Library file `file_000000005a8481f5be101c1619b52a33`
- `Volunteer Training — M2 How to Talk About RWOB.md` — Library file `file_00000000d6a081f597fa2fc7bd532fb0`
- `Volunteer Training — M3 Safeguarding and Crisis Basics.md` — Library file `file_0000000080f481f5ad8a8d6db1853a57`
- `Volunteer Training — M4 Privacy and Member Data.md` — Library file `file_00000000615081f5be989460ecfe4e6c`
- `Volunteer Training — M5 Tools Basics.md` — Library file `file_0000000048c081f5af953fb6cad4a9a0`

### Existing BENDER sources
- `GPOS_Job_Card_LAB07_Marusya_2026-11-25.md` — Library file `file_00000000ba5c81f580ba58e7d15ae26a`
- `GPOS_BENDER_Qwen_Selection_LAB01_CURRENT_2026-11-28.md` — Library file `file_000000004ea881f5a6d878bb4211dced`
- `GPOS_BENDER_Blind_Accountant_LAB02_FIELD_COMPLETE_CURRENT_2026-12-01.md` — Library file `file_00000000d81481f5b223393d9bd6c403`
- `GPOS_Commercial_Reciprocal_Development_CURRENT_2026-11-27.md` — Library file `file_000000002b1081f59f3dd7446af44660`

---

**Continuity note:** Additive decision record only. Preserve all existing BENDER and RWOB source homes. Do not create a parallel RWOB operator, new GPOS department, new database, schema, API, permission, or release path.
