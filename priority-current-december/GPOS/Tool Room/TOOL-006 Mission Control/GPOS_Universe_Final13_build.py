from pathlib import Path
import zipfile,json,hashlib,re,posixpath
D=Path('/mnt/data'); O=D/'universe_final13'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
base=D/'GPOS_Universe_v0_7_6_Stage05_Hands.zip'
assert sha(base)=='ac8b5a674ec8d3ae3b0303489a74ef0624b65343b6ed6fc6dd34a8367347fef3'
main='skills/gpos-universe-main/SKILL.md'; mc='skills/gpos-mission-control-antfarm/SKILL.md'; idx='skills/gpos-universe-main/references/need-trigger-index.md'
wagon='gpos-lil-dali-wagon'; cont='gpos-mission-continuation'
wagon_body='''---
name: gpos-lil-dali-wagon
description: >-
  For substantive GPOS creative exploration, unfamiliar constraints, alternative engineering concepts, artistic choices or useful cross-domain combinations where the obvious known solution is insufficient, apply the existing Lil Dali’s Wagon of Imagination and Absolute Imagination methods; preserve the original recipe, separate hypothesis from verified mechanism, and return bounded options to existing reasoning and production owners.
---

# Lil Dali’s Wagon of Imagination — bounded creative exploration
Read [references/source-and-proof.md](references/source-and-proof.md) for source scope and recovery limits. WünderKinder World remains the existing creative district; no parallel department, engine, or new authority.

## Method
1. Pin the actual problem, recipient, constraints, Owner taste, protected baseline and desired effect. Recover existing solutions and exact source first (CELLAR BEFORE BUILD / RIGHT MEMORY). Direct known deterministic work stays direct; do not force creative detours.
2. Where genuine novelty adds value, use recovered Wagon donor methods: separate observed effect from documented mechanism, identify useful underlying principles, and explore a small set of genuinely different plausible combinations, including the existing solution as control. Cross-domain analogies suggest hypotheses, not proofs. Prefer reuse, selective detail, resource economy, meaningful visual state, recognizable structure and coherent experience where relevant. These are documented research directions, not a reconstructed 35-ingredient inventory.
3. Compare each candidate against the actual constraints, compatibility, expected benefit, downside, and smallest decision-changing test. State which is promising, which fails or remains unknown. Include a safe fallback; do not generate alternatives merely to reach a quota. Do not silently replace frozen style, existing protected source or a proven contract.
4. Return proposals to Absolute Brain for evidence-led selection, POIROT for unresolved causal questions, Marge/Jenny and approved producers for actual art/UI/production where applicable, AntiSKID for claims, and Hermes/TOOL007 for compatible verified learning. An advisory method applied in chat is not an executable Wagon invocation. Distinguish observation, hypothesis, local reproduction, native field and release.
5. Existing retro research sequence remains in force for that workstream: discuss/reconcile/dedupe before mixing; original 35 protected; ingredient 31 Retro Game Combo enriched rather than replaced only through applicable approval. Do not infer that a whole-family review or integration has completed. Preserve rejected lantern result and timing-sensitive retest as counterevidence, not universal success.

## Boundaries
The exact original Final35 recipe, ingredient-level inventory and executable archives are unrecovered in this preparation. Do not invent missing ingredients, generations, algorithms, engine calls or proof. For a recipe-specific request recover the original or HOLD that branch. This Skill is a bounded instruction-only creative route, not recovered full Absolute Imagination runtime, new producer, new Image Creator permission, or artistic acceptance. Existing Oct31 GPOS image-generator prohibition, Ralphie/Reader/Illustrator face HOLDs, retro/music parks, LAB19 and Owner gates remain. No generation/production merely because discussion mentions visual design. Return to pinned mission; use compact A11 then Bone Watch.
'''
cont_body='''---
name: gpos-mission-continuation
description: >-
  For substantive GPOS multi-step assignments, examination preparation, partial or blocked returns, repeated premature handoffs, or requests to continue an agreed mission, apply existing ONE GO, Dad’s Door and TOOL006 A08–A11; plan coherent outcome-based work, execute independent admitted steps now, stop only affected blocked routes, and finish with verified result or exact real dependency rather than redundant Owner GO.
---

# Mission Continuation & Execution — existing TOOL006 assembly
Read [references/source-and-proof.md](references/source-and-proof.md). This is an instruction assembly of existing mechanisms, not a second Mission Control, new gate, scheduler, executor, or permission.

## Start with the actual mission
- Interpret Owner message using A08: ACK, DECISION, AUTHORIZATION, MISSION CHANGE or HOLD. Pin current outcome, authority, exact CURRENT and acceptance evidence. Do not revive a parked historical priority because a source is older or more detailed. Examination preparation is the Dec8 current mission; Hands connector is parked, LAB19 RED unchanged, unless Owner changes scope. No external exam criteria assumed.
- Plan backwards from the agreed deliverable: identify dependent steps, useful independent branches, known qualified methods and protected state. Group compatible work by meaningful results, not tiny checklists. Use CELLAR BEFORE BUILD; prefer existing verified evidence over needless re-tests. A repeat must answer a changed question, repair/regression need or material evidence gap. Apply Absolute Brain/Basket, POIROT/Pumpkin, Pacemaker/Observer or DFR only where their real need fits. Do not invent a pulse, worker, background job or additional tests merely for a score.
- A06/A07 admission remains controlling; use DAD-001 only for already-authorized safe bounded GREEN work, no new permissions. Execute actual available qualified operations within this turn. A report of planned actions is not execution. A successful intermediate checkpoint is not mission completion. Continue the exact next unfinished admitted operation without another GO when possible. Verify material postconditions, retain first failures and source lineage.

## Before returning to Owner
- Use A09 RETURNED for a specialist return to the pinned parent; resume useful admitted work now. If one branch is blocked, finish independent authorized branches first. No retries/workarounds of a safety or permission block. OWNER NEEDED only for concrete missing input, explicit consent or human-only interface action; HOLD only affected operation at actual restriction; DONE only with agreed outcome verified. If no useful executable step remains, state precise dependency, useful result already delivered, and next action. No claim of ongoing work after turn ends.
- A10 checks actual expected and material forbidden effects; independent witness if warranted. A11 VERIFIED/PARTIAL/HOLD at exact proof tier, Marusya records actual durable write/readback or NOT_WRITTEN, then Bone Watch. Do not use a receipt as a substitute for the unfinished work. For assessment, preserve first answer and actual receipts, do not prefeed the assessor key, do not count same-author fixtures as independent examination. No new certification, native hook, installation, deployment, protected mutation or promotion from this Skill.
'''
wref='''# Source and proof — Wagon
- Exact retrieved roadmap `GPOS_Retro_Games_Molecular_Roadmap_v01_2026-12-04.md` file_00000000d7ac81f5843fcc539356e1cf: WünderKinder World, original 35, ingredient 31, research distinction D/A/O/H, recover prior evidence, mechanism extraction/reconstruction/combination/transfer. Weather Works Mini01 23/23 local browser after timing-sensitive retest, 32 single-channel reconstruction checks; Owner-reported phone bake/GO/STOP not measured FPS, power or anti-flicker proof. Washed-out lantern rejection retained. Revalidate later workstream revisions before any action.
- `GPOS_RETRO_GAMES_EXPEDITION_CURRENT_C00_2026-12-04.md` file_000000000c5881f59efd43b31298f3ec: Owner-approved discussion-first, no individual family mixing by default, preserve original recipe; review current successor before resuming expedition.
- `GPOS_Art_Foundations_DB_Catchup_RECEIPT_2026-12-04.md` file_00000000aa3481f5ac59a6cf5de87d1f and `GPOS_Basket_Ultimate_LAB04A_CURRENT_2026-12-05.md` file_000000006ff881f59d63586cf0ae97f2 explicitly retain unrecovered original Final35 recipe/archives. No ingredient-level completeness or executable invocation. Documented directions only. Engineering beyond art is a proposed advisory application to qualify, not an existing general proof.
- Current Project Chessboard §11 and R1: no GPOS image generator. Preserve original artistic and production authority. Exact original recipe remains a targeted recovery dependency for full recipe-specific work, not a blocker to bounded advisory exploration.
'''
cref='''# Source and proof — continuation
- `TOOL006_MISSION_CONTROL_13_ACCESSORIES_v0.1.md` file_000000007ca081f5853f9acf73bd7e07: actual A08, A09, A10, A11 definitions; A06/A07 before work; independent witness conditional.
- `GPOS_ONE_TEAM_CHESSBOARD_WORKCARD_2026-10-30.md` file_0000000084c081f595c44dedf376a88e: existing ONE GO already admitted tasks, protected gates unchanged.
- `GPOS_Dads_Door_GREEN_Runtime_Restoration_CURRENT_2026-12-07.md` file_00000000249481f5bff51b947a459d21: bounded authorized green work, no authority expansion.
- `GPOS_Mission_Control_ONE_GO_Continuation_Repair_CURRENT_2026-12-08.md` file_000000002a1081f58c6b55aa315f6ff1: observed premature stopping, checkpoint vs mission, no duplicate GO, exact blocker. Older Hands-first return superseded by Owner mission change.
- `GPOS_Examination_Readiness_CURRENT_2026-12-08.md` file_000000002a6081f5a09ea417f600b3d8: examination now primary, existing 13-case assessment not run, no independent qualification. R-014F remains OPEN. Exhibit reviewed 199 manifest entries and 14 checks; prior one native job not fresh dispatch. Keep negative evidence and preserve current authorization.
- This module does not certify behavior. Fresh first-pass tasks are required after installation; no other Skill or test should be repeated just to create progress.
'''
def build(parent,version,number,slug,body,ref,mainadd,mcadd,idxadd):
    before=sha(parent)
    with zipfile.ZipFile(parent) as z: old={n:z.read(n) for n in z.namelist()};assert z.testzip() is None
    new=dict(old);desc=f'GPOS Universe v{version}: {number} Skills, {slug}; instruction-only staged review candidate.'
    for k in ['plugin.json','.codex-plugin/plugin.json']:
        j=json.loads(old[k]);j['version']=version;j['description']=desc
        if 'interface' in j:
            for f in ['shortDescription','longDescription']:j['interface'][f]=desc
        new[k]=(json.dumps(j,indent=2,ensure_ascii=False)+'\n').encode()
    for k,s in [(main,mainadd),(mc,mcadd),(idx,idxadd)]:new[k]=old[k]+('\n\n'+s.strip()+'\n').encode()
    prefix='skills/'+slug+'/'
    new[prefix+'SKILL.md']=body.encode();new[prefix+'references/source-and-proof.md']=ref.encode()
    readme=f'README_V{version.replace(".","_")}_STAGED.md'
    new[readme]=(f'# {desc}\nParent SHA256 {before}. One new module only. Preserve existing plugin identity and all earlier members. Existing installed state remains v0.7.6 eleven Skills until Owner install/readback. Stage 06 (12) before Stage 07 (13), separate installation and natural qualification. Full original installed export not rechecked. No new executable, permission, connection or release. R-014F remains OPEN.\n').encode()
    out=D/f'GPOS_Universe_v{version.replace(".","_")}_{"Stage06_Wagon" if number==12 else "Stage07_Continuation"}.zip'
    with zipfile.ZipFile(out,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=9) as z:
        for n,v in new.items():z.writestr(n,v)
    with zipfile.ZipFile(out) as z:actual={n:z.read(n) for n in z.namelist()};crc=z.testzip()
    changed={n for n in old if old[n]!=actual[n]};added=set(actual)-set(old)
    expected={'plugin.json','.codex-plugin/plugin.json',main,mc,idx};addexpected={prefix+'SKILL.md',prefix+'references/source-and-proof.md',readme}
    skillset=lambda a:{n.split('/')[1] for n in a if re.fullmatch(r'skills/[^/]+/SKILL.md',n)}
    links=re.findall(r'\]\(([^)]+\.md)\)',body)
    checks={
      'parent unchanged':sha(parent)==before,
      'CRC and byte map':crc is None and actual==new,
      'all parent members retained':set(old)<=set(actual),
      'exact change allowlist':changed==expected,
      'exact addition allowlist':added==addexpected,
      'all existing skill trees unchanged except routing append':all(actual[n]==old[n] for n in old if n.startswith('skills/') and n not in {main,mc,idx}),
      'routing append preserves original bytes':all(actual[n].startswith(old[n]) for n in (main,mc,idx)),
      'skill identities and count':skillset(actual)==skillset(old)|{slug} and len(skillset(actual))==number,
      'manifest version identity and schema':all(json.loads(actual[n])['name']=='gpos-universe' and json.loads(actual[n])['version']==version for n in ['plugin.json','.codex-plugin/plugin.json']) and json.loads(actual['plugin.json'])['$schema']==json.loads(old['plugin.json'])['$schema'],
      'reference targets and frontmatter':all(posixpath.normpath(prefix+l) in actual for l in links) and f'name: {slug}' in body,
      'no executable or connector added':all(n.endswith('.md') for n in added),
      'source limits and protected boundaries present':all(x in body for x in (['Final35','LAB19','image-generator prohibition','AntiSKID'] if number==12 else ['A08','A09','A10','A11','LAB19','OWNER NEEDED','DAD-001','A06/A07'])),
      'current exam routing and compact return': 'Examination' in mainadd and ('Bone Watch' in body) and 'LAB19' in mainadd,
    }
    receipt={'scope':'static package checks only; not installed/natural-use/native proof','parent':parent.name,'parent_sha256':before,'candidate':out.name,'candidate_sha256':sha(out),'bytes':out.stat().st_size,'entries':len(actual),'skills':sorted(skillset(actual)),'changed':sorted(changed),'added':sorted(added),'checks':checks,'passed':sum(checks.values()),'total':len(checks)}
    (O/f'v{version}_receipt.json').write_text(json.dumps(receipt,indent=2)+'\n');assert all(checks.values()),receipt
    return out,receipt
p12,r12=build(base,'0.7.7',12,wagon,wagon_body,wref,'''## CURRENT Stage 06 — bounded Wagon creative route (2026-12-08)
Candidate twelve Skills; actual installed count requires readback. Examination preparation now primary; prior Hands-first scheduling is superseded for this mission only. Hands connector parked, LAB19 RED unchanged. For unfamiliar constraints or creative alternatives where known solution is insufficient, select `../gpos-lil-dali-wagon/SKILL.md` early before substantive recommendation. Use source-grounded donor exploration, keep exact original 35 protected, unknown recipe-specific work HOLD, return candidates to Absolute Brain and existing producers/QA. No image generation, native execution or automatic learning. Preserve negative field evidence. Stage06 installation and first-pass behavior pending.''','''## Stage06 creative exploration
A04/A05 selects `../gpos-lil-dali-wagon/SKILL.md` only when creative alternatives are materially useful; direct deterministic work stays direct. A06/A07 unchanged. Preserve original recipe, source and proof boundaries; hand selected hypothesis to Absolute Brain, applicable producer and AntiSKID. Examination priority supersedes stale Hands-first navigation; blocked branches remain blocked. No new producer or authority.''','''### Stage06 candidate trigger
Novel constraints or material creative alternatives → Lil Dali’s Wagon of Imagination; bounded advisory exploration, exact original recipe unrecovered; handoff to Absolute Brain and existing production/QA. No forced creative routing.''')
p13,r13=build(p12,'0.7.8',13,cont,cont_body,cref,'''## CURRENT Stage 07 — ONE GO continuation route (2026-12-08)
Candidate thirteen Skills; actual installed count requires readback. Examination preparation primary. Hands operational connector parked; LAB19 RED unchanged. When a substantive assignment has dependent steps, incomplete specialist return, blocked branch or explicit continuation, select `../gpos-mission-continuation/SKILL.md` at planning and again before closing. Pin outcome, decide meaningful batch, carry out next useful authorized operation now; continue independent work despite a blocked branch. A09 RETURNED resumes, not ends, mission. A09 DONE requires verified intended result, OWNER NEEDED/HOLD requires concrete genuine dependency. Keep A06/A07, DAD-001, A10/A11, protected gates and compact receipt immediately before Bone Watch. No background work, automatic authorization or new executable. R-014F remains OPEN; stage install and natural-use proof pending.''','''## Stage07 continuation routing
At planning and before delivery of multi-step substantive work, apply `../gpos-mission-continuation/SKILL.md`: pinned outcome, smallest useful batch, real admitted execution, next unfinished authorized action, unaffected branches, verified completion or exact dependency. No duplicate GO, no unchanged retries without decision value. Existing A08–A11 owns state; no second dispatcher. Examination is current priority; preserve all HOLDs. No new authorization.''','''### Stage07 candidate trigger
Multi-step assignment, partial return, premature stop or blocked branch → Mission Continuation & Execution; ONE GO/A09 governs actual next admitted operation and exact return. No background scheduler or expanded authority.''')
print(json.dumps([r12,r13],indent=2))
