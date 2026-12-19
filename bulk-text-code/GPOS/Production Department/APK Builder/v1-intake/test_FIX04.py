from pathlib import Path
import tempfile, importlib.util, os, subprocess, hashlib, zipfile, struct, json, sys
from unittest.mock import patch
D=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('candidate',D/'gpos_keydrainer_FIX04_SOURCE_ONLY.py'); m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
results=[]
def case(name,fn):
    try: fn(); results.append({'case':name,'result':'PASS'}); print('PASS',name,flush=True)
    except Exception as e: results.append({'case':name,'result':'FAIL','detail':type(e).__name__+': '+str(e)[:120]}); print('FAIL',name,type(e).__name__,flush=True)
def rejects(fn):
    try: fn()
    except (m.Hold,OSError,subprocess.CalledProcessError,zipfile.BadZipFile): return
    raise AssertionError('unexpected acceptance')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
with tempfile.TemporaryDirectory(prefix='gpos-f04-') as tmp:
    t=Path(tmp); m.ROOT=t/'vault'; m.ROOT.mkdir(mode=0o700); (m.ROOT/'apps').mkdir(mode=0o700)
    work=t/'java';work.mkdir(mode=0o700)
    extra=D/'deps'/'unapproved-fixture.jar';assert not extra.exists()
    try:
        extra.write_bytes(b'not an admitted jar');cls,bc=m._gposkey1_compile(work)
        exact=len(bc)==3 and not (work/'pinned-stock/deps'/extra.name).exists()
    finally:extra.unlink()
    cp=os.pathsep.join(map(str,(cls,*bc)))
    j=work/'Fixture.java';j.write_text('''package com.gpos.keymakerlab;
import java.nio.file.*;
public class Fixture {public static void main(String[] args)throws Exception{
char[] k="synthetic-DO-NOT-USE-key-123456789".toCharArray(),b="synthetic-DO-NOT-USE-backup-123456789".toCharArray();
KeyCreator.PermanentBackup p=KeyCreator.makePermanentEncryptedBackup("Donkey test only",k,b);
Files.write(Path.of(args[0]),p.encryptedGposKey1);System.out.println(p.alias);System.out.println(p.certificateSha256);
java.util.Arrays.fill(k,'\\0');java.util.Arrays.fill(b,'\\0');java.util.Arrays.fill(p.encryptedGposKey1,(byte)0);
}}''')
    subprocess.run(['javac','-cp',cp,'-d',str(cls),str(j)],check=True,capture_output=True)
    env=work/'fixture.gposkey';a,pin=subprocess.check_output(['java','-cp',cp,'com.gpos.keymakerlab.Fixture',str(env)],text=True).splitlines()
    def pw(n,v):p=work/n;p.write_text(v+'\n');p.chmod(0o600);return p
    k=pw('key.pass','synthetic-DO-NOT-USE-key-123456789');b=pw('backup.pass','synthetic-DO-NOT-USE-backup-123456789');wrong=pw('wrong.pass','synthetic-WRONG-PASSWORD-123456789')
    def bridge(kf=k,bf=b,fp=pin,e=env,stage=None):return m._gposkey1_bridge('stage' if stage else 'verify',e,a,fp,kf,bf,cls,bc,stage)
    def good():
        bridge();p=work/'test.p12';bridge(stage=p);assert m.fingerprint(p,a,k,work)==pin and p.stat().st_mode&0o777==0o600;p.unlink()
    case('01 real Java synthetic restore and pin',good)
    case('02 wrong key password',lambda:rejects(lambda:bridge(kf=wrong)))
    case('03 wrong backup password',lambda:rejects(lambda:bridge(bf=wrong)))
    case('04 wrong cert pin',lambda:rejects(lambda:bridge(fp='0'*64)))
    case('05 package restriction',lambda:[rejects(lambda:m._gposkey1_new_package(p)) for p in ('com.example.other','com.gpos.keymakerlab.trial')])
    def tamper():
        p=work/'tampered.gposkey';z=bytearray(env.read_bytes());z[-1]^=1;p.write_bytes(z);rejects(lambda:bridge(e=p))
    case('06 encrypted backup tamper',tamper)
    case('07 missing custody',lambda:rejects(lambda:m.sign_gposkey1('com.gpos.keymakerlab.fixture','missing.apk','out.apk','missing.gposkey','0'*64)))
    def zfixture(p,signed=False):
        with zipfile.ZipFile(p,'w') as z:
            z.writestr('AndroidManifest.xml',b'fixture not actual manifest');z.writestr('classes.dex',b'fixture')
            if signed:z.writestr('META-INF/TEST.RSA',b'broken signature')
    def damaged():
        p=t/'clean.apk';zfixture(p);assert m._f04_unsigned_profile(p)
        q=t/'v1.apk';zfixture(q,True);rejects(lambda:m._f04_unsigned_profile(q))
        raw=p.read_bytes();e=bytearray(raw[-22:]);off=struct.unpack_from('<I',e,16)[0];gap=b'broken-signing-block';struct.pack_into('<I',e,16,off+len(gap));q=t/'gap.apk';q.write_bytes(raw[:off]+gap+raw[off:-22]+e);rejects(lambda:m._f04_unsigned_profile(q))
        q=t/'badcrc.apk';mut=bytearray(raw);mut[49]^=1;q.write_bytes(mut);rejects(lambda:m._f04_unsigned_profile(q))
    case('08 synthetic ZIP clean vs damaged signature/gap/CRC',damaged)
    def deps():
        assert exact and all(sha(p)==m._GPOSKEY1_PINS['deps/'+p.name] for p in bc)
        p=t/'bad.jar';p.write_bytes(b'wrong');rejects(lambda:m._f04_snapshot(p,t/'badcopy.jar','0'*64))
    case('09 extra jar excluded and wrong pin rejected',deps)
    def symlinks():
        p=t/'actual';p.mkdir();f=p/'a.gposkey';f.write_bytes(b'x');link=t/'alias';link.symlink_to(p,target_is_directory=True);rejects(lambda:m._f04_path(link/'a.gposkey'));q=t/'sym.gposkey';q.symlink_to(f);rejects(lambda:m._f04_path(q));q.unlink();os.link(f,q);rejects(lambda:m._gposkey1_backups(f,q))
    case('10 symlink ancestor/final and same-inode backups',symlinks)
    src=t/'verified';src.write_bytes(b'example verified output');out=t/'existing.apk';out.write_bytes(b'original')
    def collision():rejects(lambda:m._f04_publish(src,out,sha(src)));assert out.read_bytes()==b'original'
    case('11 existing output preserved',collision)
    def enter_lock():
        with m._f04_lock():pass
    def concurrent():
        with m._f04_lock():rejects(enter_lock)
        target=t/'race.apk';real=os.link
        def competing(a,b,**kw):Path(b).write_bytes(b'other job');return real(a,b,**kw)
        with patch.object(m.os,'link',side_effect=competing):rejects(lambda:m._f04_publish(src,target,sha(src)))
        assert target.read_bytes()==b'other job'
    case('12 second lock and injected competing output race',concurrent)
    def interrupt():
        p=t/'interrupted.apk'
        def stop(a,b):b.write(b'partial');raise KeyboardInterrupt()
        try:
            with patch.object(m.shutil,'copyfileobj',side_effect=stop):m._f04_publish(src,p,sha(src))
        except KeyboardInterrupt:pass
        else:raise AssertionError('interrupt not propagated')
        assert not p.exists() and not list(t.glob('.gpos-publish-*'));m._f04_publish(src,p,sha(src));assert sha(p)==sha(src)
    case('13 injected interruption / atomic publish',interrupt)
    fixed='f01dc98593c40f5c153476f4ea2e29ca80bf5f5f426b65360c825d5202561e60'
    report='Verifies\nVerified using v3 scheme (APK Signature Scheme v3): true\nNumber of signers: 1\nV3.0 Signer: certificate SHA-256 digest: '+fixed+'\n'
    variants=[(report,True),(report.replace('V3.0 Signer:','Signer #1'),True),(report+'V2 Signer: certificate SHA-256 digest: '+fixed+'\n',True),(report.replace(fixed,'0'*64),False),(report.replace('signers: 1','signers: 2'),False),(report+report.splitlines()[-1]+'\n',False),(report.replace('V3.0','V9'),False),(report.replace('Verifies','DOES NOT VERIFY'),False),(report.replace(': true',': false'),False),(report+'Signer #2 certificate SHA-256 digest: '+fixed+'\n',False),(report+'Signer #1 certificate SHA-256 digest: '+fixed+'\n',False)]
    parser=[]
    for r,expect in variants:
        try:m._f04_cert_report(r,fixed);actual=True
        except m.Hold:actual=False
        parser.append(actual==expect)
    print('REPORT FIXTURES',sum(parser),'/',len(parser),flush=True)
    cli=subprocess.run([sys.executable,str(D/'gpos_keydrainer_FIX04_SOURCE_ONLY.py'),'inspect','com.gpos.keymakerlab.fixture'],capture_output=True,text=True,env={**os.environ,'GPOS_KEYDRAINER_HOME':str(t/'never-init')})
    cli_ok=cli.returncode!=0 and 'CLI NOT ADMITTED' in cli.stderr and not (t/'never-init').exists()
receipt={'scope':'local disposable Java crypto and Python component fixtures; no Android signing/phone execution or production custody','candidate_sha256':sha(D/'gpos_keydrainer_FIX04_SOURCE_ONLY.py'),'cases':results,'report_parser_pass':sum(parser),'report_parser_total':len(parser),'cli_disabled':cli_ok,'test_workspace_removed':not t.exists(),'android_signing':'NOT_RUN','production':'HOLD'}
(D/'FIX04_local_receipt.json').write_text(json.dumps(receipt,indent=2)+'\n');print('TOTAL',sum(x['result']=='PASS' for x in results),'/',len(results),flush=True)
assert all(x['result']=='PASS' for x in results) and all(parser) and cli_ok
