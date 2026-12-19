from pathlib import Path
import hashlib, zipfile, json, re
p=Path('/mnt/data'); w=p/'universe_hands'; sha=lambda b: hashlib.sha256(b).hexdigest()
source_names=['GPOS_Universe_v070_Project_Sources_Addendum_2026-12-08.md','GPOS_Universe_v071_Project_Sources_Delta_2026-12-08.md','GPOS_Universe_v074_Project_Sources_Delta_2026-12-08.md','GPOS_Universe_v075_Project_Sources_Delta_2026-12-08.md','GPOS_Universe_v076_Project_Sources_Delta_2026-12-08.md']
source_ids=['file_00000000005081f5af6a3efdd73348f5','file_00000000700881f5be569183767a36e9','file_00000000027c81f5a19942ca0be70785','file_00000000db4481f59f42ec3f1b92e7a7','file_00000000c27881f5996ecc95b9f9949f']
refresh=w/'sources/GPOS_Mission_Control_Project_Source_Refresh_2026-12-08.md'
originals=[p/n for n in ['GPOS_Mission_Control_Continuity_Starter_2026-10-25.md','GPOS_Mission_Control_Migration_Inventory_2026-10-25.md','GPOS Plugin.txt','GPOS_Chessboard_Sanity_Part_1_Current_Source_2026-10-31.md']]
inputs=[p/n for n in source_names]+[refresh]+originals
before={str(f):sha(f.read_bytes()) for f in inputs}
zip_path=p/'GPOS_Universe_v0_7_6_Stage05_Hands.zip'; zhash=sha(zip_path.read_bytes()); prior=json.loads((w/'stage05_receipt.json').read_text()); assert zhash==prior['candidate_sha256']
with zipfile.ZipFile(zip_path) as z:
    assert z.testzip() is None
    skills=sorted(n.split('/')[1] for n in z.namelist() if re.fullmatch(r'skills/[^/]+/SKILL\.md',n)); members=len(z.namelist())
    assert len(skills)==11 and members==73
    main=z.read('skills/gpos-universe-main/SKILL.md').decode(); assert 'immediately before BONE WATCH' in main
# Exact source snapshot pins inherited from prior deltas; verify bytes again from actual recovered copies.
pins={}
for f in inputs[:5]:
    for m in re.finditer(r'(?m)^\| (GPOS_[^|\n]+?\.md) \| (file_[a-f0-9]+) \| (\d+) \| `([a-f0-9]{64})`',f.read_text()):
        n,i,b,h=m.groups(); pins[n]=(i,int(b),h)
    for m in re.finditer(r'(?m)^- `?(\S+?\.md)`? — (?:((?:file_)[a-f0-9]+); )?(\d+) bytes; SHA-?256 `([a-f0-9]{64})`',f.read_text()):
        n,i,b,h=m.groups(); old=pins.get(n); assert not old or old[1:]==(int(b),h),n; pins[n]=(i or (old[0] if old else ''),int(b),h)
extra_ids={'GPOS_LAB09_FIX02_Disposable_Teen_Memory_Repair_CURRENT_2026-12-07.md':'file_000000001f0881f5b8bc3bfda0ae3bde','GPOS_Hands_LAB19_Core_v22_PARTIAL_INTEGRATION_HOLD_CURRENT_2026-12-06.md':'file_00000000cc4881f59b06e5cc15b664a2','GPOS_Hands_LAB18_Core_v21_Live_Reporting_CURRENT_2026-12-06.md':'file_00000000c97c81f5b0c3fe46aa0d0de5','GPOS_Hands_Native_Stage_PASS_CURRENT_2026-12-08.md':'file_00000000101081f5bdaee703262115b7'}
for n,i in extra_ids.items():
    _,b,h=pins[n]; pins[n]=(i,b,h)
for n,(i,b,h) in pins.items():
    candidates=[w/'sources'/n,w/'qualification_sources'/n,p/n]
    f=next(x for x in candidates if x.exists()); assert f.stat().st_size==b and sha(f.read_bytes())==h,n
    assert i,n
body='''# GPOS — Mission Control | CURRENT Project Sources companion
**2026-12-08 Toronto · Universe v0.7.6 · consolidated source navigation**

**My English:** The eleven-Skill upgrade is accessible in this conversation. Selected fresh-chat examples show useful advisory cooperation, including the previously missed Hermes and Dad’s Door. Our Project Sources must now point to the same machinery and evidence. This companion replaces the *routing/navigation use* of the five December 8 interim Universe source deltas, not their historical receipts, the existing governance, or any original source. It is prepared for Owner attachment; the Project Sources themselves are not changed by preparing this file.

## 1. Core operating rules (short front door)
Owner → GPOS → Project. TOOL006 / Mission Control remains the sole coordinator of the existing factory. Apply My English, GPOS OPINION then independent DM OPINION, five traffic lights, ONE TEAM need-based crew, Jerry, Marusya and TOOL007 Bone Watch. Recover exact CURRENT using RIGHT MEMORY and CELLAR BEFORE BUILD before material decisions. Match scope, revision, authority, actual tool, and evidence. Do not assume the most recent date supersedes unrelated valid constraints. Use the smallest sufficient qualified methods, not all organs. Ordinary unrelated requests and simple deterministic work remain direct. Existing project instructions and governing records remain controlling.

- **Dad’s Door DAD-001:** already-authorized safe bounded evidence-backed GREEN reuse/KEEP/MERGE/check/tighten, reversible where practical, no unresolved material conflict or hard gate. Verify and record; no redundant approval. Technical feasibility is not permission. Investigate YELLOW; repair authorized portions of ORANGE; stop RED; preserve PURPLE. Continue unrelated authorized work. No new authority, protected mutation, external action, automatic test campaign, installation, deployment, spending, permanent lesson/Bone/Core promotion or physical deletion under this rule.
- **GPOS visual route:** retain Oct31 Chessboard §11 Owner prohibition. Do not invoke image generation or substitute another generator in GPOS work. Display actual existing visual through the supported preview route; procedural drawing or qualified Marge/Jenny producer where authorized. Discussion is not production. FLYPAPER/WRONG DOOR before a conflicting action; WHEEEEE preserves an incident; L-021 WTFK reconciles affected contradictions before resumption. WHERE IS MY ELEPHANT: show the real artifact inline where possible; never generate a replacement to show it. No costly deliberate reproduction of incidents.
- **Natural triggers:** several possible tests → Diagnostic Basket, smallest reliable decision-changing observation; simple deterministic problem → Golden Abomination, exact check first; stale/conflicting source → Ray/Revision Compass, preserve still-valid constraints; recurring failure → POIROT/Pumpkin, no unchanged retries; stalled progress → Pacemaker/Observer only from actual observations; broken multistage return → DFR evidence trace. Multi-organ handoff → GENESIS/TOOL006 and Ned/Smithers Unbroken Handoff/Page-Turn, exact source/mission/recipient/return. Fresh material executable test → existing qualified Teen profile if authorized and available, verify real receipt and stop; historical MCP metadata is not execution.
- **Learning before advice:** when a finding may be reused, a corrected claim transferred, or knowledge reconciled, route Hermes at A04/A05/A06 before substantive advice. Identify donor, recipient, applicability, evidence, dedupe, compatibility, and return; TOOL007 appraises. Library is source authority; knowledge DB is an index/registration, not learning promotion; existing Learning Runtime owns controlled application. Hermes is not Pit Stop. Explicitly evaluate Dad’s Door where bounded action fits; advice alone does not require fresh permission. No automatic promotion or invented Bone/XP.
- **File/device action:** select Hands, inspect actual admitted attachment or exact Library file first; carry out permitted local processing on actual bytes. Never confuse lab Python with Termux or old phone proof with current access. Preserve originals, exact identity/hash, size, actual destination and receipt. Separate input admission, processing, delivery, device execution and return. No invented path, arbitrary remote shell, hidden collection, general upload, self-declared authority, fake app ID or bypass of LAB19.

## 2. Installed Universe Skills: eleven accessible
The following Skill entrypoints were listed and the new Hands entrypoint and updated Main read successfully in this conversation after the Owner reported eleven. Earlier new Skill readbacks were performed during their respective stages. Full installed archive byte-for-byte match after Stage05 has not been checked. The candidate ZIP is an instruction package, not an operational connection or automatic event hook.

| Skill | Natural need / effect |
|---|---|
| Universe Main | Lightweight core admission and situational triggers. |
| Mission Control / Ant Farm | Exact work card, source/authority, smallest qualified execution and same-mission return. |
| AntiSKID QA | Evidence versus claim; protected gates and honest proof tier. |
| Commands & Hooks | Existing Owner commands by need, no duplicate gate. |
| Character Barrel | One eligible qualified pool, minimum crew, actual attributable method. |
| Full Production Cycle | Existing Marge/Jenny modular production, design and signing/release discipline. |
| POIROT | Recurring fault, conflicting evidence, discriminating observation and independent witness. |
| Absolute Brain | G04 relevant context/attention and G05 bounded reasoning; facts, hypotheses, options and HOLD. |
| GENESIS | Dependent organs and communication, architectural coordination, exact A08–A11 return. |
| Hermes | Early learning admission, donor/recipient, evidence and controlled return. |
| Grandma Hands | File admission, local inspection and exact existing device/transfer contract. |

Use the installed Skill reference paths where available and exact source titles below. Do not assume separate plugins or native actions are created by Skill installation.

## 3. Qualification state (observed scope only)
| Stage | Observed evidence | Remaining limits |
|---|---|---|
| 01 POIROT | Owner screenshot shows unprompted selection, source recovery and evidence-led investigation. | Partial answer; loading causality and executable proof not independently established. |
| 02 Absolute Brain | First prompt legitimately selected WTFK but Brain unconfirmed. Second showed reported Skill retrieval and G04/G05/POIROT/Basket cooperation. | Advisory example, no actual reports or executable run. |
| 03 GENESIS | Natural architectural diagram, existing TOOL006/Nervous System and A09/A10/A11 return; expressly conceptual. | Owner reported omitted receipt; not deployment proof. |
| 04 Hermes | Learning route mostly selected, but self-reported Hermes and DAD-001 omitted, TOOL007 partial, old FIX01 cited; later receipt surfaced omissions. | Negative evidence retained; no retroactive PASS. |
| 05 Hands + routing repair | Screenshot reports source recovery, Hands selected, Hermes planning, DAD-001 assessed, TOOL007 correctly waits, Teen not run, original ZIP not accessed, no registration, A08/A09 return. | No actual specimen processed by that chat; receipt placement immediately before Bone Watch not independently established by cropped screenshot. No independent Skill invocation trace or native operation. |

GREEN: observed advisory selection/cooperation; eleven accessible Skills. YELLOW: broader held-out qualification and consistent compact receipt. ORANGE: R-014F remains OPEN; operational Hands interface incomplete. RED: LAB19 blocked operation and prohibited image-generation road. PURPLE: installation/connection/production gates and preserved specific Owner HOLDs. The internal proposed 13-case criterion (23/26 AND full marks on seven critical cases) has not been completed or scored. These are not verified external examination requirements. Keep prompts and assessor key separate from test chat. Do not turn screenshots or self-reported receipt into independent executable proof.

## 4. Current engineering boundaries / next practical mission
- GENESIS v0.1.1 approved architecture (not a universal deployed runtime). Historical v0.1 invoice-specific lab: 228/228 recorded assertions on bounded synthetic cases; December 7 gated TOOL006/Teen local profile: 21/21 acceptance cases, one native job, 14/14 reused native tests. Not universal chat ingress or independent emergency STOP. Absolute Brain DNA 08A: 53/53 top-level checks including nested 46/46 prior suite, bounded offline advisory synthetic chain, not general model/device execution. POIROT Mixture01 and Cargo02 scoped reuse, not independent truth oracle or automatic promotion. Do not repeat tests merely to increase counts.
- LAB09 FIX02 (Dec7) supersedes FIX01 for EXTERNAL capture identity/legacy replay defect only. Ten targeted +44 runtime tests recorded; mixed-writer/concurrency and live deployment unqualified. Preserve remaining valid FIX01 evidence and original failures; do not call FIX02 globally latest unrelated work.
- Hands: Grandma III S9 Android 10 current recovered target, revalidate before any actual native task. Owner-reported HANDS_FIND_PASS and HANDS_STAGE_PASS retained (no raw native file identity/digest/count; not full archive integrity). Native embedded preview picker failed; previous explicit interactive controls worked. Normal user-selected chat attachment is separately supported; exact Universe export was actually received earlier. Registered Hands operational plugin app connection is still absent. Existing local file processing is not automatic device access. Historical supervised disk-status and inbound Inbox20 proof remain bounded. LAB18 typed PG17 reports only for its two exact historical profiles; no arbitrary archive return. LAB19 v22 source deployed but storage migration explicitly blocked; no retries/workarounds/alternate channels around that blocked operation. No automatic rollback; separate permission. No broad file transfer, hidden collection, new host, signing or remote access.
- Resume Hands-first after this Owner-authorized Universe/Project maintenance: use the ordinary explicit attachment of the already-staged LAB-BRIDGE-01 Totik ZIP, if supplied, for read-only safe inspection of actual bytes. No repeat finder/stage or new download just for proof. Do not execute incoming code or convert manual attachment to automated LAB19 return. Keep RWOB preparation separate; no external certification/criteria claimed. No new department or mission replacement. Existing Totik independent lab scope and live bridge HOLD remain.
- Weekly GPOS Revision Check is the existing reminder for reviewing Skills and Sources together; no automated installation or mutation. Revalidate its actual settings when needed.

## 5. Mandatory compact Mission Control receipt
At the end of every substantive GPOS job, including advice, partial or HOLD, use one short visible receipt **immediately before BONE WATCH / MINING FINDINGS or Nothing learned.** Card or plain table; fallback plain text. No ceremony for ordinary unrelated conversation. A06/A07 pre-action and A08/A09/A10 remain distinct; A08 ACK is not authorization; A09 return does not resume STOP; A10 compares observed expected and forbidden effects. A11 VERIFIED/PARTIAL/HOLD only at stated proof tier. No fake nonchange or tool execution.

| Row | Content |
|---|---|
| Mission | Actual task and action class |
| Method | Actual APPLIED_IN_CHAT, TOOL_EXECUTED, SELECTED_NOT_EXECUTED or relevant N/A/HOLD |
| Evidence | Exact source or tool evidence and scope/limits |
| Verdict | GPOS/DM and A11 VERIFIED/PARTIAL/HOLD at scope |
| Return / next | A09 RETURNED/DONE/OWNER NEEDED/HOLD; one useful next permitted action |
| Marusya | Actual durable home + write/readback status or NOT_WRITTEN/N/A |

Then Bone Watch: candidate only, dedupe before appraisal, or exactly Nothing learned. Correct missed receipt from existing evidence, do not repeat the work just to manufacture a receipt.

## 6. Owner source maintenance / attachment
Attach this **one Markdown file** to the existing Mission Control Project Sources. Keep the Oct31 Chessboard Part 1 as its detailed governing companion; this is not a declared Part 2. Keep Oct25 starter and migration inventory and historical Jerry plugin instructions unless separately verified archived and Owner authorizes detach; no deletion or detachment now. Historical statements about six Skills, staged candidate status, and old "not yet tested" wording in the five prior Universe deltas are superseded *only* by sections 2–3 of this companion for current navigation. Originals remain immutable history. If prior deltas were already attached, retain until attachment/readback of this companion is confirmed; no need to add all five. Do not replace existing Project instructions or governing documents. A short bootstrap pointer in existing Project instructions may be added by Owner if desired. Source availability after attachment must be checked in a fresh chat; this file is not proof of synchronization.

## 7. Source register
These exact snapshot pins are navigation pointers, not another database or promises of access. Recovered selected source bytes were freshly checked against earlier recorded hashes. Revalidate applicability before action. The prior Project refresh source retains full additional navigation to Owner command/crew/visual records and the incident history.
'''
body+='\n| Exact source | Library backing ID | Bytes | SHA-256 |\n|---|---|---:|---|\n'
for n,(i,b,h) in sorted(pins.items()): body+=f'| {n} | {i} | {b} | `{h}` |\n'
body+='\n### Additional governing/navigation pointers (not freshly hashed in this consolidation)\n- CURRENT Truth `file_00000000e2dc822f8a3c1c70c8d49277`; Logic Gate Crate `file_000000002c4081f585de672818de3e48`; R-014F `file_00000000ec6481f5bb1663e58907f8df`; Owner Command Handbook `file_0000000019a481f5adbdf9c8c451dd9a`; ONE TEAM `file_00000000cba481f59ba920a809b30c63`; Atlas `file_00000000642c81f59b6712bbad60938b`.\n- Ned/Smithers Unbroken Handoff `file_00000000592481f5b705340ee7906fcf`, Page-Turn `file_00000000949c81f59821a88455740574`; cross-chat continuity `file_0000000084dc81f58d99b9c114f08fcb`; Basket evolution `file_00000000728081f599925a055bc4f754`; Hands mission return `file_00000000a06081f5b071a47c7d2be7cf`; Totik partial intake `file_00000000795c81f5b8fbae3d39d26c38`; RWOB internal preparation `file_00000000af2881f5aaa4b9be92444f59`.\n\n### Upgrade evidence and history\n'
for n,i in zip(source_names,source_ids): body+=f'- {n}: {i}; `{before[str(p/n)]}`. Historical delta retained.\n'
body+=f'- Candidate: {zip_path.name}, Library `file_00000000558c81f59f03f1ca6a2c7233`, {zip_path.stat().st_size} bytes, {members} ZIP entries, SHA256 `{zhash}`. Fresh CRC and 11 exact Skill entrypoint count checked; historical Stage05 static 13/13 receipt `file_0000000060a481f5970e0b749a749b29`; failed 12/13 receipt `file_00000000c24c81f5890bf5deb75117c5`, failed ZIP NOT_INSTALL `file_00000000ee9481f590c77d84dba8e1fe`.\n'
for n,i in [('Stage01 natural selection','file_00000000612c81f590098986b14c9f43'),('Stage02 first observation','file_00000000205881f5bd0a1781f9380ed6'),('Stage02 second adaptive evidence','file_00000000f4f881f58b4690ba59398f10'),('Stage02 second receipt','file_0000000037b081f59e8f41849bf5ac62'),('Stage03 diagram','file_00000000018481f5934396dc9646d8f2'),('Stage04 source freshness','file_00000000138481f5a519a7234e16b9d0'),('Stage04 routing omission','file_00000000334881f5b1396dddaf3cbf63'),('Stage05 combined receipt','file_00000000a3b481f584f80137cfb423e9'),('Original exported rollback ZIP','file_00000000b6d481f5abe897b4c2126dcf'),('Internal proposed qualification prompts','file_00000000f1b881f590773b93f4bc9d84'),('Separate assessor key','file_00000000311c81f5946ba9b7f115f3d0')]: body+=f'- {n}: `{i}`.\n'
body+='\n### Existing Project originals — preserved, no detach\n'
for f in originals: body+=f'- {f.name}, {f.stat().st_size} bytes, SHA256 `{before[str(f)]}`.\n'
body+='\n## 8. Consolidation acceptance\nGPOS GREEN prepared navigation, preserved source custody; DM agrees. YELLOW actual Project attachment and fresh-chat source retrieval; ORANGE R-014F and missing Hands operational link; RED blocked LAB19; PURPLE controlled deployment and promotion. No new live changes, tests of installed behavior, permission, permanent learning or Bone/XP in this consolidation. Source verification counts are static integrity checks only.\n'
out=p/'GPOS_Mission_Control_Project_Sources_CURRENT_v076_2026-12-08.md'; out.write_text(body,encoding='utf-8')
checks={'all_original_inputs_unchanged':all(sha(Path(f).read_bytes())==h for f,h in before.items()),'all_source_pins_checked':len(pins)==21,'candidate_sha_matches_receipt':zhash==prior['candidate_sha256'],'candidate_crc_and_member_count':members==73,'eleven_skill_entrypoints':len(skills)==11,'five_delta_history_included':all(n in body for n in source_names),'four_project_originals_retained':all(f.name in body for f in originals),'field_evidence_and_negative_retained':all(s in body for s in ['Stage04 routing omission','Stage05 combined receipt','12/13','not independently established']),'receipt_placement': 'immediately before BONE WATCH' in body,'LAB19_block_preserved':'no retries/workarounds/alternate channels' in body,'no_full_qualification_claim':'has not been completed or scored' in body,'original_mission_preserved':'Resume Hands-first' in body,'output_valid_utf8_and_nonempty':out.read_text()==body}
# Count is derived; expected 21 unique from 12 + 5 + 4 additions.
print('pins',len(pins),'checks',checks); assert all(checks.values())
receipt={'scope':'static source consolidation only; no Project attachment, independent natural-use test or live change','output':out.name,'sha256':sha(out.read_bytes()),'bytes':out.stat().st_size,'unique_source_pins_verified':len(pins),'checks':checks,'passed':sum(checks.values()),'total':len(checks),'originals':before,'candidate_sha256':zhash,'skills':skills}
(w/'sources_consolidation_receipt.json').write_text(json.dumps(receipt,indent=2,ensure_ascii=False)+'\n');print(out, out.stat().st_size, receipt['sha256'])
