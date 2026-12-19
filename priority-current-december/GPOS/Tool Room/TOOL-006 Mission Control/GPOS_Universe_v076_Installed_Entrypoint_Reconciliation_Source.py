import hashlib, json, zipfile
from pathlib import Path
root=Path('/mnt/data')
work=root/'universe_hands'
# Actual resolver readback transcribed from this turn, with URI suffix and trailing whitespace removed.
observed={
'gpos-absolute-brain':(2475,'a7af5df6'),'gpos-antiskid-qa':(8792,'bc447e83'),
'gpos-character-barrel':(8729,'ca844459'),'gpos-commands-hooks':(10506,'cd8ab11f'),
'gpos-full-production-cycle':(15185,'80855c7a'),'gpos-genesis':(2916,'10e62029'),
'gpos-grandma-hands':(3898,'8f202804'),'gpos-hermes':(4219,'7573c9dc'),
'gpos-mission-control-antfarm':(25683,'b099cbea'),'gpos-poirot':(2551,'45c561ec'),
'gpos-universe-main':(21221,'509af821')}
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def fp(s):
 b=s.rstrip().encode('utf-16le'); h=2166136261
 for i in range(0,len(b),2): h=((h^(b[i]+256*b[i+1]))*16777619)&0xffffffff
 return len(b)//2,format(h,'08x')
package=root/'GPOS_Universe_v0_7_6_Stage05_Hands.zip'
with zipfile.ZipFile(package) as z:
 expected={n.split('/')[1]:fp(z.read(n).decode()) for n in z.namelist() if n.startswith('skills/') and n.endswith('/SKILL.md')}
 results={k:{'installed':v,'candidate':expected.get(k),'match':v==expected.get(k)} for k,v in observed.items()}
 assert set(expected)==set(observed)
 assert all(v['match'] for v in results.values())
 assert z.testzip() is None
r1=root/'GPOS_Mission_Control_Project_Sources_CURRENT_v076_R1_2026-12-08.md'
readback=work/'freshness_readback'/r1.name
assert r1.read_bytes()==readback.read_bytes()
assert sha(package)=='ac8b5a674ec8d3ae3b0303489a74ef0624b65343b6ed6fc6dd34a8367347fef3'
receipt={'scope':'actual installed Skill entrypoint text readback versus Stage05 candidate; exact mounted Project R1 versus earlier Library readback; not full installed archive or natural firing proof', 'candidate_sha256':sha(package),'entrypoints':results,'matches':sum(v['match'] for v in results.values()),'r1_sha256':sha(r1),'r1_equal_library_readback':True,'source_configuration':'two Project sources listed in previous turn; exact R1 mounted this turn','independent_fresh_chat_assessment':'not executed','owner_action_required':'only actual next Hands input/host dependency; no new approval for already authorized internal work','originals_changed':False}
(work/'continuation_reconcile_receipt.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps({k:v for k,v in receipt.items() if k!='entrypoints'},indent=2))
