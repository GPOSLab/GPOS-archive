#!/usr/bin/env python3
"""GPOS Keydrainer -- Owner-local, per-app Android signing identities.

Pocket Bakery signing adapter. This does NOT replace the existing GPOSKEY1
Android Key Maker product or bypass an already-installed app's signer.
No cloud secrets, no ADB operations, no automatic installations.
"""
import argparse
import getpass
import hashlib
import json
import os
from pathlib import Path
import re
import secrets
import shutil
import ssl
import subprocess
import sys
import tempfile
from contextlib import contextmanager
from datetime import datetime, timezone

ROOT = Path(os.environ.get("GPOS_KEYDRAINER_HOME", str(Path.home()/".gpos-keydrainer"))).expanduser()
APP_PATTERN = re.compile(r"^[a-z][a-z0-9_]*(?:\.[a-z][a-z0-9_]*){2,}$")

class Hold(Exception): pass

def stamp(): return datetime.now(timezone.utc).isoformat(timespec="seconds")
def check(cond, why):
    if not cond: raise Hold(why)
def tool(name):
    check(shutil.which(name), f"Missing {name}. Termux: pkg install openjdk-21 gnupg (and apksigner zipalign for signing).")
def run(args, **kwargs):
    subprocess.run([str(x) for x in args], check=True,
                   stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, **kwargs)
def init_root():
    ROOT.mkdir(mode=0o700, parents=True, exist_ok=True)
    check(not ROOT.is_symlink(), "Private vault must not be a symlink.")
    ROOT.chmod(0o700)
    (ROOT/"apps").mkdir(mode=0o700, exist_ok=True)

def appdir(package):
    check(bool(APP_PATTERN.fullmatch(package)), "Package must resemble com.gpos.myapp (lowercase).")
    return ROOT/"apps"/package

def ask(prompt, confirm=False):
    s=getpass.getpass(prompt+": ")
    check(len(s)>=24 and "\n" not in s and "\r" not in s, "Use 24+ characters, no newlines.")
    if confirm: check(s==getpass.getpass("Confirm "+prompt.lower()+": "), "Passwords do not match.")
    return s

@contextmanager
def private_passfile(pw, work):
    path = Path(work)/(".password-"+secrets.token_hex(8))
    check(not path.exists(), "Password file already exists.")
    with path.open("x", encoding="utf-8") as f:
        os.fchmod(f.fileno(),0o600)
        f.write(pw+"\n")
    try: yield path
    finally: path.unlink(missing_ok=True)

def certificate_bytes(ks,alias,passfile,work):
    cert=Path(work)/"certificate.pem"
    run(["keytool","-exportcert","-rfc","-alias",alias,
         "-keystore",ks,"-storetype","PKCS12","-storepass:file",passfile,
         "-file",cert])
    return ssl.PEM_cert_to_DER_cert(cert.read_text(encoding="utf-8"))

def fingerprint(ks,alias,passfile,work):
    return hashlib.sha256(certificate_bytes(ks,alias,passfile,work)).hexdigest()

def seal(source,dest,passfile):
    run(["gpg","--batch","--no-tty","--pinentry-mode","loopback",
         "--passphrase-file",passfile,"--cipher-algo","AES256",
         "--s2k-mode","3","--s2k-digest-algo","SHA512",
         "--s2k-count","65011712","--symmetric","--output",dest,source])

def unseal(source,dest,passfile):
    run(["gpg","--batch","--no-tty","--pinentry-mode","loopback",
         "--passphrase-file",passfile,"--decrypt","--output",dest,source])

def sha(path):
    h=hashlib.sha256()
    with Path(path).open("rb") as f:
        for b in iter(lambda:f.read(65536),b""): h.update(b)
    return h.hexdigest()

def load(package):
    a=appdir(package)
    check(a.is_dir() and not a.is_symlink(),"Unknown signer. Never invent a replacement for an existing app.")
    meta=json.loads((a/"public-identity.json").read_text())
    check(meta["application_id"]==package and meta["alias"]=="gpos-"+package.replace(".","-"), "Signer identity mismatch.")
    return a,meta

def restore_two(a,meta,keypass,backupass,sources=None):
    sources=[Path(p) for p in (sources or [a/"COPY-A.p12.gpg",a/"COPY-B.p12.gpg"])]
    check(len(sources)==2 and sources[0].resolve()!=sources[1].resolve(), "Two separate backup paths required.")
    tool("gpg"); tool("keytool")
    with tempfile.TemporaryDirectory(dir=str(ROOT)) as tmp:
        with private_passfile(backupass,tmp) as bfile:
            for n,src in enumerate(sources):
                src=Path(src)
                check(src.is_file(), "Backup copy missing.")
                recovered=Path(tmp)/(f"restored-{n}.p12")
                unseal(src,recovered,bfile)
                with private_passfile(keypass,tmp) as kfile:
                    found=fingerprint(recovered,meta["alias"],kfile,tmp)
                check(found==meta["certificate_sha256"], "Recovered signer fingerprint differs: REFUSED.")
                check(sha(recovered)==meta["pkcs12_sha256"],"Recovered signer bytes differ: REFUSED.")
                recovered.unlink()
    return True

def create(package):
    tool("keytool");tool("gpg")
    init_root()
    a=appdir(package)
    check(not a.exists(),"Signer already exists: REFUSED. Existing signers are immutable.")
    alias="gpos-"+package.replace(".","-")
    check(len(alias)<=80, "Package name too long for alias.")
    print("JENNY: Making one RSA-3072, 30-year identity for",package)
    check(input("Owner gate: this app ID must not already have an installed/released signer. Type NEW: ").strip()=="NEW", "Existing-app signing identity must be recovered, not replaced.")
    keypass=ask("Signing key password (24+)",True)
    backpass=ask("DIFFERENT encrypted-backup password (24+)",True)
    check(keypass!=backpass, "Key and backup passwords must differ.")
    with tempfile.TemporaryDirectory(prefix=".new-",dir=str(ROOT)) as tmp:
        tmp=Path(tmp)
        ks=tmp/"release.p12"
        with private_passfile(keypass,tmp) as kfile:
            run(["keytool","-genkeypair","-alias",alias,"-keyalg","RSA",
                 "-keysize","3072","-sigalg","SHA256withRSA",
                 "-validity","10957","-dname",f"CN={alias}, O=GPOS, C=CA",
                 "-storetype","PKCS12","-keystore",ks,
                 "-storepass:file",kfile,"-keypass:file",kfile,"-noprompt"])
            pin=fingerprint(ks,alias,kfile,tmp)
            check(len(pin)==64,"Signer certificate SHA-256 missing.")
        with private_passfile(backpass,tmp) as bfile:
            seal(ks,tmp/"COPY-A.p12.gpg",bfile)
            seal(ks,tmp/"COPY-B.p12.gpg",bfile)
        meta={"application_id":package,"alias":alias,"certificate_sha256":pin,
              "pkcs12_sha256":sha(ks),"created_utc":stamp(),"key_spec":"RSA-3072 SHA256withRSA 10957 days PKCS12",
              "backup_spec":"GnuPG AES256/SHA512 S2K; NOT GPOSKEY1",
              "custody":"HOLD: two independent external locations not attested",
              "version":1}
        (tmp/"public-identity.json").write_text(json.dumps(meta,indent=2)+"\n")
        with private_passfile(keypass,tmp) as kfile,private_passfile(backpass,tmp) as bfile:
            # two independent decrypt/reopens before a key can leave staging
            restore_tmp_two(tmp,meta,kfile,bfile)
        for item in tmp.iterdir():
            if item.is_file():item.chmod(0o600)
        tmp.rename(a)
    print("DONKEY: two encrypted local copy restores PASS")
    print("SPIKE: production release HOLD until independent off-phone custody")
    print("PUBLIC signer SHA-256:",pin)
    print("VAULT:",a)
    print("Copy only the encrypted .gpg files to DIFFERENT off-phone locations. Never copy release.p12 into shared storage.")

def restore_tmp_two(tmp,meta,kfile,bfile):
    for i in ('A','B'):
        restored=tmp/(f"restore-test-{i}.p12")
        unseal(tmp/f"COPY-{i}.p12.gpg",restored,bfile)
        check(fingerprint(restored,meta["alias"],kfile,tmp)==meta["certificate_sha256"],"Backup signer mismatch")
        check(sha(restored)==meta["pkcs12_sha256"],"Backup bytes mismatch")
        restored.unlink()

def inspect(package):
    a,meta=load(package)
    public={k:v for k,v in meta.items() if k!="pkcs12_sha256"}
    if (a/"owner-custody-attestation.json").exists(): public["custody"]="OWNER-ATTESTED: two independent external restores"
    print(json.dumps(public,indent=2))
    print("PRIVATE KEY: retained only in Owner-local Termux vault; not printed")

def verify(package,paths):
    a,meta=load(package)
    k=ask("Signing key password")
    b=ask("Backup password")
    restore_two(a,meta,k,b,paths)
    print("DONKEY PASS: two decryptions, exact container SHA-256 and public certificate identity")
    print("SPIKE: local restores are NOT proof of independent off-phone custody")

def commission(package,paths):
    a,meta=load(package)
    check(not (a/"owner-custody-attestation.json").exists(),"Already commissioned. No silent replacement.")
    check(len(paths)==2, "Provide exactly two independent, off-phone retrieved encrypted copy paths.")
    k=ask("Signing key password")
    b=ask("Backup password")
    restore_two(a,meta,k,b,paths)
    check(input("OWNER GATE: Have these exact two copies been retrieved from TWO independent off-phone locations? Type YES-I-ATTEST: ").strip()=="YES-I-ATTEST", "Owner custody gate remains HOLD.")
    record={"application_id":package,"certificate_sha256":meta["certificate_sha256"],
            "verified_utc":stamp(),"owner_attested_two_offphone_locations":True,
            "copy_sha256":[sha(p) for p in paths],
            "note":"Owner-attested, not independently device-verified by GPOS"}
    target=a/"owner-custody-attestation.json"
    with target.open('x') as out:os.fchmod(out.fileno(),0o600);json.dump(record,out,indent=2)
    print("PURPLE Owner custody gate recorded. No Android installation or signing was attempted.")

def sign(package,apk,outpath):
    a,meta=load(package)
    att=a/"owner-custody-attestation.json"
    check(att.is_file(),"OWNER HOLD: commission two independently retrieved encrypted backups before release signing.")
    record=json.loads(att.read_text())
    check(record.get("certificate_sha256")==meta["certificate_sha256"] and record.get("owner_attested_two_offphone_locations") is True, "Custody receipt mismatch.")
    tool("apksigner");tool("keytool");tool("zipalign");tool("aapt")
    apk=Path(apk).resolve();outpath=Path(outpath).resolve()
    check(apk.is_file() and apk.suffix.lower()==".apk", "Unsigned APK file required.")
    check(not outpath.exists() and outpath!=apk and outpath.suffix.lower()==".apk", "Output must be a NEW distinct .apk file.")
    dump=subprocess.run(["aapt","dump","badging",str(apk)], text=True, capture_output=True,check=True)
    m=re.search(r"package:\s+name='([^']+)'\s+versionCode='(\d+)'",dump.stdout)
    check(m and m.group(1)==package and int(m.group(2))>0, "APK package ID differs from pinned application: REFUSED.")
    k=ask("Signing key password")
    with tempfile.TemporaryDirectory(dir=str(ROOT)) as tmp:
        with private_passfile(k,tmp) as kfile:
            check(fingerprint(a/"release.p12",meta["alias"],kfile,tmp)==meta["certificate_sha256"], "Wrong signer/password.")
            aligned=Path(tmp)/"aligned.apk"
            run(["zipalign","-f","4",apk,aligned])
            candidate=Path(tmp)/"signed.apk"
            run(["apksigner","sign","--ks",a/"release.p12", "--ks-type","PKCS12",
                 "--ks-key-alias",meta["alias"],"--ks-pass","file:"+str(kfile),
                 "--v1-signing-enabled","true","--v2-signing-enabled","true",
                 "--in",aligned,"--out",candidate])
            res=subprocess.run(["apksigner","verify","--print-certs","--min-sdk-version","28",str(candidate)],
                               text=True,capture_output=True,check=True)
            found=re.search(r"Signer #1 certificate SHA-256 digest:\s*([a-fA-F0-9]{64})",res.stdout)
            check(found and found.group(1).lower()==meta["certificate_sha256"],"Signed APK identity mismatch.")
            shutil.copy2(candidate,outpath)
            outpath.chmod(0o600)
    print("HOMER PASS: APK signed and verified with pinned signer:",meta["certificate_sha256"])
    print("OUTPUT:",outpath)
    print("No installation attempted. For in-place updates, package ID must match existing install and versionCode must increase.")

_GPOSKEY1_PORT_SHA256 = "b4552c2372d61b599ee95086da3bb9563c665222c90d1f0619e70e0c76e19b24"
# --- GPOS KeyGen GPOSKEY1 -> existing Keydrainer (SOURCE-ONLY, OWNER-HOLD) ---
# This surgical extension does NOT create a signer. It admits only a real,
# Owner-pinned KeyGen GPOSKEY1 identity after two distinct external retrievals.
# An encrypted PKCS12 is temporarily staged in owner-only Termux storage,
# handed to the original apksigner road and deleted. No auto install/upload.

_GPOSKEY1_SOURCE_ROOT = Path(__file__).resolve().parent
_GPOSKEY1_JAVA = "com.gpos.keymakerlab.GposKeygenEncryptedSignerPort"
_GPOSKEY1_KEYGEN_CLASSES = (
    "recovered_qualified/KeyCreator.java",
    "recovered_original/DonkeyEncryptedBackup.java",
    "GposKeygenEncryptedSignerPort.java",
)
_GPOSKEY1_PINS = {
    "recovered_qualified/KeyCreator.java": "57ffe870900005d4e63dd65ab7571296b99f667298dcd6a655460c7afbc7a1dd",
    "recovered_original/DonkeyEncryptedBackup.java": "349d877be738aa8a7796a38317ae5884682d3fc8b07fd5cad2f7894685eb7edc",
    "deps/bcprov-1.80.jar": "caaf68a5fdf4a8e039b7e2623aa8370038614b14fbcd20ab4835db2f1c7e823d",
    "deps/bcpkix-1.80.jar": "c4cc7873eda3b123859fc8c6aaa4c0afbb25131e2f796dcfc51beadb54d84993",
    "deps/bcutil-1.80.jar": "278f097ff10af9b8f0ae317750fcd831f9a0122f5f1be844d2fd9de972d05c94",
}
_GPOSKEY1_FORBIDDEN_IDS = {
    "com.gpos.keymakerlab", "com.gpos.keymakerlab.trial",
    "com.gpos.keymakerlab.permtrial", "com.gpos.keymakerlab.sharedtrial",
    "com.gpos.keymakerlab.compacttrial", "com.gpos.keymakerlab.uxtrial",
}


# FIX04 source-only: no CLI execution until separately admitted.
import stat, fcntl, struct, zipfile

def _f04_path(value, directory=False, private=False):
    p = Path(value).expanduser().absolute()
    check('..' not in p.parts, 'PATH_TRAVERSAL_REFUSED')
    for part in (*reversed(p.parents), p):
        check(not part.is_symlink(), 'SYMLINK_COMPONENT_REFUSED')
    st = p.stat()
    check(stat.S_ISDIR(st.st_mode) if directory else stat.S_ISREG(st.st_mode), 'PATH_TYPE_REFUSED')
    if private:
        check(st.st_uid == os.getuid() and st.st_mode & 0o077 == 0, 'PRIVATE_PATH_REFUSED')
    return p

@contextmanager
def _f04_lock():
    root = _f04_path(ROOT, directory=True, private=True)
    _f04_path(root/'apps', directory=True, private=True)
    fd = os.open(root, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
    try:
        try: fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError: raise Hold('CONCURRENT_KEYDRainer_JOB_REFUSED')
        yield
    finally: os.close(fd)

def _f04_snapshot(src, dest, pin=None):
    src = _f04_path(src)
    fd = os.open(src, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK)
    with os.fdopen(fd, 'rb') as inp:
        before = os.fstat(inp.fileno())
        check(stat.S_ISREG(before.st_mode), 'SOURCE_TYPE_REFUSED')
        with open(dest, 'xb') as out:
            os.fchmod(out.fileno(), 0o600)
            shutil.copyfileobj(inp, out)
        after = os.fstat(inp.fileno())
        check((before.st_dev,before.st_ino,before.st_size,before.st_mtime_ns,before.st_ctime_ns)==(after.st_dev,after.st_ino,after.st_size,after.st_mtime_ns,after.st_ctime_ns), 'SOURCE_CHANGED_DURING_COPY')
    digest=sha(dest)
    if pin is not None: check(digest == pin, 'SOURCE_PIN_MISMATCH')
    return digest

def _f04_publish(source, output, expected):
    # Atomic create-only publication on a private filesystem. Never unlink output.
    output=Path(output).expanduser().absolute()
    parent=_f04_path(output.parent,directory=True,private=True)
    check(not os.path.lexists(output), 'OUTPUT_EXISTS')
    fd, name=tempfile.mkstemp(prefix='.gpos-publish-',suffix='.partial',dir=parent)
    try:
        with os.fdopen(fd,'wb') as dst, open(source,'rb') as src:
            shutil.copyfileobj(src,dst); dst.flush(); os.fsync(dst.fileno())
        check(sha(name)==expected,'OUTPUT_COPY_HASH_MISMATCH')
        # link is atomic and never replaces a competing pathname.
        os.link(name, output, follow_symlinks=False)
        dfd=os.open(parent,os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW)
        try: os.fsync(dfd)
        finally: os.close(dfd)
    finally: os.unlink(name)

def _f04_unsigned_profile(apk):
    # Deliberately restricted classic ZIP profile: unknown structures HOLD.
    # Manufacturer pin is required separately; a verifier failure is not proof.
    with open(apk,'rb') as f, zipfile.ZipFile(f) as z:
        size=os.fstat(f.fileno()).st_size
        check(size>=22 and not z.comment,'UNKNOWN_ZIP_LAYOUT')
        f.seek(size-22); e=f.read(22)
        magic,disk,cd_disk,n_disk,n,cd_size,cd_off,comment=struct.unpack('<4s4H2IH',e)
        check(magic==b'PK\x05\x06' and disk==cd_disk==comment==0 and n==n_disk==len(z.infolist()) and n<65535 and cd_off+cd_size==size-22 and cd_off==z.start_dir,'UNKNOWN_ZIP_LAYOUT')
        entries=sorted(z.infolist(),key=lambda i:i.header_offset)
        names=[i.filename for i in entries]
        check(len(names)==len(set(names)) and 'AndroidManifest.xml' in names,'APK_MEMBER_PROFILE_REFUSED')
        pos=0
        for i in entries:
            name=i.filename.upper()
            check(not (name.startswith('META-INF/') and re.search(r'(^|/)(SIG-[^/]*|[^/]+\.(SF|RSA|DSA|EC))$',name)), 'JAR_SIGNATURE_PRESENT')
            check(i.header_offset==pos and not i.flag_bits&1 and i.compress_type in (0,8),'UNACCOUNTED_ZIP_BYTES_OR_FLAGS')
            f.seek(pos); h=f.read(30)
            check(len(h)==30 and h[:4]==b'PK\x03\x04','LOCAL_HEADER_REFUSED')
            flags,method=struct.unpack_from('<HH',h,6); crc,cs,us=struct.unpack_from('<III',h,14); nl,xl=struct.unpack_from('<HH',h,26)
            check(flags==i.flag_bits and method==i.compress_type,'LOCAL_HEADER_MISMATCH')
            pos+=30+nl+xl+i.compress_size
            if flags&8:
                f.seek(pos); raw=f.read(16); expected=struct.pack('<III',i.CRC,i.compress_size,i.file_size)
                if raw[:4]==b'PK\x07\x08' and raw[4:16]==expected: pos+=16
                elif raw[:12]==expected: pos+=12
                else: raise Hold('DATA_DESCRIPTOR_REFUSED')
            else: check((crc,cs,us)==(i.CRC,i.compress_size,i.file_size),'LOCAL_SIZE_OR_CRC_MISMATCH')
            check(pos<=cd_off,'ZIP_MEMBER_OVERLAP')
        check(pos==cd_off,'APK_SIGNING_BLOCK_OR_UNKNOWN_GAP')
        check(z.testzip() is None,'ZIP_CRC_REFUSED')
    return True

def _f04_cert_report(report,pin):
    check(re.findall(r'^Number of signers:\s*(\d+)\s*$',report,re.M)==['1'],'SIGNER_COUNT_REFUSED')
    check(re.search(r'^Verifies\s*$',report,re.M),'VERIFICATION_NOT_CONFIRMED')
    hits=[]
    for line in report.splitlines():
        if 'certificate sha-256 digest' not in line.lower(): continue
        m=re.fullmatch(r'\s*(Signer #1|V2 Signer|V3\.0 Signer|V3\.1 Signer|V3\.2 Signer):? certificate SHA-256 digest:\s*([0-9a-fA-F]{64})\s*',line)
        check(m is not None,'CERTIFICATE_REPORT_FORMAT_REFUSED')
        hits.append((m[1],m[2].lower()))
    check(hits and len({a for a,b in hits})==len(hits) and all(b==pin for a,b in hits),'CERTIFICATE_IDENTITY_REFUSED')
    check(len(hits)==1 or all(a!='Signer #1' for a,b in hits),'MIXED_CERTIFICATE_FORMAT_REFUSED')
    check(re.search(r'^Verified using v[23](?:\.1|\.2)? scheme[^\n]*:\s*true\s*$',report,re.M|re.I),'NO_V2_V3_VERIFICATION')
    return pin

def _gposkey1_pinned_source():
    tool("java"); tool("javac")
    for name, digest in _GPOSKEY1_PINS.items():
        item = _GPOSKEY1_SOURCE_ROOT / name
        check(item.is_file() and not item.is_symlink() and sha(item) == digest,
              "PINNED_KEYGEN_SOURCE_OR_DEPENDENCY_HOLD")
    java = _GPOSKEY1_SOURCE_ROOT / "GposKeygenEncryptedSignerPort.java"
    check(java.is_file() and not java.is_symlink(), "MISSING_GPOSKEY1_COMPATIBILITY_PORT")
    # The Java port is staged as a source-only candidate and must remain
    # exactly the code independently reviewed at this checkpoint.
    check(sha(java) == _GPOSKEY1_PORT_SHA256, "GPOSKEY1_PORT_PIN_MISMATCH")
    return java


def _gposkey1_compile(work):
    _gposkey1_pinned_source()
    work=_f04_path(work,directory=True,private=True)
    stock=work/'pinned-stock'; stock.mkdir(mode=0o700)
    pins=dict(_GPOSKEY1_PINS, **{'GposKeygenEncryptedSignerPort.java':_GPOSKEY1_PORT_SHA256})
    for name,pin in pins.items():
        dst=stock/name; dst.parent.mkdir(mode=0o700,parents=True,exist_ok=True)
        _f04_snapshot(_GPOSKEY1_SOURCE_ROOT/name,dst,pin)
    bc=tuple(stock/n for n in sorted(pins) if n.endswith('.jar'))
    cls=work/'classes'; cls.mkdir(mode=0o700)
    sources=[stock/n for n in _GPOSKEY1_KEYGEN_CLASSES]
    run(['javac','-encoding','UTF-8','-cp',os.pathsep.join(map(str,bc)),'-d',cls,*sources])
    return cls,bc


def _gposkey1_bridge(mode, envelope, alias, pinned_sha, keyfile, backupfile, cls, bc, staged=None):
    cmd=['java','-cp',os.pathsep.join(map(str,(cls,*bc))),_GPOSKEY1_JAVA,mode,envelope,alias,pinned_sha,keyfile,backupfile]
    if staged is not None: cmd.append(staged)
    run(cmd)


def _gposkey1_custody_file(package):
    return appdir(package) / "gposkey1-owner-custody.json"


def _gposkey1_public_alias(alias):
    check(bool(re.fullmatch(r"gpos-[a-z0-9-]{2,40}", alias)),
          "PUBLIC_KEYGEN_ALIAS_INVALID")


def _gposkey1_owner_pin(pin):
    check(bool(re.fullmatch(r"[a-fA-F0-9]{64}", pin)),
          "OWNER_CERTIFICATE_PIN_INVALID")
    return pin.lower()


def _gposkey1_new_package(package):
    check(bool(APP_PATTERN.fullmatch(package)), "PACKAGE_ID_INVALID")
    check(package not in _GPOSKEY1_FORBIDDEN_IDS,
          "PROTECTED_ORIGINAL_OR_LAB_PACKAGE_REFUSED")
    check(package.startswith("com.gpos.keymakerlab."),
          "FIRST_PERMANENT_SIGNER_IS_FOR_KEYGEN_ONLY")


def _gposkey1_backups(a,b):
    pa,pb=_f04_path(a),_f04_path(b)
    check(not os.path.samefile(pa,pb),'TWO_DISTINCT_RETRIEVED_BACKUPS_REQUIRED')
    check(all(p.suffix.lower()=='.gposkey' and 0<p.stat().st_size<1024*1024+128 for p in (pa,pb)),'BACKUP_FORMAT_OR_SIZE_REFUSED')
    return pa,pb


def enroll_gposkey1(package, alias, pinned_sha, a, b):
    with _f04_lock(): return _f04_enroll(package,alias,pinned_sha,a,b)

def _f04_enroll(package, alias, pinned_sha, a, b):
    _gposkey1_new_package(package)
    _gposkey1_public_alias(alias)
    pin = _gposkey1_owner_pin(pinned_sha)
    check(not appdir(package).exists(), "SIGNER_ALREADY_REGISTERED_REFUSED")
    pa, pb = _gposkey1_backups(a, b)
    check(input("Owner: This is a NEW KeyGen application ID with no installed signer. Type NEW-STABLE-KEYGEN: ").strip() ==
          "NEW-STABLE-KEYGEN", "STABLE_PACKAGE_OWNER_APPROVAL_HOLD")
    # This is the FIRST PERMANENT KeyGen signing identity, no new keys generated.
    keypass = ask("Existing KeyGen signing-key password")
    backpass = ask("DIFFERENT GPOSKEY1 encrypted-backup password")
    check(keypass != backpass, "INDEPENDENT_PASSWORDS_REQUIRED")
    with tempfile.TemporaryDirectory(prefix=".gposkey1-enroll-", dir=str(ROOT)) as work:
        work=Path(work)
        aa,bb=work/'a.gposkey',work/'b.gposkey'
        pins=[_f04_snapshot(pa,aa),_f04_snapshot(pb,bb)]
        cls, bc = _gposkey1_compile(work)
        with private_passfile(keypass, work) as keyfile, private_passfile(backpass, work) as backfile:
            _gposkey1_bridge("verify", aa, alias, pin, keyfile, backfile, cls, bc)
            _gposkey1_bridge("verify", bb, alias, pin, keyfile, backfile, cls, bc)
        check([sha(pa),sha(pb)]==pins,'BACKUP_CHANGED')
    # Distinct filenames do not prove independent storage. Require Owner attestation.
    check(input("Owner: Retrieved these copies independently from TWO off-phone locations? Type YES-I-ATTEST: ").strip() ==
          "YES-I-ATTEST", "INDEPENDENT_OFFPHONE_CUSTODY_NOT_ATTESTED")
    a_dir = appdir(package)
    a_dir.mkdir(mode=0o700)
    record = {
        "schema": "gpos.keydrainer.gposkey1_owner_custody/1",
        "package": package, "alias": alias, "certificate_sha256": pin,
        "backup_copy_sha256": pins,
        "independent_retrieval": "OWNER_ATTESTED_NOT_INDEPENDENTLY_OBSERVED",
        "two_pinned_restores": "JAVA_KEYCREATOR_VERIFIED",
        "key_format": "ORIGINAL_GPOSKEY1_NOT_GPG",
        "made_utc": stamp(),
        "signing": "NOT_EXECUTED", "installation": "OWNER_HOLD",
    }
    receipt = _gposkey1_custody_file(package)
    with tempfile.TemporaryDirectory(prefix='.custody-',dir=ROOT) as tmp:
        draft=Path(tmp)/'custody.json'; draft.write_text(json.dumps(record,indent=2))
        _f04_publish(draft,receipt,sha(draft))
    print("DONKEY: two pinned GPOSKEY1 restores PASS; OWNER ATTESTED external retrieval")
    print("PUBLIC FINGERPRINT:", pin)
    print("SPIKE: Device installation and release remain Owner HOLD")


def sign_gposkey1(package,unsigned_apk,signed_apk,backup_copy,expected_unsigned_sha256):
    # The new required manufacturing pin must come from an authorized receipt.
    with _f04_lock():
        return _f04_sign(package,unsigned_apk,signed_apk,backup_copy,expected_unsigned_sha256)

def _f04_sign(package,unsigned_apk,signed_apk,backup_copy,expected_unsigned_sha256):
    _gposkey1_new_package(package)
    expected_unsigned_sha256=_gposkey1_owner_pin(expected_unsigned_sha256)
    _f04_path(appdir(package),directory=True,private=True)
    custody=_f04_path(_gposkey1_custody_file(package),private=True)
    record=json.loads(custody.read_text(encoding='utf-8'))
    check(record.get('schema')=='gpos.keydrainer.gposkey1_owner_custody/1' and record.get('package')==package and record.get('two_pinned_restores')=='JAVA_KEYCREATOR_VERIFIED' and record.get('independent_retrieval')=='OWNER_ATTESTED_NOT_INDEPENDENTLY_OBSERVED' and record.get('key_format')=='ORIGINAL_GPOSKEY1_NOT_GPG','CUSTODY_RECEIPT_INVALID')
    alias=record['alias']; _gposkey1_public_alias(alias)
    pin=_gposkey1_owner_pin(record['certificate_sha256'])
    check(not os.path.lexists(appdir(package)/'release.p12'),'EXISTING_KEYDRAINER_SIGNER_COLLISION')
    encrypted=_f04_path(backup_copy); apk=_f04_path(unsigned_apk); output=Path(signed_apk).expanduser().absolute()
    _f04_path(output.parent,directory=True,private=True)
    check(encrypted.suffix.lower()=='.gposkey' and 0<encrypted.stat().st_size<1024*1024+128 and apk.suffix.lower()==output.suffix.lower()=='.apk' and not os.path.lexists(output),'INPUT_OR_OUTPUT_REFUSED')
    for name in ('zipalign','apksigner','keytool','aapt2'): tool(name)
    with tempfile.TemporaryDirectory(prefix='.gposkey1-sign-',dir=ROOT) as work:
        work=Path(work); specimen=work/'unsigned.apk'; envelope=work/'backup.gposkey'
        _f04_snapshot(apk,specimen,expected_unsigned_sha256)
        check(_f04_snapshot(encrypted,envelope) in record.get('backup_copy_sha256',[]),'BACKUP_NOT_IN_APPROVED_CUSTODY_RECEIPT')
        _f04_unsigned_profile(specimen)
        res=subprocess.run(['aapt2','dump','badging',str(specimen)],text=True,capture_output=True,check=True)
        match=re.search(r"package:\s+name='([^']+)'\s+versionCode='(\d+)'",res.stdout)
        check(match and match[1]==package and int(match[2])>0,'PACKAGE_ID_OR_VERSION_REFUSED')
        check(input('Owner signing gate: sign ONE NEW, isolated KeyGen APK (no install)? Type SIGN-ONE: ').strip()=='SIGN-ONE','SIGNING_OWNER_APPROVAL_HOLD')
        keypass=ask('KeyGen signing-key password'); backpass=ask('GPOSKEY1 encrypted-backup password')
        check(keypass!=backpass,'INDEPENDENT_PASSWORDS_REQUIRED')
        cls,bc=_gposkey1_compile(work)
        with private_passfile(keypass,work) as keyfile,private_passfile(backpass,work) as backfile:
            protected_p12=work/'transient-password-protected.p12'
            _gposkey1_bridge('stage',envelope,alias,pin,keyfile,backfile,cls,bc,protected_p12)
            check(fingerprint(protected_p12,alias,keyfile,work)==pin,'RESTORED_SIGNER_IDENTITY_REFUSED')
            aligned=work/'aligned.apk'; signed_tmp=work/'signed.apk'
            run(['zipalign','-f','-p','4',specimen,aligned]); _f04_unsigned_profile(aligned)
            run(['apksigner','sign','--ks',protected_p12,'--ks-type','PKCS12','--ks-key-alias',alias,'--ks-pass','file:'+str(keyfile),'--v1-signing-enabled','true','--v2-signing-enabled','true','--in',aligned,'--out',signed_tmp])
            for api in ('28','29'):
                verified=subprocess.run(['apksigner','verify','-v','--print-certs','--min-sdk-version',api,'--max-sdk-version',api,str(signed_tmp)],capture_output=True,text=True,check=True)
                _f04_cert_report(verified.stdout,pin)
            run(['zipalign','-c','4',signed_tmp])
            check(sha(apk)==expected_unsigned_sha256 and sha(encrypted)==sha(envelope),'ORIGINAL_INPUT_CHANGED')
            _f04_publish(signed_tmp,output,sha(signed_tmp))
    print('GPOSKEY1 pinned signer verified at API28/29; NOT INSTALLED; RELEASE HOLD')

# --- end GPOSKEY1 compatibility extension ---


def main():
    os.umask(0o077)
    p=argparse.ArgumentParser(prog="gpos-keydrainer",description="GPOS Owner-local per-app Android signing authority")
    cmd=p.add_subparsers(dest="cmd",required=True)
    for name in ["create","inspect","verify","commission"]:
        sub=cmd.add_parser(name)
        sub.add_argument("application_id")
        if name in ["verify","commission"]:sub.add_argument("backups",nargs="*")
    s=cmd.add_parser("sign");s.add_argument("application_id");s.add_argument("unsigned_apk");s.add_argument("signed_apk")
    e=cmd.add_parser("enroll-gposkey1")
    for field in ("application_id","public_alias","public_fingerprint","retrieved_backup_a","retrieved_backup_b"):
        e.add_argument(field)
    q=cmd.add_parser("sign-gposkey1")
    for field in ("application_id","unsigned_apk","signed_apk","approved_backup_copy","expected_unsigned_sha256"):
        q.add_argument(field)
    args=p.parse_args()
    init_root()
    try:
        if args.cmd=="create":
            check(not args.application_id.startswith("com.gpos.keymakerlab"),
                  "FIRST_KEYGEN_SIGNER_MUST_BE_CREATED_IN_KEYGEN_NOT_KEYDRAINER")
            create(args.application_id)
        elif args.cmd=="inspect": inspect(args.application_id)
        elif args.cmd=="verify":verify(args.application_id,args.backups or None)
        elif args.cmd=="commission":commission(args.application_id,args.backups)
        elif args.cmd=="sign":sign(args.application_id,args.unsigned_apk,args.signed_apk)
        elif args.cmd=="enroll-gposkey1":enroll_gposkey1(args.application_id,args.public_alias,
                args.public_fingerprint,args.retrieved_backup_a,args.retrieved_backup_b)
        elif args.cmd=="sign-gposkey1":sign_gposkey1(args.application_id,args.unsigned_apk,
                args.signed_apk,args.approved_backup_copy,args.expected_unsigned_sha256)
    except (Hold,subprocess.CalledProcessError,OSError,ValueError,KeyError,EOFError,KeyboardInterrupt) as e:
        # Do not expose tool stderr (may contain paths/credential details).
        print("GPOS SPIKE HOLD:",str(e) if isinstance(e,Hold) else type(e).__name__,file=sys.stderr)
        sys.exit(41)

if __name__=="__main__":
    raise SystemExit("SPIKE HOLD: FIX04 SOURCE CANDIDATE; CLI NOT ADMITTED")
