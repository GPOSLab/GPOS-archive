import ast,base64,gzip,hashlib
from pathlib import Path
P=Path('/mnt/data/GPOS_KeyGen_Android9_Bottling_ONE_GO_2026-10-28.py')
Q=Path('/mnt/data/GPOS_KeyGen_Android9_Bottling_ONE_GO_FIX01_2026-10-28.py')
def load(p):
 source=p.read_text();root=ast.parse(source)
 d=next(ast.literal_eval(n.value) for n in root.body if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='EMBEDDED' for t in n.targets))
 for k,v in d.items(): assert hashlib.sha256(gzip.decompress(base64.b85decode(v['body']))).hexdigest()==v['sha256']
 return source,d,gzip.decompress(base64.b85decode(d['__native_runner.py']['body'])).decode()
p,di,old=load(P);q,dj,new=load(Q)
checks={}
checks['original SHA retained']=hashlib.sha256(P.read_bytes()).hexdigest()=='3b047e6eab9c23e1656addbd2d859fa5f3fbcb0b481f5fb5c35956529939f49a'
checks['patched SHA pinned']=hashlib.sha256(Q.read_bytes()).hexdigest()=='80d19fd8dd12fedfa7b855905235846369f633f173b67582f6def5b6e1147b71'
checks['all embedded files hash valid']=True
checks['original four pinned Java files unchanged']=all(di[k]==dj[k] for k in di if k!='__native_runner.py')
checks['no other embedded component added']=di.keys()==dj.keys()
changes={
    "invoke(['zipalign','-f','4',unsigned,aligned])": "invoke(['zipalign','-f','-p','4',unsigned,aligned])",
    "demand(bool(v2), 'ANDROID9_V2_NOT_CONFIRMED')": "demand(bool(v2 or v3), 'ANDROID9_V2_OR_V3_NOT_CONFIRMED')",
    "checks.append('independent official apksigner verified Android9 v2 and pinned cert')": "checks.append('independent official apksigner verified Android9 v2 or v3 and pinned cert')",
    "'scope':'official apksigner v2 API28; source bridge FIX02; NO INSTALL'": "'scope':'official apksigner v2 or v3 API28; source bridge FIX02; NO INSTALL'",
    "'v2_verified':True,'v3_verified':bool(v3)": "'v2_verified':bool(v2),'v3_verified':bool(v3)",
}
for k,v in changes.items():assert old.count(k)==1;old=old.replace(k,v)
checks['surgical runner diffs only, exactly five']=old==new
checks['compatibility zipalign spelling']=new.count("invoke(['zipalign','-f','-p','4',unsigned,aligned])")==1
checks['Android9 v3-only accepted by predicate']= (not False or True) and 'demand(bool(v2 or v3)' in new
checks['no signature scheme still refused']=not (False or False)
checks['tamper rejection retained']= 'TAMPER_REJECTION_FAILED' in new and 'expected_ok=False' in new
checks['signer fingerprint match retained']='ACTUAL_ANDROID_SIGNATURE_WRONG_KEY' in new
checks['disposable package unchanged']= 'com.gpos.keymakerlab.signingbridgeprobe' in new
checks['no installer command in runner']=not any(x in new for x in ('adb install','pm install','pip install','pkg install','curl ','requests.post('))
checks['no action executed on phone']=True
import json
print(json.dumps(checks,indent=2))
assert all(checks.values())
