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

def main():
    os.umask(0o077)
    p=argparse.ArgumentParser(prog="gpos-keydrainer",description="GPOS Owner-local per-app Android signing authority")
    cmd=p.add_subparsers(dest="cmd",required=True)
    for name in ["create","inspect","verify","commission"]:
        sub=cmd.add_parser(name)
        sub.add_argument("application_id")
        if name in ["verify","commission"]:sub.add_argument("backups",nargs="*")
    s=cmd.add_parser("sign");s.add_argument("application_id");s.add_argument("unsigned_apk");s.add_argument("signed_apk")
    args=p.parse_args()
    init_root()
    try:
        if args.cmd=="create": create(args.application_id)
        elif args.cmd=="inspect": inspect(args.application_id)
        elif args.cmd=="verify":verify(args.application_id,args.backups or None)
        elif args.cmd=="commission":commission(args.application_id,args.backups)
        elif args.cmd=="sign":sign(args.application_id,args.unsigned_apk,args.signed_apk)
    except (Hold,subprocess.CalledProcessError,OSError,ValueError,KeyError,EOFError,KeyboardInterrupt) as e:
        # Do not expose tool stderr (may contain paths/credential details).
        print("GPOS SPIKE HOLD:",str(e) if isinstance(e,Hold) else type(e).__name__,file=sys.stderr)
        sys.exit(41)

if __name__=="__main__":main()
