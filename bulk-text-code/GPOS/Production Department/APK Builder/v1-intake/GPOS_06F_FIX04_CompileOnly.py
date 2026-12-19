from pathlib import Path
import hashlib,io,json,os,platform,shutil,subprocess,tempfile,zipfile
H='c9704c87d230f4f7d0361e7b0bbd42cd466a11f283a43b8f0749b1a3cbd45558'
P={
'gpos_keydrainer_FIX04_SOURCE_ONLY.py':'eb7ce3dbd535c194f9ad70b4a94929bc03cab0dd65ec6a42744351938e7c9c47',
'GposKeygenEncryptedSignerPort.java':'b4552c2372d61b599ee95086da3bb9563c665222c90d1f0619e70e0c76e19b24',
'recovered_qualified/KeyCreator.java':'57ffe870900005d4e63dd65ab7571296b99f667298dcd6a655460c7afbc7a1dd',
'recovered_original/DonkeyEncryptedBackup.java':'349d877be738aa8a7796a38317ae5884682d3fc8b07fd5cad2f7894685eb7edc',
'deps/bcprov-1.80.jar':'caaf68a5fdf4a8e039b7e2623aa8370038614b14fbcd20ab4835db2f1c7e823d',
'deps/bcpkix-1.80.jar':'c4cc7873eda3b123859fc8c6aaa4c0afbb25131e2f796dcfc51beadb54d84993',
'deps/bcutil-1.80.jar':'278f097ff10af9b8f0ae317750fcd831f9a0122f5f1be844d2fd9de972d05c94'}
def sha(b):return hashlib.sha256(b).hexdigest()
def need(ok,msg):
    if not ok:raise SystemExit('HOLD '+msg)
os.umask(0o077)
root=Path.home().resolve()/'GPOS/LilBaker'
need(root.is_dir() and root.resolve()==root,'private Bakery path')
need(not list(root.glob('KeyGen06FStock_*')),'prior intake exists; inspect receipt')
need(all(shutil.which(n) for n in ('java','javac')),'Java compiler tools')
blobs=[]
for p in sorted((Path.home()/'storage/downloads').iterdir()):
    if p.is_file() and not p.is_symlink() and p.stat().st_size==7161234:
        b=p.read_bytes()
        if sha(b)==H:blobs.append(b)
need(bool(blobs),'exact stock archive not found')
print('ARCHIVE MATCHES:',len(blobs),flush=True)
with zipfile.ZipFile(io.BytesIO(blobs[0])) as z:
    need(len(z.namelist())==7 and set(z.namelist())==set(P),'archive members')
    members={n:z.read(n) for n in P}
need(all(sha(members[n])==h for n,h in P.items()),'member fingerprint')
print('STOCK PINS 7/7',flush=True)
d=Path(tempfile.mkdtemp(prefix='KeyGen06FStock_',dir=root)); print('LAB='+str(d),flush=True)
r={'stage':'06F-COMPILE-ONLY','result':'HOLD','archive_sha256':H,'stock':P,'not_run':['key access','key creation','signing','installation','release']}
def save():(d/'receipt.json').write_text(json.dumps(r,indent=2)+'\n')
save()
try:
    for n,b in members.items():
        p=d/n;p.parent.mkdir(parents=True,exist_ok=True)
        with p.open('xb') as f:f.write(b)
    p=d/'gpos_keydrainer_FIX04_SOURCE_ONLY.py'
    m={'__name__':'gpos_compile_only','__file__':str(p)}
    exec(compile(p.read_bytes(),str(p),'exec'),m)
    w=d/'compile';w.mkdir(mode=0o700)
    cls,bc=m['_gposkey1_compile'](w)
    classes={str(p.relative_to(cls)):sha(p.read_bytes()) for p in cls.rglob('*.class')}
    need(len(bc)==3 and all(sha(p.read_bytes())==P['deps/'+p.name] for p in bc),'compiler classpath')
    need(len(classes)==6 and 'com/gpos/keymakerlab/GposKeygenEncryptedSignerPort.class' in classes,'compiled class inventory')
    need(all(sha((d/n).read_bytes())==h for n,h in P.items()),'stock changed')
    gp=shutil.which('getprop')
    props={k:subprocess.check_output([gp,k],text=True).strip() for k in ('ro.product.model','ro.build.version.sdk','ro.product.cpu.abi')} if gp else {}
    s9=props=={'ro.product.model':'SM-G960W','ro.build.version.sdk':'29','ro.product.cpu.abi':'arm64-v8a'}
    r.update(result='PASS',classes=classes,device=props,host=platform.machine(),s9=s9,javac=subprocess.check_output(['javac','-version'],text=True,stderr=subprocess.STDOUT).strip());save()
    print('DEVICE:',props if props else platform.machine())
    print('JAVA COMPILE PASS / CLASSES:',len(classes))
    print('STOCK UNCHANGED 7/7 / CLI NOT INVOKED')
    print('GPOS_06F_'+('S9' if s9 else 'LOCAL')+'_COMPILE_STOCK_PASS')
except BaseException as e:
    r.update(result='HOLD',reason=str(e)[:160]);save();print('HOLD:',type(e).__name__,str(e)[:160]);raise SystemExit(1)
