import hashlib,json,os,re,runpy,shutil,sys,tempfile,zipfile
from pathlib import Path

def need(ok,msg):
 if not ok: raise RuntimeError(msg)
def sha(p):
 with open(p,'rb') as f:
  h=hashlib.sha256()
  for b in iter(lambda:f.read(1024*1024),b''):h.update(b)
 return h.hexdigest()
def one(items,label):
 need(len(items)==1,label+' missing or ambiguous');return items[0]

def main():
 home=Path.home();L=home/'GPOS/LilBaker';shelf=home/'storage/shared/GPOS/APKs/TEST/PocketAbomination'
 parcel=home/'GPOS/Hands/Inbox/0c6b655b-624e-4a13-bbfd-4c7c331d6f8f--GPOS_Ralphie_R05_Worker_Bake_Parcel.zip'
 need(sha(parcel)=='f79f8c7615314cd2b5a98164b32728208f1fb8327d6da29c91d8019beab13afd','original R05 parcel hash')
 for t in ('aapt2','apksigner','zipalign','keytool'):need(shutil.which(t),t+' missing')
 with tempfile.TemporaryDirectory(dir=L,prefix='R05SignVerify_') as td:
  T=Path(td);recipe=T/'recipe.py'
  with zipfile.ZipFile(parcel) as z:recipe.write_bytes(z.read('GPOS_Ralphie_R05_Worker_Unsigned_Bake.py'))
  need(sha(recipe)=='0f729057e3e2e54b28ade61843c62a6f1a58b413c39d63e4f8cc69bda8154781','recipe hash')
  x=runpy.run_path(str(recipe));d=x['donor']();run=d['run'];cert=x['CERT'];oldhash=x['OLD'];pkg=d['PKG']
  need(shelf==d['SHELF'] and L==d['L'] and shelf.is_dir(),'canonical shelf')
  old=one([p for p in shelf.glob('Ralphie_R02_TEST_SIGNED_*.apk') if sha(p)==oldhash],'retained R02 signed APK');x['verify_sig'](d,old)
  sp=one([p for p in L.glob('Ralphie_R02_*/TESTSign_*/receipt.json') if json.loads(p.read_text()).get('signed_sha256')==oldhash],'retained signing receipt');sr=json.loads(sp.read_text());rp=sp.parent.parent/'receipt.json';base=json.loads(rp.read_text())
  need(sr.get('status')=='RALPHIE_R02_SIGNED_TEST_SHELF_PASS' and sr.get('cert_sha256')==cert and sr.get('package')==pkg and sha(rp)==sr.get('unsigned_receipt_sha256'),'R02 signer provenance')
  rr=one([p for p in L.glob('Ralphie_R05_Worker_*/receipt.json') if json.loads(p.read_text()).get('status')=='RALPHIE_R05_UNSIGNED_SHELF_PASS'],'R05 unsigned receipt');r=json.loads(rr.read_text());digest=r['unsigned_sha256'];apk=Path(r['visible_path']);src=Path(r['apk']);version=base['version_code']+3
  need(r.get('package')==pkg and r.get('parent_sha256')==oldhash and r.get('version_code')==version and r.get('signing')=='NOT_RUN','R05 receipt identity')
  need(apk.parent==shelf and apk.name=='Ralphie_R05_UNSIGNED_'+digest[:16]+'.apk' and digest[:16].endswith('0283ca188a1') and src.resolve().is_relative_to(rr.parent.resolve()) and sha(apk)==sha(src)==digest,'R05 artifact identity')
  need(not list(shelf.glob('Ralphie_R05_TEST_SIGNED_*.apk')),'R05 already signed; do not duplicate')
  ks=sp.parent/'test-only.p12';pw=sp.parent/'test.pass';need(all(p.is_file() and not p.is_symlink() and p.stat().st_mode&0o077==0 for p in (ks,pw)),'retained private signer unavailable')
  der=T/'cert.der';run(['keytool','-exportcert','-alias','lab','-keystore',ks,'-storetype','PKCS12','-storepass:file',pw,'-file',der]);need(sha(der)==cert,'retained certificate mismatch')
  def metadata(p):
   b=run(['aapt2','dump','badging',p]);m=re.search(r"^package: name='([^']+)' versionCode='([^']+)'",b,re.M);need(m is not None,'APK metadata missing');return m.groups(),set(re.findall(r"^uses-permission(?:-sdk-23)?: name='([^']+)'",b,re.M))
  ident,perms=metadata(apk);prior,oldperms=metadata(old);need(ident==(pkg,str(version)) and prior[0]==pkg and int(prior[1])<version and perms==oldperms,'package/version/permission mismatch')
  protected={str(p):sha(p) for p in (old,rr,rp,sp,apk,src)}
  print('R05 unsigned artifact and retained signing certificate verified. Type SIGN RALPHIE UPDATE to sign locally; anything else stops.',flush=True)
  with open('/dev/tty') as tty: answer=tty.readline().strip()
  if answer!='SIGN RALPHIE UPDATE': print('HOLD: signing not authorized');return
  aligned=T/'aligned.apk';signed=T/'signed.apk';run(['zipalign','-f','-p','4',apk,aligned]);run(['apksigner','sign','--ks',ks,'--ks-type','PKCS12','--ks-key-alias','lab','--ks-pass','file:'+str(pw),'--v1-signing-enabled','true','--v2-signing-enabled','true','--in',aligned,'--out',signed]);x['verify_sig'](d,signed);run(['zipalign','-c','4',signed]);need(metadata(signed)==(ident,perms),'signed APK metadata mismatch')
  with zipfile.ZipFile(apk) as a,zipfile.ZipFile(signed) as b:need(all(n in b.namelist() and a.read(n)==b.read(n) for n in a.namelist()) and all(n.startswith('META-INF/') for n in set(b.namelist())-set(a.namelist())),'signed payload mismatch')
  need(all(sha(Path(p))==h for p,h in protected.items()),'protected artifact changed')
  h=sha(signed);dst=shelf/('Ralphie_R05_TEST_SIGNED_'+h[:16]+'.apk');out=rr.parent/'R05_sign_receipt.json';need(not out.exists(),'sign receipt already exists')
  with signed.open('rb') as f,dst.open('xb') as g:shutil.copyfileobj(f,g)
  need(sha(dst)==h,'signed shelf hash mismatch');receipt={'status':'RALPHIE_R05_SIGNED_TEST_SHELF_PASS','package':pkg,'version_code':version,'cert_sha256':cert,'unsigned_sha256':digest,'signed_sha256':h,'visible_path':str(dst),'unsigned_receipt_sha256':sha(rr),'install':'NOT_RUN'}
  with out.open('x') as f:json.dump(receipt,f,indent=2)
  print(receipt['status'],'\nAPK:',dst,'\nOpen only this SIGNED file. If offered fresh installation instead of update, STOP. Do not uninstall Ralphie.',flush=True)
if __name__=='__main__':
 try:main()
 except Exception as e:sys.exit('HOLD: '+str(e))
