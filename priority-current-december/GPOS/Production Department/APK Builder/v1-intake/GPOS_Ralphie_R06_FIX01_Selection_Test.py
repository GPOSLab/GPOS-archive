import runpy,tempfile,hashlib,json,zipfile
from pathlib import Path
p=runpy.run_path('/mnt/data/GPOS_Ralphie_R06_FIX01_FullCycle.py');f=p['recover_signed_reference'];g=f.__globals__;sha=lambda x:hashlib.sha256(x.read_bytes()).hexdigest()
results=[]
with tempfile.TemporaryDirectory() as t:
 L=Path(t)/'LilBaker';shelf=Path(t)/'shelf';shelf.mkdir();sp=L/'Ralphie_R02_base'/'TESTSign_a'/'receipt.json';sp.parent.mkdir(parents=True);private=sp.parent/'Ralphie_R02_TEST.apk';private.write_bytes(b'exact original fixture');g['OLD']=sha(private);g['CERT']='a'*64;pkg='com.gpos.pocketabomination.lab04c';d={'L':L,'SHELF':shelf,'PKG':pkg,'sha':sha};r={'version_code':10};seen=[]
 def verify(d,p):seen.append(p)
 g['verify_sig']=verify
 def ok(label,route):
  a,v,refs,selected=f(d,sp,{},r);assert selected==route and seen[-1]==a;results.append(label)
 def hold(label):
  try:f(d,sp,{},r)
  except RuntimeError:results.append(label);return
  raise AssertionError(label)
 visible=shelf/('Ralphie_R02_TEST_SIGNED_'+g['OLD'][:16]+'.apk');ok('private only','R02_PRIVATE');visible.write_bytes(private.read_bytes());ok('two identical originals','R02_PRIVATE');private.unlink();ok('shelf only','R02_SHELF');visible.unlink();hold('no signed reference')
 D=L/'Ralphie_R05_Worker_fixture';D.mkdir();src=D/'unsigned.apk';ur=D/'receipt.json';rr=D/'R05_sign_receipt.json'
 with zipfile.ZipFile(src,'w') as z:z.writestr('classes.dex',b'fixture')
 signed=D/'signed.apk'
 with zipfile.ZipFile(signed,'w') as z:z.writestr('classes.dex',b'fixture');z.writestr('META-INF/CERT',b'fixture')
 h=sha(signed);dst=shelf/('Ralphie_R05_TEST_SIGNED_'+h[:16]+'.apk');dst.write_bytes(signed.read_bytes());u={'status':'RALPHIE_R05_UNSIGNED_SHELF_PASS','package':pkg,'parent_sha256':g['OLD'],'version_code':13,'unsigned_sha256':sha(src),'apk':str(src)};ur.write_text(json.dumps(u));v={'status':'RALPHIE_R05_SIGNED_TEST_SHELF_PASS','package':pkg,'cert_sha256':g['CERT'],'version_code':13,'unsigned_receipt_sha256':sha(ur),'unsigned_sha256':sha(src),'signed_sha256':h,'visible_path':str(dst)};rr.write_text(json.dumps(v));ok('R05 chained receipt fallback','R05_SIGNED_RECEIPT')
 for key,value in [('cert_sha256','b'*64),('unsigned_receipt_sha256','b'*64),('version_code',12),('package','wrong')]:rr.write_text(json.dumps({**v,key:value}));hold('reject '+key)
 rr.write_text(json.dumps(v));dst.write_bytes(b'corrupt');hold('reject changed signed artifact');dst.write_bytes(signed.read_bytes());src.write_bytes(b'corrupt');hold('reject changed unsigned artifact')
print(json.dumps({'checks':len(results),'passed':results,'scope':'local synthetic selection fixtures; certificate verifier mocked, actual native signing not tested'},indent=2))
