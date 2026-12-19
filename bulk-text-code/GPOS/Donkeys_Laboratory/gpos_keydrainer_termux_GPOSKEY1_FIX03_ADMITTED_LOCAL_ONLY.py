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
    port = _gposkey1_pinned_source()
    bc = _GPOSKEY1_SOURCE_ROOT / "deps"
    cls = Path(work) / "classes"
    cls.mkdir(mode=0o700, exist_ok=False)
    sources = [_GPOSKEY1_SOURCE_ROOT / s for s in _GPOSKEY1_KEYGEN_CLASSES]
    run(["javac", "-encoding", "UTF-8", "-cp", str(bc / "*"), "-d", cls, *sources])
    return cls, bc


def _gposkey1_bridge(mode, envelope, alias, pinned_sha, keyfile, backupfile,
                     cls, bc, staged=None):
    cmd = ["java", "-cp", str(cls) + os.pathsep + str(bc / "*"),
           _GPOSKEY1_JAVA, mode, envelope, alias, pinned_sha, keyfile, backupfile]
    if staged is not None:
        cmd.append(staged)
    run(cmd)  # output muted, no secret values in argv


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


def _gposkey1_backups(a, b):
    pa, pb = Path(a).expanduser().resolve(strict=True), Path(b).expanduser().resolve(strict=True)
    check(pa != pb and pa.is_file() and pb.is_file(), "TWO_DISTINCT_RETRIEVED_BACKUPS_REQUIRED")
    check(pa.suffix.lower() == ".gposkey" and pb.suffix.lower() == ".gposkey",
          "EXPECTED_GPOSKEY1_BACKUP_FORMAT")
    check(not Path(a).is_symlink() and not Path(b).is_symlink(), "SYMLINK_BACKUP_REFUSED")
    check(0 < pa.stat().st_size < 1024*1024+128 and 0 < pb.stat().st_size < 1024*1024+128,
          "BACKUP_SIZE_REFUSED")
    return pa, pb


def enroll_gposkey1(package, alias, pinned_sha, a, b):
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
        cls, bc = _gposkey1_compile(work)
        with private_passfile(keypass, work) as keyfile, private_passfile(backpass, work) as backfile:
            _gposkey1_bridge("verify", pa, alias, pin, keyfile, backfile, cls, bc)
            _gposkey1_bridge("verify", pb, alias, pin, keyfile, backfile, cls, bc)
    # Distinct filenames do not prove independent storage. Require Owner attestation.
    check(input("Owner: Retrieved these copies independently from TWO off-phone locations? Type YES-I-ATTEST: ").strip() ==
          "YES-I-ATTEST", "INDEPENDENT_OFFPHONE_CUSTODY_NOT_ATTESTED")
    a_dir = appdir(package)
    a_dir.mkdir(mode=0o700)
    record = {
        "schema": "gpos.keydrainer.gposkey1_owner_custody/1",
        "package": package, "alias": alias, "certificate_sha256": pin,
        "backup_copy_sha256": [sha(pa), sha(pb)],
        "independent_retrieval": "OWNER_ATTESTED_NOT_INDEPENDENTLY_OBSERVED",
        "two_pinned_restores": "JAVA_KEYCREATOR_VERIFIED",
        "key_format": "ORIGINAL_GPOSKEY1_NOT_GPG",
        "made_utc": stamp(),
        "signing": "NOT_EXECUTED", "installation": "OWNER_HOLD",
    }
    receipt = _gposkey1_custody_file(package)
    with receipt.open("x", encoding="utf-8") as f:
        os.fchmod(f.fileno(), 0o600)
        json.dump(record, f, indent=2)
    print("DONKEY: two pinned GPOSKEY1 restores PASS; OWNER ATTESTED external retrieval")
    print("PUBLIC FINGERPRINT:", pin)
    print("SPIKE: Device installation and release remain Owner HOLD")


def sign_gposkey1(package, unsigned_apk, signed_apk, backup_copy):
    _gposkey1_new_package(package)
    custody = _gposkey1_custody_file(package)
    check(custody.is_file() and not custody.is_symlink(), "OWNER_CUSTODY_ENROLLMENT_REQUIRED")
    record = json.loads(custody.read_text(encoding="utf-8"))
    check(record.get("schema") == "gpos.keydrainer.gposkey1_owner_custody/1" and
          record.get("package") == package and
          record.get("two_pinned_restores") == "JAVA_KEYCREATOR_VERIFIED" and
          record.get("independent_retrieval") == "OWNER_ATTESTED_NOT_INDEPENDENTLY_OBSERVED",
          "CUSTODY_RECEIPT_INVALID")
    alias = record.get("alias", "")
    _gposkey1_public_alias(alias)
    pin = _gposkey1_owner_pin(record.get("certificate_sha256", ""))
    check(not (appdir(package) / "release.p12").exists(), "EXISTING_KEYDRAINER_SIGNER_COLLISION")
    encrypted = Path(backup_copy).expanduser().resolve(strict=True)
    check(encrypted.is_file() and not encrypted.is_symlink() and
          sha(encrypted) in record.get("backup_copy_sha256", []),
          "BACKUP_NOT_IN_APPROVED_CUSTODY_RECEIPT")
    tool("zipalign"); tool("apksigner"); tool("keytool")
    aapt = shutil.which("aapt") or shutil.which("aapt2")
    check(aapt is not None, "AAPT_OR_AAPT2_MISSING")
    apk = Path(unsigned_apk).expanduser().resolve(strict=True)
    output = Path(signed_apk).expanduser().absolute()
    check(apk.is_file() and apk.suffix.lower() == ".apk" and
          output.suffix.lower() == ".apk" and not output.exists() and output != apk,
          "UNSIGNED_INPUT_OR_NEW_OUTPUT_REQUIRED")
    res = subprocess.run([str(aapt), "dump", "badging", str(apk)],
                         text=True, capture_output=True, check=True)
    package_match = re.search(r"package:\s+name='([^']+)'\s+versionCode='(\d+)'", res.stdout)
    check(package_match and package_match.group(1) == package and
          int(package_match.group(2)) > 0, "PACKAGE_ID_OR_VERSION_REFUSED")
    # Do NOT sign over an APK that already carries an existing signing identity.
    already_signed = subprocess.run(["apksigner", "verify", "--min-sdk-version", "28", str(apk)],
                                    stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    check(already_signed.returncode != 0, "ALREADY_SIGNED_APK_REFUSED")
    check(input("Owner signing gate: sign ONE NEW, isolated KeyGen APK (no install)? Type SIGN-ONE: ").strip() ==
          "SIGN-ONE", "SIGNING_OWNER_APPROVAL_HOLD")
    keypass = ask("KeyGen signing-key password")
    backpass = ask("GPOSKEY1 encrypted-backup password")
    check(keypass != backpass, "INDEPENDENT_PASSWORDS_REQUIRED")
    with tempfile.TemporaryDirectory(prefix=".gposkey1-sign-", dir=str(ROOT)) as work:
        work = Path(work)
        cls, bc = _gposkey1_compile(work)
        with private_passfile(keypass, work) as keyfile, private_passfile(backpass, work) as backfile:
            protected_p12 = work / "transient-password-protected.p12"
            _gposkey1_bridge("stage", encrypted, alias, pin, keyfile, backfile, cls, bc, protected_p12)
            check(protected_p12.is_file() and not protected_p12.is_symlink() and
                  fingerprint(protected_p12, alias, keyfile, work) == pin,
                  "RESTORED_SIGNER_IDENTITY_REFUSED")
            aligned = work / "aligned.apk"
            run(["zipalign", "-f", "-p", "4", apk, aligned])
            signed_tmp = work / "signed.apk"
            run(["apksigner", "sign", "--ks", protected_p12,
                 "--ks-type", "PKCS12", "--ks-key-alias", alias,
                 "--ks-pass", "file:" + str(keyfile),
                 "--v1-signing-enabled", "true", "--v2-signing-enabled", "true",
                 "--in", aligned, "--out", signed_tmp])
            verified = subprocess.run(["apksigner", "verify", "-v", "--print-certs",
                                       "--min-sdk-version", "28", "--max-sdk-version", "28",
                                       str(signed_tmp)], capture_output=True, text=True, check=True)
            signer = re.search(r"Signer #1 certificate SHA-256 digest:\s*([a-fA-F0-9]{64})", verified.stdout)
            check(signer and signer.group(1).lower() == pin and
                  re.search(r"Verified using v2 scheme[^\n]*:\s*true", verified.stdout, re.I),
                  "ANDROID9_V2_SIGNATURE_OR_PIN_REFUSED")
            # Create-only output; cannot overwrite last-known-good or another APK.
            try:
                with os.fdopen(os.open(output, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600), "wb") as target:
                    with signed_tmp.open("rb") as source:
                        shutil.copyfileobj(source, target)
                check(sha(output) == sha(signed_tmp), "SIGNED_OUTPUT_COPY_HASH_MISMATCH")
            except BaseException:
                output.unlink(missing_ok=True)
                raise
    print("HOMER: GPOSKEY1-restored same-signer Android9 APK signature VERIFIED")
    print("PUBLIC CERTIFICATE:", pin)
    print("NEW APK:", output)
    print("SPIKE: NOT INSTALLED; SELF-UPGRADE AND PRODUCTION RELEASE STILL HOLD")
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
    for field in ("application_id","unsigned_apk","signed_apk","approved_backup_copy"):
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
                args.signed_apk,args.approved_backup_copy)
    except (Hold,subprocess.CalledProcessError,OSError,ValueError,KeyError,EOFError,KeyboardInterrupt) as e:
        # Do not expose tool stderr (may contain paths/credential details).
        print("GPOS SPIKE HOLD:",str(e) if isinstance(e,Hold) else type(e).__name__,file=sys.stderr)
        sys.exit(41)

if __name__=="__main__":main()
