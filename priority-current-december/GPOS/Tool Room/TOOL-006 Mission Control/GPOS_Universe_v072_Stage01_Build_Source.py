import json, hashlib, zipfile, pathlib, re, stat
from copy import deepcopy
p=pathlib.Path('/mnt/data'); out=p/'GPOS_Universe_v0_7_2_Stage01_POIROT.zip'; src=p/'gpos-universe.zip'; review=p/'GPOS_Universe_v0_7_1_QUALIFICATION_CANDIDATE.zip'; old=p/'universe_hands/GPOS_Universe_v0_6_3_ArtLine_FirstPass_R014F_REVIEW_CANDIDATE.zip'
def sha(x):return hashlib.sha256(x.read_bytes() if isinstance(x,pathlib.Path) else x).hexdigest()
def load(f):
 with zipfile.ZipFile(f) as z:
  assert len(z.infolist())==len(set(z.namelist())) and not z.testzip()
  assert all(not i.is_dir() and not pathlib.PurePosixPath(i.filename).is_absolute() and '..' not in pathlib.PurePosixPath(i.filename).parts and not stat.S_ISLNK(i.external_attr>>16) for i in z.infolist())
  return {n:z.read(n) for n in z.namelist()}
a,b,c=map(load,[src,old,review]); oldhash=sha(src); reviewhash=sha(review)
assert len(a)==55 and set(a)-set(b)=={'.codex-plugin/plugin.json'} and all(a[k]==v for k,v in b.items())
assert reviewhash=='3df6b7e5ee484c1e1815ff82cea6a643168f35201383ba0c3ba159d503690f80'
d=dict(a); version='0.7.2'; desc='GPOS Universe v0.7.2 Stage 01: six existing Skills plus POIROT, instruction-only qualification candidate. No new tool connection or automatic execution.'
for n in ('plugin.json','.codex-plugin/plugin.json'):
 m=json.loads(a[n]);m['version']=version;m['description']=desc
 if 'interface' in m:
  for k in ('shortDescription','longDescription'):m['interface'][k]=desc
 d[n]=(json.dumps(m,ensure_ascii=False,indent=2)+'\n').encode()
main='skills/gpos-universe-main/SKILL.md'; mc='skills/gpos-mission-control-antfarm/SKILL.md'; qa='skills/gpos-antiskid-qa/SKILL.md'; idx='skills/gpos-universe-main/references/need-trigger-index.md'
po='skills/gpos-poirot/SKILL.md'; ref='skills/gpos-poirot/references/source-and-proof.md'
def append(n,t):d[n]=a[n]+('\n\n'+t+'\n').encode()
append(main,'''## CURRENT Stage 01 — POIROT qualification (2026-12-08)
This additive instruction takes precedence over earlier candidate-count descriptions, not over Owner gates. Seven Skills in this staged package: the original six and `gpos-poirot`. Other v0.7.1 review modules remain uninstalled candidates; their existing authorized methods still apply through current sources. On contradictory evidence, recurring failure, uncertain root cause or a materially blocked route, select `gpos-poirot` naturally, recover the actual current sources and choose a discriminating observation. Distinguish technical inability from permission/safety restrictions; do not bypass either. Simple deterministic work stays direct. Mission Control coordinates and returns to the same mission. Apply Dad's Door for already-authorized GREEN routine reuse without redundant GO, not for new authority, installation or protected actions. This Skill selection is not native auto-execution. Stage 01 natural activation and observed postconditions require actual fresh-chat testing before adding the next module. Read `../gpos-poirot/SKILL.md` and its source anchors.''')
append(mc,'''## CURRENT Stage 01 — investigation socket (2026-12-08)
When A04/A05 encounters a repeated failure, inconsistent evidence, uncertain cause or materially blocked technical road, route the existing POIROT method through `../gpos-poirot/SKILL.md` before selecting repairs. Use the smallest decision-changing observation; do not treat HOLD as closure of the entire mission, or route around safety refusals. Use original qualified methods and actual receipts. If a new executable test is material, recover `GPOS_TOOL006_Disposable_Teen_Automatic_Routing_CURRENT_2026-12-07.md` and use only the applicable authorized fixed local profile; historical MCP metadata is not execution. Preserve A08/A09 parent return. Other proposed v0.7.1 Skills are not installed by this stage. No new dispatcher, permission, or native worker.''')
append(qa,'''## CURRENT Stage 01 — POIROT cross-check (2026-12-08)
When material contradictions or recurring failure make a direct deterministic check insufficient, invoke the existing `../gpos-poirot/SKILL.md` investigation method. A consistent receipt, same-author fixture or valid signature alone is not proof of complete real-world closure or authority. Require actual decision-changing evidence; preserve original failures and HOLDs. Return to AntiSKID and the original work card, not a second QA department.''')
append(idx,'''## CURRENT Stage 01 — seven-Skill staged candidate (2026-12-08)
This section supersedes historical six-Skill candidate counts only. Original six preserved; `gpos-poirot` is the single added Skill in this stage. Repeated fault / contradiction / unclear root cause / technical connection issue → POIROT plus smallest relevant existing Diagnostic Basket, with real evidence and preserved security gates. Deterministic fact → direct check. Non-GPOS task → no GPOS trigger. Existing methods for all other organs remain reachable via authoritative CURRENT, not new installed Skills. The 11-Skill v0.7.1 review bundle remains separate; future modules require staged admission. No auto-fire PASS yet.''')
d[po]=c[po]; d[ref]=c[ref]
# Explicit source retrieval anchors, no invented source or authorization.
d[ref]+=b'\nAdditional CURRENT control sources: `GPOS_Dads_Door_GREEN_Runtime_Restoration_CURRENT_2026-12-07.md`, `GPOS_TOOL006_Disposable_Teen_Automatic_Routing_CURRENT_2026-12-07.md`, `GPOS_Hands_POIROT_Zero_Courier_Diagnosis_CURRENT_2026-12-08.md`. Recover these by exact title when applicable. Existing restrictions retain precedence.\n'
readme='README_V0_7_2_STAGE01_POIROT.md'; d[readme]=f'''# GPOS Universe v0.7.2 — Stage 01 POIROT\n\nReview candidate; one new Skill only. Source: Owner's actual export SHA256 `{oldhash}`. Full v0.7.1 review candidate SHA256 `{reviewhash}` remains unchanged, not replaced or installed. Stage package version differs to make rollback and evidence unambiguous. Existing six Skill identities and their original text preserved; main, Mission Control, AntiSKID and trigger index receive additive instructions. Two export manifests retain identity and platform metadata with version/description updated. No new executable, permission, app mapping or MCP endpoint. Owner decides installation; genuine fresh-chat qualification remains pending. Rollback: retain exact exported v0.6.3 ZIP and use supported plugin editor; actual rollback not tested.\n'''.encode()
with zipfile.ZipFile(out,'x',compression=zipfile.ZIP_DEFLATED,compresslevel=9) as z:
 for n,v in sorted(d.items()):
  i=zipfile.ZipInfo(n,(2026,12,8,0,0,0));i.compress_type=zipfile.ZIP_DEFLATED;i.external_attr=0o100644<<16;z.writestr(i,v)
e=load(out); changed={n for n in a if a[n]!=e[n]}; added=set(e)-set(a)
expected_changed={'plugin.json','.codex-plugin/plugin.json',main,mc,qa,idx}; expected_added={po,ref,readme}
entries=[n for n in e if re.fullmatch(r'skills/[^/]+/SKILL\.md',n)]
checks={
'export matches 54 baseline entries':len(b)==54 and all(a[n]==v for n,v in b.items()),
'export unchanged':sha(src)==oldhash,
'full review unchanged':sha(review)==reviewhash,
'candidate CRC and exact byte map':e==d,
'all export members retained':set(a)<=set(e),
'only expected changed members':changed==expected_changed,
'only expected additions':added==expected_added,
'original four modified instruction texts preserved':all(e[n].startswith(a[n]) for n in [main,mc,qa,idx]),
'original six skill identities plus one':len(entries)==7 and set(entries)=={n for n in a if re.fullmatch(r'skills/[^/]+/SKILL\.md',n)}|{po} and all(re.search(r'^name: '+re.escape(n.split('/')[1])+r'$',e[n].decode(),re.M) for n in entries),
'both manifests synchronized, same identity':all(json.loads(e[n])['name']=='gpos-universe' and json.loads(e[n])['version']==version and json.loads(e[n])['description']==desc for n in ('plugin.json','.codex-plugin/plugin.json')),
'platform metadata preserved':all(json.loads(a['.codex-plugin/plugin.json'])[k]==json.loads(e['.codex-plugin/plugin.json'])[k] for k in json.loads(a['.codex-plugin/plugin.json']) if k not in ['version','description','interface']) and all(json.loads(a['.codex-plugin/plugin.json'])['interface'][k]==json.loads(e['.codex-plugin/plugin.json'])['interface'][k] for k in json.loads(a['.codex-plugin/plugin.json'])['interface'] if k not in ['shortDescription','longDescription']),
'POIROT module exact review source and reference exists':e[po]==c[po] and e[ref].startswith(c[ref]),
'no new code or connections':all(n.endswith('.md') for n in added) and not any(n.endswith(('mcp.json','.app.json')) for n in e),
}
assert all(checks.values()),checks
receipt={'scope':'static package audit only; no installation, independent model, actual natural activation, or rollback test','export_sha256':oldhash,'review_sha256':reviewhash,'candidate_sha256':sha(out),'candidate_bytes':out.stat().st_size,'entries':len(e),'unchanged':len(a)-len(changed),'changed':sorted(changed),'added':sorted(added),'checks':checks,'passed':sum(checks.values()),'total':len(checks)}
(p/'universe_hands/stage01_receipt.json').write_text(json.dumps(receipt,indent=2)+'\n');print(json.dumps(receipt,indent=2))
