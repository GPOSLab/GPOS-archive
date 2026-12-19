from pathlib import Path
import hashlib,json,os,re,secrets,shutil,struct,subprocess,tempfile,zipfile,sys
ROOT=Path.home().resolve()/'GPOS/LilBaker'
ARCHIVE='c9704c87d230f4f7d0361e7b0bbd42cd466a11f283a43b8f0749b1a3cbd45558'
ADAPTER='eb7ce3dbd535c194f9ad70b4a94929bc03cab0dd65ec6a42744351938e7c9c47'
PKG='com.gpos.keymakerlab.synthetic06f'
P={
'gpos_keydrainer_FIX04_SOURCE_ONLY.py':ADAPTER,
'GposKeygenEncryptedSignerPort.java':'b4552c2372d61b599ee95086da3bb9563c665222c90d1f0619e70e0c76e19b24',
'recovered_qualified/KeyCreator.java':'57ffe870900005d4e63dd65ab7571296b99f667298dcd6a655460c7afbc7a1dd',
'recovered_original/DonkeyEncryptedBackup.java':'349d877be738aa8a7796a38317ae5884682d3fc8b07fd5cad2f7894685eb7edc',
'deps/bcprov-1.80.jar':'caaf68a5fdf4a8e039b7e2623aa8370038614b14fbcd20ab4835db2f1c7e823d',
'deps/bcpkix-1.80.jar':'c4cc7873eda3b123859fc8c6aaa4c0afbb25131e2f796dcfc51beadb54d84993',
'deps/bcutil-1.80.jar':'278f097ff10af9b8f0ae317750fcd831f9a0122f5f1be844d2fd9de972d05c94'}
JAVA=r'''package com.gpos.keymakerlab;
import java.nio.file.*;
import java.nio.charset.StandardCharsets;
import java.util.Arrays;
public final class Synthetic06F {
 public static void main(String[] a)throws Exception {
  char[] k=Files.readString(Path.of(a[0]),StandardCharsets.UTF_8).strip().toCharArray();
  char[] b=Files.readString(Path.of(a[1]),StandardCharsets.UTF_8).strip().toCharArray();
  KeyCreator.PermanentBackup p=null;
  try {
   p=KeyCreator.makePermanentEncryptedBackup("GPOS DISPOSABLE 06F ONLY",k,b);
   Files.write(Path.of(a[2]),p.encryptedGposKey1,StandardOpenOption.CREATE_NEW);
   System.out.println(p.alias);System.out.println(p.certificateSha256);
  } finally {Arrays.fill(k,'\0');Arrays.fill(b,'\0');if(p!=null)Arrays.fill(p.encryptedGposKey1,(byte)0);}
 }
}'''
def sha(p):
 with Path(p).open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def need(ok,msg):
 if not ok:raise RuntimeError(msg)
def load(d):
 p=d/'gpos_keydrainer_FIX04_SOURCE_ONLY.py';need(sha(p)==ADAPTER,'adapter pin')
 m={'__name__':'gpos_synthetic_only','__file__':str(p)};exec(compile(p.read_bytes(),str(p),'exec'),m);return m
def invoke(args,good=True):
 q=subprocess.run([str(a) for a in args],capture_output=True,text=True,timeout=240)
 if good:need(q.returncode==0,Path(str(args[0])).name+' exit '+str(q.returncode))
 return q
def reject(fn,exc):
 try:fn()
 except exc:return
 raise RuntimeError('negative control accepted')
def crypto(m,w,cls,bc):
 cp=os.pathsep.join(map(str,(cls,*bc)))
 k=w/'key.pass';b=w/'backup.pass';wrong=w/'wrong.pass';e=w/'synthetic.gposkey';ks=w/'synthetic.p12'
 for p in (k,b,wrong):
  with p.open('x') as f:f.write(secrets.token_hex(32)+'\n')
 j=w/'Synthetic06F.java';j.write_text(JAVA)
 invoke(['javac','-cp',cp,'-d',cls,j]);q=invoke(['java','-cp',cp,'com.gpos.keymakerlab.Synthetic06F',k,b,e])
 a,pin=q.stdout.splitlines();m['_gposkey1_public_alias'](a);pin=m['_gposkey1_owner_pin'](pin)
 bridge=m['_gposkey1_bridge'];bridge('verify',e,a,pin,k,b,cls,bc)
 reject(lambda:bridge('verify',e,a,pin,wrong,b,cls,bc),subprocess.CalledProcessError)
 reject(lambda:bridge('verify',e,a,('1' if pin[0]=='0' else '0')+pin[1:],k,b,cls,bc),subprocess.CalledProcessError)
 bridge('stage',e,a,pin,k,b,cls,bc,ks)
 need(ks.stat().st_mode&0o777==0o600 and m['fingerprint'](ks,a,k,w)==pin,'restored signer mismatch')
 return a,pin,k,ks

def tamper(raw):
 need(raw[-22:-18]==b'PK\x05\x06' and raw[-2:]==b'\x00\x00','EOCD profile')
 return raw[:-2]+b'\x01\x00X'
def main():
 os.umask(0o077)
 need(ROOT.is_dir() and ROOT.resolve()==ROOT,'Bakery path')
 gp=shutil.which('getprop');need(gp,'Android device required')
 device={k:invoke([gp,k]).stdout.strip() for k in ('ro.product.model','ro.build.version.sdk','ro.product.cpu.abi')}
 need(device=={'ro.product.model':'SM-G960W','ro.build.version.sdk':'29','ro.product.cpu.abi':'arm64-v8a'},'S9 identity')
 for t in ('java','javac','keytool','aapt2','apksigner','zipalign'):need(shutil.which(t),t+' missing')
 rows=[]
 for p in ROOT.glob('KeyGen06FStock_*/receipt.json'):
  r=json.loads(p.read_text());
  if r.get('result')=='PASS' and r.get('s9') is True and r.get('device')==device and r.get('archive_sha256')==ARCHIVE:rows.append((p.parent,r))
 need(len(rows)==1,'unique S9 stock receipt');d,r=rows[0]
 need(r.get('stock')==P and all(sha(d/n)==h for n,h in P.items()),'7 stock pins')
 classes=d/'compile/classes';cp0={str(p.relative_to(classes)):sha(p) for p in classes.rglob('*.class')}
 need(len(cp0)==6 and cp0==r['classes'],'prior class pins')
 rr=[json.loads(p.read_text()) for p in ROOT.glob('R8_06D_*/receipt.json')];rr=[x for x in rr if x.get('version')=='06D' and x.get('result')=='PASS'];need(len(rr)==1,'SDK provenance receipt')
 sdk=ROOT/'DoorbellSDK_FIX03_r65g5u84/sdk/platforms/android-35/android.jar';sdkpin=rr[0]['sdk_sha256'];need(sha(sdk)==sdkpin,'SDK pin')
 protected={d/'receipt.json':sha(d/'receipt.json'),sdk:sdkpin,**{d/n:h for n,h in P.items()},**{classes/n:h for n,h in cp0.items()}}
 need(not list(d.glob('Native06F_*')),'prior trial exists; inspect, do not repeat')
 m=load(d);out=Path(tempfile.mkdtemp(prefix='Native06F_',dir=d));print('LAB='+str(out),flush=True)
 rec={'stage':'06F-S9-SYNTHETIC','result':'HOLD','device':device,'archive_sha256':ARCHIVE,'adapter_sha256':ADAPTER,'sdk_sha256':sdkpin,'checks':[],'not_run':['production enrollment','production signing','real backup custody','installation','release','power loss']}
 def save():(out/'receipt.json').write_text(json.dumps(rec,indent=2)+'\n')
 def passed(s):rec['checks'].append(s);save();print(s,flush=True)
 save();tmp=None;stage='private setup'
 try:
  with tempfile.TemporaryDirectory(prefix='.synthetic-',dir=out) as temp:
   tmp=Path(temp);w=tmp/'work';w.mkdir(mode=0o700)
   m['ROOT']=tmp/'isolated-lock';m['ROOT'].mkdir(mode=0o700);(m['ROOT']/'apps').mkdir(mode=0o700)
   stage='manifest-only specimen';m['_gposkey1_new_package'](PKG)
   manifest=w/'AndroidManifest.xml';manifest.write_text('<manifest xmlns:android="http://schemas.android.com/apk/res/android" package="'+PKG+'" android:versionCode="1" android:versionName="0.1"><uses-sdk android:minSdkVersion="28" android:targetSdkVersion="29"/><application android:label="GPOS SYNTHETIC ONLY" android:hasCode="false"/></manifest>')
   unsigned=w/'unsigned.apk';aligned=w/'aligned.apk';signed=w/'signed.apk'
   invoke(['aapt2','link','-I',sdk,'--manifest',manifest,'-o',unsigned]);upin=sha(unsigned);rec['manifest_sha256']=sha(manifest);rec['unsigned_sha256']=upin
   m['_f04_unsigned_profile'](unsigned)
   def package(p):
    q=invoke(['aapt2','dump','badging',p]);need(re.search(r"^package: name='"+re.escape(PKG)+r"' versionCode='1'",q.stdout,re.M),'package identity');return q.stdout
   package(unsigned);passed('UNSIGNED SPECIMEN / PACKAGE PASS')
   stage='alignment';invoke(['zipalign','-f','-p','4',unsigned,aligned]);m['_f04_unsigned_profile'](aligned);invoke(['zipalign','-c','4',aligned]);passed('ALIGNMENT / UNSIGNED PROFILE PASS')
   stage='synthetic bridge';cls,bc=m['_gposkey1_compile'](w);alias,pin,k,ks=crypto(m,w,cls,bc);rec['certificate_sha256']=pin;passed('GPOSKEY1 RESTORE / WRONG PASSWORD / WRONG PIN PASS')
   stage='cooperating lock';lock=m['_f04_lock'];
   with lock():
    def nested():
     with lock():pass
    reject(nested,m['Hold']);passed('SECOND SIGNING LOCK REFUSED')
    stage='native signing';invoke(['apksigner','sign','--ks',ks,'--ks-type','PKCS12','--ks-key-alias',alias,'--ks-pass','file:'+str(k),'--v1-signing-enabled','true','--v2-signing-enabled','true','--in',aligned,'--out',signed])
    def verify(p,api,good=True):return invoke(['apksigner','verify','-v','--print-certs','--min-sdk-version',api,'--max-sdk-version',api,p],good=good)
    for api in ('28','29'):
     stage='certificate API'+api;q=verify(signed,api);(out/('verify-api'+api+'.log')).write_text(q.stdout+q.stderr);m['_f04_cert_report'](q.stdout,pin);reject(lambda:m['_f04_cert_report'](q.stdout,('1' if pin[0]=='0' else '0')+pin[1:]),m['Hold']);passed('API'+api+' SIGNATURE / CERT / WRONG PIN PASS')
    stage='signed specimen';package(signed);invoke(['zipalign','-c','4',signed]);sp=sha(signed);rec['signed_sha256']=sp
    reject(lambda:m['_f04_unsigned_profile'](signed),m['Hold']);passed('SIGNED INPUT REFUSED BY UNSIGNED PROFILE')
    stage='tamper';mut=w/'mutant.apk';mut.write_bytes(tamper(signed.read_bytes()))
    with zipfile.ZipFile(signed) as a,zipfile.ZipFile(mut) as b:need(b.testzip() is None and a.namelist()==b.namelist() and all(a.read(n)==b.read(n) for n in a.namelist()),'mutant ZIP')
    for api in ('28','29'):
     q=verify(mut,api,False);report=q.stdout+q.stderr;(out/('mutant-api'+api+'.log')).write_text(report);need(q.returncode!=0 and re.search(r'digest mismatch|integrity check failed|digest of contents.*(?:did not verify|mismatch)|digest.*(?:expected|actual)',report,re.I),'tamper rejection not established API'+api)
    passed('VALID ZIP TAMPER REJECTED API28/29')
    stage='atomic publication';pub=w/'published.apk';m['_f04_publish'](signed,pub,sp);reject(lambda:m['_f04_publish'](signed,pub,sp),m['Hold']);need(sha(pub)==sp and sha(unsigned)==upin,'publication or input pin');passed('ATOMIC PUBLICATION / COLLISION PASS')
   need(all(sha(p)==h for p,h in protected.items()),'protected stock changed');passed('ORIGINAL STOCK / CLASS / SDK PINS UNCHANGED')
  need(not tmp.exists(),'synthetic workspace retained');rec['synthetic_workspace_removed']=True;rec['result']='PASS';save();print('GPOS_06F_S9_SYNTHETIC_NATIVE_PASS',flush=True)
 except BaseException as exc:
  reason=str(exc)[:160] if isinstance(exc,(RuntimeError,m['Hold'])) else type(exc).__name__
  rec.update(result='HOLD',failed_stage=stage,error_type=type(exc).__name__,reason=reason,synthetic_workspace_removed=tmp is None or not tmp.exists());save();print('HOLD:',stage,reason,flush=True);raise SystemExit(1)
if __name__=='__main__':main()
