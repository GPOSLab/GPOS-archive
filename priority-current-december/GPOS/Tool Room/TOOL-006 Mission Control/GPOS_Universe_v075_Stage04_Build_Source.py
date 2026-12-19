from pathlib import Path, PurePosixPath
import hashlib,json,zipfile,stat,re
p=Path('/mnt/data'); h=p/'universe_hands'
parent=p/'GPOS_Universe_v0_7_4_Stage03_GENESIS.zip'; donor=p/'GPOS_Universe_v0_7_1_QUALIFICATION_CANDIDATE.zip'
out=p/'GPOS_Universe_v0_7_5_Stage04_Hermes.zip'; delta=p/'GPOS_Universe_v075_Project_Sources_Delta_2026-12-08.md'
def sha(v): return hashlib.sha256(v.read_bytes() if isinstance(v,Path) else v).hexdigest()
def load(v):
 with zipfile.ZipFile(v) as z:
  assert z.testzip() is None and len(z.namelist())==len(set(z.namelist()))
  assert all(not i.is_dir() and not PurePosixPath(i.filename).is_absolute() and '..' not in PurePosixPath(i.filename).parts and not stat.S_ISLNK(i.external_attr>>16) for i in z.infolist())
  return {n:z.read(n) for n in z.namelist()}
ph,dh=sha(parent),sha(donor)
assert ph=='6ff5fd950db053f027805ba4e8331df5c479e842ff41f297ae17184d65d98175'
assert dh=='3df6b7e5ee484c1e1815ff82cea6a643168f35201383ba0c3ba159d503690f80'
a,c=load(parent),load(donor); d=dict(a)
main='skills/gpos-universe-main/SKILL.md'; mc='skills/gpos-mission-control-antfarm/SKILL.md'; idx='skills/gpos-universe-main/references/need-trigger-index.md'
hermes='skills/gpos-hermes/SKILL.md'; href='skills/gpos-hermes/references/source-and-proof.md'; close='skills/gpos-mission-control-antfarm/references/v0-7-5-compact-closeout.md'; readme='README_V0_7_5_STAGE04_HERMES.md'
manifest=['plugin.json','.codex-plugin/plugin.json']; desc='GPOS Universe v0.7.5 Stage 04: original six Skills, POIROT, Absolute Brain, GENESIS and Hermes. Compact Mission Control receipt; instruction-only candidate.'
for n in manifest:
 m=json.loads(a[n]);m.update(version='0.7.5',description=desc)
 if 'interface' in m:
  for k in ('shortDescription','longDescription'):m['interface'][k]=desc
 d[n]=(json.dumps(m,ensure_ascii=False,indent=2)+'\n').encode()
def append(n,t):d[n]=a[n]+('\n\n'+t+'\n').encode()
append(main,'''## CURRENT Stage 04 — Hermes and compact mission closeout (2026-12-08)
Ten Skills: original six plus POIROT, Absolute Brain, GENESIS and `gpos-hermes`. Supersedes older counts only. Stage03 Owner screenshot supports natural GENESIS architectural selection and conceptual wiring; Owner reports missing closing receipt. No full response or actual native integration verified. R-014F remains OPEN. On reusable findings, continuity, superseded claims or cross-job learning, select Hermes naturally; read `../gpos-hermes/SKILL.md` when applicable. Keep Dad's Door and Stage03 conditional rules. For each substantive GPOS work order, check the existing A09/A10/A11 closeout before finishing: one compact visible Mission Control receipt near the end, including actual method/evidence, disposition, next and durable-write status; then BONE WATCH / MINING FINDINGS or Nothing learned. See `../gpos-mission-control-antfarm/references/v0-7-5-compact-closeout.md`. A brief ordinary conversation needs no ceremony. Missing evidence must remain visible. No automatic external action, new gate, new permission, promotion or deployment. Hands remains a later dedicated Skill; existing qualified Hands routes are not removed. Fresh natural-use qualification required before next module.''')
append(mc,'''## CURRENT Stage 04 — compact A11 presentation and Hermes return (2026-12-08)
Enforce the existing compact work-receipt requirement as a visible closing section/card for each substantive GPOS work order, including advisory work, partial returns and HOLD. Use `references/v0-7-5-compact-closeout.md` for six short rows and existing status semantics. Do not replace A06 pre-action receipt, A07 admission, A08/A09 or A10 verification; no new gate. Apply Hermes (`../gpos-hermes/SKILL.md`) when material learning or continuity fits. Marusya records actual source, status, home and next, or NOT_WRITTEN; only claim durable recording after actual authorized write and appropriate readback. Preserve both opinions, traffic lights and Bone Watch. Do not mistake a self-reported receipt for independent evidence. If an applicable closeout was omitted, repair the existing return and record R-014F, without requiring Owner to repeat the mission or inventing completion.''')
append(idx,'''## CURRENT Stage 04 — ten-Skill candidate (2026-12-08)
Hermes → learning return, corrected claims, dedupe and continuity through existing TOOL007/TOOL005/TOOL006. Not Pit Stop. Compact A11 visible receipt required at substantive mission closeout; use `../../gpos-mission-control-antfarm/references/v0-7-5-compact-closeout.md`. No new execution or permanent learning permission. Earlier nine-Skill core routes remain applicable.''')
# Reuse Hermes donor. Correct source pointer and clarify historical test boundary.
old='Historical Pit Stop 18/22 results do not qualify or fail Hermes. Retrieve the exact Owner correction in the shared qualification source reference before any disputed routing.'
new='Historical 18/22 Pit Stop intake challenge results do not qualify or fail Hermes. Retrieve the exact Owner correction pinned in `references/source-and-proof.md` before any disputed routing.'
assert c[hermes].decode().count(old)==1
d[hermes]=c[hermes].decode().replace(old,new).encode()+b'\n\n## Mission return\nUse the existing TOOL006 compact A11 closeout reference `../gpos-mission-control-antfarm/references/v0-7-5-compact-closeout.md`. Preserve evidence, dedupe and recipient status; no promotion without the controlling gate. No separate learning authority or parallel storage.\n'
source_names=['GPOS_HERMES_LEARNING_BOUNDARY_OWNER_CORRECTION_2026-10-31.md','GPOS_Dads_Door_GREEN_Runtime_Restoration_CURRENT_2026-12-07.md','GPOS_Bone_Notebook_Cargo02_Appraisal_Owner_Approved_2026-12-07.md','TOOL006_MISSION_CONTROL_13_ACCESSORIES_v0.1.md','GPOS_GENESIS_V011_CURRENT_2026-12-05.md']
files={n:next(h.glob('*/'+n)) for n in source_names}; pins='\n'.join(f'- `{n}` — {f.stat().st_size} bytes; SHA-256 `{sha(f)}`.' for n,f in files.items())
d[href]=c[href]+('\n## Exact governing closeout and boundary sources\n'+pins+'\nRecover current source on use; pins are snapshot custody, not latestness.\n').encode()
rule='''# Compact Mission Control receipt — Stage04 presentation of existing A09/A10/A11
For every substantive GPOS job, including discussion/advice, real work, partial and blocked returns, close with one short visible receipt. Prefer a compact card or plain table if the surface supports it; plain text fallback is acceptable. Do not turn trivial unrelated chat into a work order. Existing pre-action receipt and A07 admission still apply; this is the existing A11 delivery presentation, not a new interlock or fabricated machine result.

| Row | Minimum information |
|---|---|
| Mission | Pinned task and action class |
| Method | Relevant methods actually applied, executed, selected-not-executed, or material N/A/HOLD |
| Evidence | Relevant CURRENT/source or actual tool result; proof tier and limits; required/forbidden effect check proportionate to task |
| Verdict | GPOS/DM verdicts (or refer to both stated above); A11 VERIFIED / PARTIAL / HOLD at stated scope |
| Return / next | A09 RETURNED / DONE / OWNER NEEDED / HOLD; blocker and smallest permitted next action |
| Marusya | Actual durable home/record identity and write/readback status, or NOT_WRITTEN / N/A with reason |

After receipt: **BONE WATCH / MINING FINDINGS** with evidence-linked candidate or exactly `Nothing learned.`. No forced new finding. Hermes routes actual learning through existing TOOL007 appraisal and authorized learning path; no automatic promotion, Pit Stop dependency or new storage. A10 PASS requires actual intended post-state, not merely command success; advisory reasoning can be verified only at advisory scope, not as a real diagnosis or operational execution. A08 ACK is not authorization; A09 return to mission is not permission to resume a STOP. For material changes preserve post-state and applicable independent witness; no claim of nonchange without meaningful evidence. State unavailable checks rather than hiding them. If a prior job omitted the receipt, recover its actual outcome and close only what can be substantiated; do not rerun work solely to create a receipt. Preserve R-014F until natural use is demonstrated.

Source anchors: original TOOL006 13 Accessories A06–A11, installed Mission Control compact work receipt, Hermes Owner correction, Dad's Door, Cargo02 approved scoped merges. Keep original authority and exact qualification boundaries.
'''
d[close]=rule.encode(); d[readme]=('''# Stage04 Hermes v0.7.5 — review candidate
Parent Stage03 exact archive pinned. Owner GO for preparation after screenshot of GENESIS conceptual routing and reported missing Mission Control receipt. Add one dedicated Skill, retain original nine, append only core route/closeout instructions and version metadata; no native action or install. Stage03 behavioral evidence limited to screenshot; closeout omission R-014F open. Stage04 fresh-chat natural learning and receipt qualification pending. No invented Bone/XP or production promotion. See source references and external receipt.\n''').encode()
with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED) as z:
 for n,b in d.items():z.writestr(n,b)
e=load(out); changed={n for n in a if a[n]!=e[n]}; added=set(e)-set(a)
expected_changed=set(manifest+[main,mc,idx]);expected_added={hermes,href,close,readme}
def normalized(n):
 m=json.loads(e[n]);o=json.loads(a[n]);m.pop('version');o.pop('version');m.pop('description');o.pop('description');
 if 'interface' in m:
  for k in ('shortDescription','longDescription'):m['interface'].pop(k);o['interface'].pop(k)
 return m==o
skills={n.split('/')[1] for n in e if re.fullmatch(r'skills/[^/]+/SKILL.md',n)}
checks={
 'parent/donor unchanged and pinned':sha(parent)==ph and sha(donor)==dh,
 'CRC and bytes match planned map':e==d,
 'all parent members retained':set(a)<=set(e),
 'exact changes only':changed==expected_changed,
 'exact additions only':added==expected_added,
 'original routing preserved':all(e[n].startswith(a[n]) for n in (main,mc,idx)),
 'POIROT, Absolute Brain, GENESIS byte unchanged':all(e[n]==a[n] for n in a if n.startswith(('skills/gpos-poirot/','skills/gpos-absolute-brain/','skills/gpos-genesis/'))),
 'ten exact Skill identities':len(skills)==10 and skills=={n.split('/')[1] for n in a if re.fullmatch(r'skills/[^/]+/SKILL.md',n)}|{'gpos-hermes'} and all(('name: '+s+'\n').encode() in e[f'skills/{s}/SKILL.md'] for s in skills),
 'manifest identity and version':all(json.loads(e[n])['name']=='gpos-universe' and json.loads(e[n])['version']=='0.7.5' for n in manifest),
 'platform metadata unchanged except version/description':all(normalized(n) for n in manifest),
 'Hermes source pins and explicit Owner boundary':all(sha(f).encode() in e[href] for f in files.values()) and b'not Pit Stop' in e[hermes] and b'no permanent new Bone/XP' in e[hermes],
 'closeout schema, A11 statuses and authority limits':all(x.encode() in e[close] for x in ('VERIFIED / PARTIAL / HOLD','RETURNED / DONE / OWNER NEEDED / HOLD','NOT_WRITTEN','Nothing learned.','A07 admission','BONE WATCH / MINING FINDINGS','not permission to resume a STOP')),
 'new references exist, no executable or connector addition':all(n.endswith('.md') for n in added) and all(n in e for n in (hermes,href,close)) and all(n.endswith(('.json','.md')) for n in changed)
}
receipt={'scope':'static/package only; not independent or natural-use qualification, no install, execution or learning promotion','parent_sha256':ph,'donor_sha256':dh,'candidate_sha256':sha(out),'bytes':out.stat().st_size,'entries':len(e),'changed':sorted(changed),'added':sorted(added),'checks':checks,'passed':sum(checks.values()),'total':len(checks),'stage03_evidence':'Owner screenshot shows GENESIS conceptual coordination; Owner reports absent closeout; no full response inspected','stage04':'prepared; Owner installation and fresh natural-use pending'}
(h/'stage04_receipt.json').write_text(json.dumps(receipt,indent=2)+'\n')
assert all(checks.values()),receipt
# Project sources companion, additive not installation.
delta.write_text('# Universe v0.7.5 Stage04 — Project Sources delta\n2026-12-08 Toronto. Additive to v0.7.4 and prior sources. Owner GO for Hermes and compact closeout candidate. No installed Project or plugin change.\n\n'+rule+'\n## Hermes route\n'+d[hermes].decode()+'\n## Source pins\n'+pins+'\n\n## Custody and qualification\n'+f'Candidate `{out.name}` SHA-256 `{sha(out)}`, {out.stat().st_size} bytes, {len(e)} entries, {sum(checks.values())}/{len(checks)} static checks. Parent intact. Stage03 observed conceptual selection; missing receipt reported by Owner; R-014F OPEN. Stage04 installation/natural-use pending. No new authority, Bone or XP.\n')
print(json.dumps(receipt,indent=2));print(delta,delta.stat().st_size)
