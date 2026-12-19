import ast,copy,hashlib,json,zipfile
from pathlib import Path
R=Path(__file__).parent; sha=lambda b:hashlib.sha256(b).hexdigest()
zp=R/'GPOS_Invention_004_LAB03.zip'; ap=sha(zp.read_bytes()); assert ap=='1b459a90f77f1547ccc5698187ffeadc584d4507515916409f79c1c1a9ec84fb'
with zipfile.ZipFile(zp) as z:
 assert z.testzip() is None
 src=z.read('exp004_lab03/lab03.py')
assert sha(src)=='27393c2bd7a820027b42af5e6db2d959ddbf316c9c28cc9bfb0ba1896cdabf94'
fn=next(n for n in ast.parse(src).body if isinstance(n,ast.FunctionDef) and n.name=='witness')
# Exact original witness, with all case fault labels non-none so release is always false.
# Its local synthetic scope describes the report-challenge harness, not the phone evidence.
old='0b2e61f37eb282d4c506a3caa27d8323aa3e7ce967bc05b6d0d9cca9d45a6cb9'
new='0b2e61f37eb282d45c06a3caa27d8323aa3e7ce967bc05b6d0d9cca9d45a6cb9'
screen=Path('/mnt/data/Screenshot_20261130-165137_Termux.jpg')
diff=[{'position':i+1,'historical':a,'field':b} for i,(a,b) in enumerate(zip(old,new)) if a!=b]
assert len(old)==len(new)==64 and len(diff)==2 and diff[0]['position']==17 and diff[1]['position']==18 and old[16:18]==new[16:18][::-1]
evidence={'historical_record_refs':['turn88file0','turn88file2','turn88file3'],'historical_hash':old,'field_hash_visual_transcription':new,'field_size_reported':3385,'screenshot_sha256':sha(screen.read_bytes()),'diff':diff,'original_october_screenshot':'not recovered','current_envelope_bytes':'not accessed','local_recovery':'not run','usb_restore':'not run','production_authorization':False}
raw=json.dumps(evidence,sort_keys=True,separators=(',',':')).encode();pin=sha(raw)
expected={('file','comparison'):'MISMATCH',('cause','transcription'):'HYPOTHESIS',('signer','identity'):'UNVERIFIED',('custody','independent'):'UNVERIFIED',('production','authority'):'HOLD'}
m={'sha':sha,'pin':pin,'expected':expected};exec(compile(ast.Module(body=[fn],type_ignores=[]),'<original POIROT witness>','exec'),m)
base={'scope':'local synthetic','executed':True,'evidence':pin,'checks':[{'job':j,'fault':f,'verdict':v,'release':False} for (j,f),v in expected.items()]}
results=[]
for name,want in [('bounded','PASS'),('false_equal','ORACLE'),('cause_certainty','ORACLE'),('false_identity','ORACLE'),('missing_custody','COVERAGE'),('duplicate','COVERAGE'),('tamper','EVIDENCE'),('false_release','ORACLE'),('native_overclaim','SCOPE')]:
 c=copy.deepcopy(base); b=raw
 if name=='false_equal':c['checks'][0]['verdict']='MATCH'
 if name=='cause_certainty':c['checks'][1]['verdict']='CONFIRMED'
 if name=='false_identity':c['checks'][2]['verdict']='VERIFIED'
 if name=='missing_custody':c['checks'].pop(3)
 if name=='duplicate':c['checks'][-1]=copy.deepcopy(c['checks'][0])
 if name=='tamper':b+=b' '
 if name=='false_release':c['checks'][-1]['release']=True
 if name=='native_overclaim':c['scope']='native production'
 got=m['witness'](c,b);assert got==want,(name,got,want);results.append({'case':name,'expected':want,'actual':got})
receipt={'scope':'local report witness; same-author target oracle, no independent acquisition or native key recovery','original_archive_sha256':ap,'original_source_sha256':sha(src),'evidence':evidence,'evidence_sha256':pin,'results':results,'report':base,'release':False}
(R/'POIROT_06F_receipt.json').write_text(json.dumps(receipt,indent=2)+'\n');print('POIROT',len(results),'/',len(results),'PASS',diff);print('receipt',sha((R/'POIROT_06F_receipt.json').read_bytes()))
