#!/usr/bin/env python3
"""GPOS Donkey: real KeyGen GPOSKEY1 -> staged PKCS12 -> JDK signature trial.

NOT Android v2 signing. Synthetic, disposable secrets only. Never packages Owner keys.
The test must not install APKs or touch actual Keydrainer custody receipts.
"""
from __future__ import annotations
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import zipfile
from cryptography import x509
from cryptography.hazmat.primitives.serialization import pkcs7

SELF = Path(__file__).resolve().parent
QUALIFIED = Path('/mnt/data/GPOS_KeyGen_Longevity_Factory_FIX02_2026-10-28')
KEY = 'GPOS-SYNTHETIC-KEY-2026-NOT-SECRET!'
BACKUP = 'GPOS-SYNTHETIC-BACKUP-2026-NOT-SECRET!'
PINNED = {
    'KeyCreator.java': '57ffe870900005d4e63dd65ab7571296b99f667298dcd6a655460c7afbc7a1dd',
    'DonkeyEncryptedBackup.java': '349d877be738aa8a7796a38317ae5884682d3fc8b07fd5cad2f7894685eb7edc',
}

def digest(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()

def run(args, *, env=None, expect=0):
    result = subprocess.run([str(a) for a in args], text=True, capture_output=True, env=env)
    if expect is not None and (result.returncode == 0) != (expect == 0):
        raise RuntimeError(f'Command failed expected status {expect}: {args[0]}: rc={result.returncode}; stdout={result.stdout[-550:]} stderr={result.stderr[-550:]}')
    return result

def main():
    source = QUALIFIED/'recovered_qualified/KeyCreator.java'
    backup = QUALIFIED/'recovered_original/DonkeyEncryptedBackup.java'
    bridge = QUALIFIED/'GposKeygenEncryptedSignerPort.java'
    assert digest(source) == PINNED['KeyCreator.java']
    assert digest(backup) == PINNED['DonkeyEncryptedBackup.java']
    checks = []
    with tempfile.TemporaryDirectory(prefix='gpos-keygen-donkey-synthetic-') as tmp:
        temp=Path(tmp)
        cls=temp/'classes'; cls.mkdir(mode=0o700)
        libs=QUALIFIED/'deps'
        javas=[source,backup,bridge,SELF/'GPOS_GPOSKEY1_JvmBridgeFixture.java']
        run(['javac','-encoding','UTF-8','-cp',str(libs/'*'),'-d',cls,*javas])
        checks.append('original KeyGen classes and FIX02 port compile together')
        env={**os.environ,'GPOS_LAB_KEY_PASSWORD': KEY}
        fx=run(['java','-cp',str(cls)+os.pathsep+str(libs/'*'),'com.gpos.keymakerlab.GPOS_GPOSKEY1_JvmBridgeFixture',temp])
        alias=re.search(r'^PUBLIC_ALIAS=([^\n]+)$',fx.stdout,re.M).group(1)
        pin=re.search(r'^PUBLIC_CERT_SHA256=([a-f0-9]{64})$',fx.stdout,re.M).group(1)
        assert alias=='gpos-keygen-signing-lab'
        assert (temp/'synthetic-gposkey1.gposkey').exists()
        checks.append('original KeyGen made a disposable permanent-format GPOSKEY1 encrypted envelope')
        kpass=temp/'keypass'; bpass=temp/'backpass'; p12=temp/'staged.p12'
        for path, val in [(kpass,KEY),(bpass,BACKUP)]:
            fd=os.open(path,os.O_CREAT|os.O_EXCL|os.O_WRONLY,0o600)
            with os.fdopen(fd,'w') as f: f.write(val+'\n')
        base=['java','-cp',str(cls)+os.pathsep+str(libs/'*'),'com.gpos.keymakerlab.GposKeygenEncryptedSignerPort']
        envelope=temp/'synthetic-gposkey1.gposkey'
        run([*base,'verify',envelope,alias,pin,kpass,bpass])
        assert not p12.exists()
        checks.append('pinned GPOSKEY1 verify succeeds without writing a keyfile')
        run([*base,'stage',envelope,alias,pin,kpass,bpass,p12])
        assert p12.is_file() and (p12.stat().st_mode&0o777)==0o600
        checks.append('recovered private signer staged under 0600 inside disposable private directory')
        # A fresh harmless Java archive tests signing mechanics, NOT an installable APK.
        unsigned=temp/'harmless-unsigned.jar'; signed=temp/'harmless-signed.jar'
        with zipfile.ZipFile(unsigned,'w') as z:
            z.writestr('assets/GPOS_BRIDGE_DISPOSABLE_ONLY.txt','Synthetic GPOSKEY1 signing bridge proof, no Android component.\n')
        sign=run(['jarsigner','-keystore',p12,'-storetype','PKCS12','-storepass:env','GPOS_LAB_KEY_PASSWORD',
             '-keypass:env','GPOS_LAB_KEY_PASSWORD','-sigalg','SHA256withRSA',
             '-digestalg','SHA-256','-signedjar',signed,unsigned,alias],env=env)
        assert signed.is_file()
        checks.append('JDK jarsigner signed a real harmless archive using staged KeyGen private signer')
        verification=run(['jarsigner','-verify','-verbose',signed])
        assert 'jar verified' in verification.stdout.lower()
        checks.append('independent jarsigner verification passes')
        with zipfile.ZipFile(signed) as z:
            blocks=[x for x in z.namelist() if x.upper().startswith('META-INF/') and x.upper().endswith(('.RSA','.DSA','.EC'))]
            assert len(blocks)==1
            certs=pkcs7.load_der_pkcs7_certificates(z.read(blocks[0]))
            assert len(certs)>=1
            actual=certs[0].fingerprint(hashes.SHA256()).hex()
            assert actual==pin, (actual,pin)
        checks.append('actual JAR signature certificate matches original KeyGen pinned SHA-256')
        bad=temp/'tampered.jar'
        with zipfile.ZipFile(signed) as z: contents={n:z.read(n) for n in z.namelist()}
        contents['assets/GPOS_BRIDGE_DISPOSABLE_ONLY.txt']=b'TAMPERED CONTENT\n'
        with zipfile.ZipFile(bad,'w') as z:
            for name,content in contents.items(): z.writestr(name,content)
        failed=run(['jarsigner','-verify',bad],expect=1)
        assert failed.returncode!=0
        checks.append('altered signed archive fails independent signature verification')
        # Independent denial: not a new key and cannot overwrite staged key path.
        denied=run([*base,'stage',envelope,alias,pin,kpass,bpass,p12],expect=1)
        assert denied.returncode!=0
        checks.append('bridge refuses overwrite of an existing staged keyfile')
        print(json.dumps({'verdict':'PASS','checks':len(checks),'public_alias':alias,'public_signer_sha256':pin,
            'signing_scope':'JDK JAR/v1 signature only — NOT Android v2/v3 or installable APK',
            'private_material':'synthetic disposable data deleted with temp directory',
            'check_names':checks},indent=2))
if __name__=='__main__':
    from cryptography.hazmat.primitives import hashes
    main()
