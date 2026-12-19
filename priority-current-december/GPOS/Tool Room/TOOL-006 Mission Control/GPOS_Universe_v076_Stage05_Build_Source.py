from pathlib import Path, PurePosixPath
import hashlib,json,zipfile,stat,re
p=Path('/mnt/data'); h=p/'universe_hands'
parent=p/'GPOS_Universe_v0_7_5_Stage04_Hermes.zip'; donor=p/'GPOS_Universe_v0_7_1_QUALIFICATION_CANDIDATE.zip'
out=p/'GPOS_Universe_v0_7_6_Stage05_Hands.zip'; delta=p/'GPOS_Universe_v076_Project_Sources_Delta_2026-12-08.md'
def sha(v): return hashlib.sha256(v.read_bytes() if isinstance(v,Path) else v).hexdigest()
def load(v):
 with zipfile.ZipFile(v) as z:
  assert z.testzip() is None and len(z.namelist())==len(set(z.namelist()))
  assert all(not i.is_dir() and not PurePosixPath(i.filename).is_absolute() and '..' not in PurePosixPath(i.filename).parts and not stat.S_ISLNK(i.external_attr>>16) for i in z.infolist())
  return {n:z.read(n) for n in z.namelist()}
ph,dh=sha(parent),sha(donor)
assert ph=='fead52c4287c6fec6aee852d3edb84aa5a9bf3d1a36d5b7987004848af4ae307'
assert dh=='3df6b7e5ee484c1e1815ff82cea6a643168f35201383ba0c3ba159d503690f80'
a,c=load(parent),load(donor); d=dict(a)
main='skills/gpos-universe-main/SKILL.md'; mc='skills/gpos-mission-control-antfarm/SKILL.md'; idx='skills/gpos-universe-main/references/need-trigger-index.md'; hermes='skills/gpos-hermes/SKILL.md'; href='skills/gpos-hermes/references/source-and-proof.md'; close='skills/gpos-mission-control-antfarm/references/v0-7-5-compact-closeout.md'; prod='skills/gpos-full-production-cycle/SKILL.md'; hands='skills/gpos-grandma-hands/SKILL.md'; handref='skills/gpos-grandma-hands/references/source-and-proof.md'; readme='README_V0_7_6_STAGE05_HANDS.md'; repair='skills/gpos-universe-main/references/v0-7-6-routing-repair.md'
manifest=['plugin.json','.codex-plugin/plugin.json']; desc='GPOS Universe v0.7.6 Stage 05: eleven Skills, Grandma Hands, learning-route and compact closeout repair. Instruction-only candidate.'
for n in manifest:
 m=json.loads(a[n]);m.update(version='0.7.6',description=desc)
 if 'interface' in m:
  for k in ('shortDescription','longDescription'):m['interface'][k]=desc
 d[n]=(json.dumps(m,ensure_ascii=False,indent=2)+'\n').encode()
def append(n,t):d[n]=a[n]+('\n\n'+t+'\n').encode()
core='''## CURRENT Stage 05 — early learning admission, source freshness and Hands (2026-12-08)
Eleven Skills: original six, POIROT, Absolute Brain, GENESIS, Hermes and `gpos-grandma-hands`. This supersedes earlier stage counts, not Owner authority. Stage04 screenshots show useful learning methods, Hermes not explicitly routed, DAD-001 not explicitly checked, partial TOOL007 appraisal, and a prior missing compact receipt; later receipt surfaced the omissions. Cause is unverified. Do not award a retroactive natural-use PASS. R-014F OPEN.
- BEFORE substantive cross-project reuse, reusable improvement, learning transfer or knowledge reconciliation advice, select Hermes via the existing A04/A05 and A06 method route, not merely as an end-of-answer name. Read `../gpos-hermes/SKILL.md` and apply donor/recipient, evidence, dedupe, compatibility and return method. Explicitly evaluate DAD-001 only when a bounded already-authorized action is relevant; on advice-only say no action/permission needed, not a new approval. Keep TOOL007 appraisal separate from promotion.
- For material CURRENT claims, recover the exact relevant newer source and reconcile per claim/scope before relying on older summaries. For LAB09 external capture identity/replay the Dec7 FIX02 local candidate supersedes FIX01 for the repaired scope only; preserve other valid evidence and open mixed-writer/concurrency/field gates. Do not freeze any record as globally latest.
- File/device/transfer or actual file-handling request: select `gpos-grandma-hands`, inspect admitted input and the existing authorized tool/host/contract first; distinguish local processing from real device access, preview from file admission, supported manual attachment from automation. No invented file path, app identity, native host or broad transfer permission. Preserve LAB19 RED.
- Before sending the final substantive response, check the existing A11 receipt is actually present immediately before BONE WATCH / MINING FINDINGS or Nothing learned. Keep receipt brief, with omissions/NOT_WRITTEN visible. Do not perform extra work solely to fill it. An advisory receipt cannot establish native execution.
- Continue independent authorized useful steps without waiting for redundant Owner GO. Only pause the affected action at a genuine dependency, permission or safety gate. Preserve installed originals, the negative field evidence and separate installation/behavioral qualification. Hands and Hermes natural-use proof pending; no runtime or remote connection asserted.
Read `references/v0-7-6-routing-repair.md` when applicable. Existing core routing and A07 admission remain controlling.'''
append(main,core)
append(mc,'''## CURRENT Stage 05 — admission-to-return repair (2026-12-08)
A04/A05: learning/reuse across applications is an early Hermes method need, not merely Bone Watch at closeout. Recover applicable CURRENT source including later exact repair scope, DAD-001 authority check only when actual action is contemplated, and select the recipient-specific qualification. For file/device work read `../gpos-grandma-hands/SKILL.md` before selecting a supported actual road; no LAB19 bypass or invented app/backend. Continue unrelated authorized work. At A11 use the existing six-row compact receipt, immediately before Bone Watch, even when advisory/PARTIAL/HOLD; the omission itself is a recorded R-014F defect. Preserve first attempt; no retrospective pass or unnecessary rerun. See `../gpos-universe-main/references/v0-7-6-routing-repair.md`.''')
append(idx,'''## CURRENT Stage 05 — eleven-Skill candidate
Cross-project learning/reuse → Hermes early at admission, TOOL007 appraisal and recipient evidence; Dad's Door checks already-authorized GREEN action, not permission expansion. Material currentness → exact later applicable source and scope reconciliation. Actual files/devices → Grandma Hands with real input admission and qualified tools. Closeout → compact A11 immediately before Bone Watch. See `v0-7-6-routing-repair.md`.''')
append(hermes,'''## Stage05 correction — early selection and freshness
For a cross-project reuse or learning question, apply this method at initial decision, before recommendations. Identify the finding, original verified scope, intended recipient, exact applicability and counterevidence, dedupe/appraisal, safe recipient acceptance and learning return. Advice-only work must not claim changes. Evaluate Dad's Door for any proposed actual safe routine reuse; no redundant GO for an already-authorized operation, no permission from a GREEN label. For external capture scope identity use current Dec7 LAB09 FIX02 candidate rather than FIX01 for that repaired scope; no mixed-writer, concurrency or deployed memory claim. Read `references/source-and-proof.md` and preserve historical validity. Close with existing compact A11 immediately before Bone Watch; do not hide missing method, missing data or absent authorization. Stage04 failure remains evidence, not an accepted natural activation.''')
append(close,'''## Stage05 placement and self-check
Immediately before sending a substantive final answer, ensure one compact Mission Control receipt (six rows or equivalent concise text) appears immediately before Bone Watch. This is a presentation check of the existing A11, not a new gate. If the task is incomplete say PARTIAL/HOLD and keep authorized work moving. Method and source claims must be actual; don't add a ceremonial roster or claim tests to populate a row. No further Owner reminder required.''')
append(prod,'''## CURRENT Stage 05 — Hands admission
For a material GPOS file, package, device or delivery operation select `../gpos-grandma-hands/SKILL.md` at the existing work-card admission. Reuse actual authorized input, source and qualified tool/host; separate build, delivery, execution and verified return. Do not infer permission, general remote upload or automatic device connection from Skills or the old field proof. Preserve LAB19 RED and all protected signing/installation gates.''')
# Reuse previous Hands Skill. Replace only its nonexistent staged reference with actual module reference.
old='`../gpos-universe-main/references/v0-7-1-qualification-and-current-sources.md`'; assert c[hands].decode().count(old)==1
d[hands]=c[hands].decode().replace(old,'`references/source-and-proof.md`').encode()+b'\n\n## Stage05 return\nUse the existing A11 compact receipt immediately before Bone Watch. When an admitted file is available, perform authorized local inspection instead of asking Owner to repeat the transfer. The actual user attachment of the Universe export established manual file admission in this conversation, not automatic phone access. No new backend, plugin app ID, device control, general upload, release or LAB19 alternate route.\n'
source_names=['GPOS_LAB09_FIX02_Disposable_Teen_Memory_Repair_CURRENT_2026-12-07.md','GPOS_Dads_Door_GREEN_Runtime_Restoration_CURRENT_2026-12-07.md','GPOS_HERMES_LEARNING_BOUNDARY_OWNER_CORRECTION_2026-10-31.md','GPOS_Hands_LAB19_Core_v22_PARTIAL_INTEGRATION_HOLD_CURRENT_2026-12-06.md','GPOS_Hands_LAB18_Core_v21_Live_Reporting_CURRENT_2026-12-06.md','GPOS_Hands_Native_Stage_PASS_CURRENT_2026-12-08.md','GPOS_TOOL006_Native_Preview_LAB01_CURRENT_2026-12-05.md','GPOS_Hands_Preview_Picker_Field_Result_CURRENT_2026-12-08.md','GPOS_Hands_POIROT_Zero_Courier_Diagnosis_CURRENT_2026-12-08.md','GPOS_Hands_Universe_Plugin_Extension_CURRENT_2026-12-08.md']
files={n:next(iter([f for f in [p/n,*h.glob('*/'+n)] if f.is_file()])) for n in source_names}; pins='\n'.join(f'- `{n}` — {f.stat().st_size} bytes; SHA-256 `{sha(f)}`.' for n,f in files.items())
append(href,'## Stage05 currentness repair\n'+ '\n'.join(f'- `{n}` — SHA-256 `{sha(files[n])}`.' for n in source_names[:3])+'\nFIX02 is scoped local candidate, not deployed; recover later evidence if applicable.')
d[handref]=c[handref]+('\n## Exact additional Hands source pins\n'+ '\n'.join(f'- `{n}` — {files[n].stat().st_size} bytes; SHA-256 `{sha(files[n])}`.' for n in source_names[3:])+'\nLAB19 remains blocked; LAB18 typed reports only. Recover exact CURRENT before any material action.\n').encode()
field=[p/'Screenshot_20261208-181543_ChatGPT.jpg',p/'Screenshot_20261208-181915_ChatGPT.jpg']; fieldpins='\n'.join(f'- `{f.name}` — SHA-256 `{sha(f)}`.' for f in field)
d[repair]=('''# Stage05 — existing routing repair, not new doctrine
Stage04 field observations: first screenshot cites Dec6 FIX01; Owner reports no closing receipt. Later screenshot reports RIGHT MEMORY, CELLAR, Learn-Once, One-Lego and Bone Mining applied, TOOL007 partial, Hermes not explicitly routed, DAD-001 not explicitly checked, workers not run. Later receipt is not proof of first-pass completion. These are partial screenshots and reported method statuses, not internal tool traces. No root cause proven. Preserve both and test changed route only.
'''+core+'\n\n## Exact source snapshots\n'+pins+'\n\n## Negative evidence\n'+fieldpins+'\n').encode()
d[readme]=('''# Stage05 Grandma Hands v0.7.6 — review candidate
Exact Stage04 candidate parent; adds one Skill and targeted routing/closeout repair. Owner installation reported and ten Skill entrypoints observed, full installed export not re-read. No native action, connection, app identity, installation, source-system write or promotion. Stage04 negative field result retained, not upgraded to PASS. See external receipt and source delta. Fresh-chat natural learning and Hands qualification pending. Preserve prior rollback ZIPs.\n''').encode()
with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED) as z:
 for n,b in d.items():z.writestr(n,b)
e=load(out);changed={n for n in a if a[n]!=e[n]};added=set(e)-set(a)
expected_changed=set(manifest+[main,mc,idx,hermes,href,close,prod]);expected_added={hands,handref,repair,readme}
def normalized(n):
 m=json.loads(e[n]);o=json.loads(a[n]);
 for k in ('version','description'):m.pop(k);o.pop(k)
 if 'interface' in m:
  for k in ('shortDescription','longDescription'):m['interface'].pop(k);o['interface'].pop(k)
 return m==o
skills={n.split('/')[1] for n in e if re.fullmatch(r'skills/[^/]+/SKILL.md',n)}
checks={
 'parent/donor unchanged and pinned':sha(parent)==ph and sha(donor)==dh,
 'CRC and exact map':e==d,
 'all parent members retained':set(a)<=set(e),
 'exact scoped changes and additions':changed==expected_changed and added==expected_added,
 'existing Skill text append-only':all(e[n].startswith(a[n]) for n in expected_changed-set(manifest)),
 'three qualified advisory module subtrees unchanged':all(e[n]==a[n] for n in a if n.startswith(('skills/gpos-poirot/','skills/gpos-absolute-brain/','skills/gpos-genesis/'))),
 'eleven exact Skill identities':len(skills)==11 and skills=={n.split('/')[1] for n in a if re.fullmatch(r'skills/[^/]+/SKILL.md',n)}|{'gpos-grandma-hands'} and all(('name: '+s+'\n').encode() in e[f'skills/{s}/SKILL.md'] for s in skills),
 'manifest identity/version and retained metadata':all(json.loads(e[n])['name']=='gpos-universe' and json.loads(e[n])['version']=='0.7.6' and normalized(n) for n in manifest),
 'source pins and failure evidence pinned':all(sha(f).encode() in e[repair] for f in [*files.values(),*field]),
 'early Hermes and DAD-001 scope':all(x.encode() in e[main] for x in ('BEFORE substantive cross-project reuse','DAD-001','no action/permission needed','FIX02')),
 'receipt placement and honest return':b'immediately before Bone Watch' in e[close] and b'PARTIAL/HOLD' in e[close] and b'NOT_WRITTEN' in e[close],
 'Hands boundaries and staged reference corrected':all(x.encode() in e[hands] for x in ('LAB19 archive-return safety block stays RED','actual conversation attachment','no hidden collection','No fake registered app ID','`references/source-and-proof.md`')) and old.encode() not in e[hands],
 'no executable or connector addition; target refs exist':all(n.endswith('.md') for n in added) and all(n.endswith(('.md','.json')) for n in changed) and all(n in e for n in (hands,handref,repair,close,hermes,href))
}
receipt={'scope':'static/package checks only; no fresh natural activation, installation, operational connection or execution','parent_sha256':ph,'donor_sha256':dh,'candidate_sha256':sha(out),'bytes':out.stat().st_size,'entries':len(e),'changed':sorted(changed),'added':sorted(added),'checks':checks,'passed':sum(checks.values()),'total':len(checks),'stage04':'partial: reported Hermes omitted, DAD-001 not explicitly checked, FIX01 cited; later receipt reported omissions. Preserve negative evidence.','stage05':'prepared; installation, targeted Hermes/Hands behavior and compact receipt still pending','initial_failure':'12/13 static: receipt placement wording did not match explicit check; changed wording to immediately before Bone Watch; initial failed ZIP and receipt retained'}
(h/'stage05_receipt.json').write_text(json.dumps(receipt,indent=2)+'\n');assert all(checks.values()),receipt
delta.write_text('# Universe v0.7.6 Stage05 — Project Sources delta\n2026-12-08 Toronto. Additive candidate to prior deltas; not installed. Keep Hands-first and all existing holds.\n\n'+core+'\n\n## Exact references\n'+pins+'\n\n## Field evidence\n'+fieldpins+'\n\n## Custody\n'+f'Candidate `{out.name}` SHA-256 `{sha(out)}`, {out.stat().st_size} bytes, {len(e)} entries, {sum(checks.values())}/{len(checks)} static checks. No live changes. Stage04 negative field evidence retained. No new Bone/XP.\n')
print(json.dumps(receipt,indent=2)); print(delta,delta.stat().st_size)
