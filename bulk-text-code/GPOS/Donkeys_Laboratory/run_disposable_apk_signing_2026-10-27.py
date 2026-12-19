#!/usr/bin/env python3
"""GPOS Disposable Teen: real KeyCreator PKCS12 -> Android-like test APK -> JAR/v1 signing proof.
No secrets or .p12 files are retained in delivered artifacts. No Android installation.
"""
import hashlib, json, os, secrets, shutil, struct, subprocess, tempfile, zipfile, pathlib, sys, datetime
ROOT=pathlib.Path(__file__).parent
SOURCE_ZIP=pathlib.Path('/mnt/data/gpos_disposable_teen_keygen/GPOS_KeyGen_LAB04_SourceHandoff_v03_2026-10-24.zip')
PACK='GPOS_Key_Generator_LAB04_SourceHandoff_v03/'
LOG=[]
def sh(cmd,**kw):
  x=subprocess.run(cmd,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,timeout=90,**kw)
  return x.returncode,x.stdout

def sha(data): return hashlib.sha256(data).hexdigest()

def axml():
  """Minimal compiled binary AXML: no components, SDK28, never installed in this test."""
  strings=['android','http://schemas.android.com/apk/res/android','manifest','package','com.gpos.disposableteen.signingprobe','versionCode','versionName','0.0.1-LAB','uses-sdk','minSdkVersion','targetSdkVersion','application','label','Disposable Teen TEST ONLY','hasCode','debuggable']
  ix={s:i for i,s in enumerate(strings)}; NO=0xffffffff
  def u16(n):return struct.pack('<H',n)
  def u32(n):return struct.pack('<I',n)
  def utf8len(n):return bytes([n]) if n<0x80 else bytes([0x80|(n>>8),n&0xff])
  offsets=[];payload=b''
  for s in strings:
    encoded=s.encode('utf-8'); offsets.append(len(payload));payload+=utf8len(len(s))+utf8len(len(encoded))+encoded+b'\x00'
  payload+=bytes((-len(payload))%4)
  pool=struct.pack('<HH',1,28)+u32(28+4*len(strings)+len(payload))+u32(len(strings))+u32(0)+u32(0x100)+u32(28+4*len(strings))+u32(0)+b''.join(u32(o) for o in offsets)+payload
  resources=[0]*len(strings)
  for s,i in {'versionCode':0x0101021b,'versionName':0x0101021c,'minSdkVersion':0x0101020c,'targetSdkVersion':0x01010270,'label':0x01010001,'hasCode':0x0101000c,'debuggable':0x0101000f}.items():resources[ix[s]]=i
  resmap=struct.pack('<HHI',0x180,8,8+len(resources)*4)+b''.join(u32(i) for i in resources)
  def ns(start=True):return struct.pack('<HHIII',0x100 if start else 0x101,16,24,1,NO)+u32(ix['android'])+u32(ix['http://schemas.android.com/apk/res/android'])
  # above: 2+2+4+4+4 =16, then prefix+uri =8
  def attr(namespace,name,kind,data,raw=None):
    return u32(NO if namespace is None else ix[namespace])+u32(ix[name])+u32(NO if raw is None else ix[raw])+struct.pack('<HBBI',8,0,kind,ix[data] if kind==3 else data)
  def start(name,attrs):
    a=b''.join(attrs);size=36+len(a)
    return struct.pack('<HHIII',0x102,16,size,2,NO)+u32(NO)+u32(ix[name])+struct.pack('<HHHHHH',20,20,len(attrs),0,0,0)+a
  def end(name): return struct.pack('<HHIII',0x103,16,24,2,NO)+u32(NO)+u32(ix[name])
  android='http://schemas.android.com/apk/res/android'
  parts=[pool,resmap,ns(True),
   start('manifest',[attr(None,'package',3,'com.gpos.disposableteen.signingprobe',raw='com.gpos.disposableteen.signingprobe'),attr(android,'versionCode',0x10,1),attr(android,'versionName',3,'0.0.1-LAB',raw='0.0.1-LAB')]),
   start('uses-sdk',[attr(android,'minSdkVersion',0x10,28),attr(android,'targetSdkVersion',0x10,28)]),end('uses-sdk'),
   start('application',[attr(android,'label',3,'Disposable Teen TEST ONLY',raw='Disposable Teen TEST ONLY'),attr(android,'hasCode',0x12,0),attr(android,'debuggable',0x12,0)]),end('application'),end('manifest'),ns(False)]
  body=b''.join(parts)
  return struct.pack('<HHI',3,8,8+len(body))+body

with tempfile.TemporaryDirectory(prefix='gpos-teen-signing-') as tmpdir:
  tmp=pathlib.Path(tmpdir)
  with zipfile.ZipFile(SOURCE_ZIP) as z:
    bad=z.testzip(); assert not bad, f'archive CRC failed: {bad}'
    key_bytes=z.read(PACK+'qa/exact_source/KeyCreator.java')
    backup_bytes=z.read(PACK+'qa/exact_source/DonkeyEncryptedBackup.java')
    deps={j:z.read(PACK+'deps/'+j) for j in ('bcprov-1.80.jar','bcpkix-1.80.jar','bcutil-1.80.jar')}
    lines=z.read(PACK+'MANIFEST_SHA256.txt').decode()
    record=next((l for l in lines.splitlines() if 'qa/exact_source/KeyCreator.java' in l),None)
    assert record and sha(key_bytes) in record, 'protected source hash not manifest pinned'
  LOG.append({'check':'Source ZIP CRC and original KeyCreator SHA-256 pin','result':'PASS','hash':sha(key_bytes)})
  src=tmp/'src/com/gpos/keymakerlab';src.mkdir(parents=True)
  (src/'KeyCreator.java').write_bytes(key_bytes)
  (src/'DonkeyEncryptedBackup.java').write_bytes(backup_bytes)
  depsdir=tmp/'deps';depsdir.mkdir()
  for name,b in deps.items(): (depsdir/name).write_bytes(b)
  harness='''package com.gpos.keymakerlab; import java.nio.file.*; import java.util.*;\npublic final class TeenSignOnce {\n public static void main(String[] args)throws Exception {\n  char[] pass=System.getenv("TEEN_TEST_PASS").toCharArray();\n  KeyCreator.Result r=null;\n  try {\n   r=KeyCreator.makeTemporaryKey("Disposable Teen Signing Proof",pass);\n   Files.write(Path.of(args[0]),r.encryptedPkcs12,StandardOpenOption.CREATE_NEW);\n   System.out.println("KEY_ALIAS="+r.alias);\n   System.out.println("CERT_SHA256="+r.certificateSha256);\n  } finally { Arrays.fill(pass,'\\0'); if(r!=null)Arrays.fill(r.encryptedPkcs12,(byte)0); }\n }\n}\n'''
  (src/'TeenSignOnce.java').write_text(harness)
  classes=tmp/'classes'; classes.mkdir()
  cp=os.pathsep.join(str(depsdir/n) for n in deps)
  status,out=sh(['javac','-cp',cp,'-d',str(classes),str(src/'KeyCreator.java'),str(src/'DonkeyEncryptedBackup.java'),str(src/'TeenSignOnce.java')]); assert status==0,out
  LOG.append({'check':'Compile authentic KeyCreator with pinned BouncyCastle 1.80','result':'PASS'})
  secret=secrets.token_urlsafe(30)+'Aa!3'
  env={**os.environ,'TEEN_TEST_PASS':secret}
  key=tmp/'ephemeral-test-signing.p12'
  status,out=sh(['java','-cp',str(classes)+os.pathsep+cp,'com.gpos.keymakerlab.TeenSignOnce',str(key)],env=env)
  assert status==0, out
  vals=dict(line.split('=',1) for line in out.splitlines() if line.startswith(('KEY_ALIAS=','CERT_SHA256=')))
  assert len(vals.get('CERT_SHA256',''))==64 and key.exists(),out
  alias=vals['KEY_ALIAS'];fingerprint=vals['CERT_SHA256']
  LOG.append({'check':'Generate disposable RSA3072 encrypted PKCS12 via original KeyCreator','result':'PASS','alias':alias,'certificate_sha256':fingerprint})
  # Confirm keytool independent PKCS12 parsing
  status,out=sh(['keytool','-list','-v','-storetype','PKCS12','-keystore',str(key),'-storepass:env','TEEN_TEST_PASS'],env=env)
  assert status==0,out
  matching=''.join(out.split()).lower().replace(':','').find(fingerprint.lower())>=0
  assert matching, 'certificate SHA in keytool differs from source-result fingerprint'
  LOG.append({'check':'Independent keytool reads exact same PKCS12 certificate fingerprint','result':'PASS'})
  sample=tmp/'unsigned-probe.apk';signed=tmp/'signed-v1-test.apk';broken=tmp/'tampered-v1-test.apk'
  compiled=axml()
  assert struct.unpack_from('<HHI',compiled,0)==(3,8,len(compiled))
  with zipfile.ZipFile(sample,'w',compression=zipfile.ZIP_DEFLATED,strict_timestamps=False) as z:
    z.writestr('AndroidManifest.xml',compiled)
    z.writestr('assets/TEST_ONLY.txt','GPOS DISPOSABLE TEEN\nNo activities, no launcher, no application code.\nNot intended for installation.\n')
  with zipfile.ZipFile(sample) as z:
    assert z.testzip() is None and z.read('AndroidManifest.xml')[:4]==b'\x03\x00\x08\x00'
    assert z.read('assets/TEST_ONLY.txt').startswith(b'GPOS DISPOSABLE TEEN')
  shutil.copyfile(sample,signed)
  LOG.append({'check':'Construct harmless Android APK structure with binary AXML and no code','result':'PASS','source_apk_sha256':sha(sample.read_bytes())})
  status,out=sh(['jarsigner','-keystore',str(key),'-storetype','PKCS12','-storepass:env','TEEN_TEST_PASS','-keypass:env','TEEN_TEST_PASS','-sigalg','SHA256withRSA','-digestalg','SHA-256',str(signed),alias],env=env)
  assert status==0,out
  LOG.append({'check':'Sign disposable APK ZIP with original KeyCreator private key (JAR / Android v1 scheme)','result':'PASS','signed_sha256':sha(signed.read_bytes())})
  status,out=sh(['jarsigner','-verify','-verbose',str(signed)])
  assert status==0 and 'jar verified' in out.lower(),(status,out[-1500:])
  with zipfile.ZipFile(signed) as z:
    names=z.namelist();assert any(n.upper().endswith('.RSA') for n in names)
    assert any(n.upper().endswith('.SF') for n in names)
    assert z.read('AndroidManifest.xml')==compiled
  LOG.append({'check':'Independent JDK jarsigner verifies the signed APK entries and signature','result':'PASS','verified_scheme':'JAR/v1 only'})
  # Signature certificate matches KeyCreator identity; openssl extracts PKCS7 .RSA cert fingerprint
  with zipfile.ZipFile(signed) as z: signature=next(z.read(n) for n in z.namelist() if n.upper().endswith('.RSA'))
  sigfile=tmp/'cert-chain.rsa';sigfile.write_bytes(signature)
  status,out=sh(['openssl','pkcs7','-inform','DER','-in',str(sigfile),'-print_certs'])
  assert status==0, out
  certpem=out[out.find('-----BEGIN CERTIFICATE-----'):out.find('-----END CERTIFICATE-----')+len('-----END CERTIFICATE-----')]
  assert certpem.startswith('-----BEGIN CERTIFICATE-----')
  certfile=tmp/'certificate.pem';certfile.write_text(certpem+'\n')
  status,out=sh(['openssl','x509','-in',str(certfile),'-noout','-fingerprint','-sha256'])
  assert status==0,out
  got=out.split('=',1)[1].strip().replace(':','').lower()
  assert got==fingerprint,('signed certificate differs from keygen certificate',got,fingerprint)
  LOG.append({'check':'Independent OpenSSL signature certificate SHA-256 equals original KeyCreator output','result':'PASS'})
  # Negative test: change an already-signed content entry without updating META-INF signatures.
  with zipfile.ZipFile(signed) as zin,zipfile.ZipFile(broken,'w') as zout:
    for info in zin.infolist():
      data=zin.read(info.filename)
      if info.filename=='assets/TEST_ONLY.txt':data=data.replace(b'DISPOSABLE',b'BROKENZZZZ')
      zout.writestr(info,data)
  status,out=sh(['jarsigner','-verify','-verbose',str(broken)])
  if status==0:
    raise AssertionError('MODIFIED SIGNED APK WAS NOT REJECTED\n'+out[-500:])
  LOG.append({'check':'Altered signed APK refused by independent JDK signature verifier','result':'PASS','negative_error':out.strip().splitlines()[-1][:200]})
  assert not (ROOT/'ephemeral-test-signing.p12').exists()
  LOG.append({'check':'No signing private key or password exported into evidence folder','result':'PASS'})

receipt={'schema':'gpos.disposable_teen.apk_signing_lab/1','date_local':'2026-10-27 America/Toronto','product':'Existing KeyGen LAB06 / temporary-key engine independent JVM sign test','qualifications':{'jar_v1':'PASS','android_v2_v3':'NOT_TESTED','official_apksigner':'UNAVAILABLE','android_install':'NOT_TESTED','production_signing':'PURPLE_HOLD'},'scope':'No phone activity, no release, no installed app modified, no permanent key; all generated private keys disposed','checks':LOG}
(ROOT/'DISPOSABLE_TEEN_APK_SIGNING_RECEIPT.json').write_text(json.dumps(receipt,indent=2)+'\n')
print('GPOS_TEEN_APK_SIGN_LAB PASS',len(LOG),'checks')
for item in LOG:print(item['result'],item['check'])
print('SIGNER_FINGERPRINT',fingerprint)
print('LIMIT Android APK signature schemes v2/v3 and installation NOT TESTED; only v1 verified')
