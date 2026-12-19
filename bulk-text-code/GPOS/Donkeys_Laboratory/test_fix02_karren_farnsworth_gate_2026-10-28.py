#!/usr/bin/env python3
"""Separate, source-only challenge for FIX02. Not a human independent jury.
Does not create any key or sign an APK. Requires JAVA/JAVAC previously available.
"""
import hashlib, os, pathlib, tempfile, importlib.util, subprocess, sys
D=pathlib.Path(__file__).resolve().parent
OLD=D.parent/'GPOS_KeyGen_Bakery_Bridge_2026-10-28'
checks=0

def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def check(condition, why):
    global checks
    if not condition:raise AssertionError(why)
    checks+=1
old=OLD/'recovered_original/KeyCreator.java'
new=D/'recovered_qualified/KeyCreator.java'
source=new.read_text()
original=old.read_text()
port=(D/'GposKeygenEncryptedSignerPort.java').read_text()
cli=(D/'gpos_keydrainer_termux_GPOSKEY1_FIX02.py').read_text()
check(sha(old)=='e763e660f562ae743141722281ba257bc960f61341f56b96259aeb0149580b7d','original unchanged')
check(sha(new)=='57ffe870900005d4e63dd65ab7571296b99f667298dcd6a655460c7afbc7a1dd','FIX02 source pinned')
check(source.count('recoverPermanentBackup(')==2, 'recover method not removed')
check('remaining.add(Calendar.YEAR, 25)' not in source, 'legacy 25yr recovery condition removed')
check('makeKey(applicationName, keyPassword, 30, 24' in source,'30yr issuance unchanged')
check('cert.checkValidity();' in source and 'cert.verify(cert.getPublicKey());' in source, 'expiry and cert signature remain')
check('rsaBits < 3072' in source and 'SHA256withRSA' in source, 'RSA minimum and algorithm remain')
check('pinnedCertificateSha256.toLowerCase(Locale.ROOT)' in source and 'pinnedAlias.equalsIgnoreCase(found)' in source, 'identity pin remains')
check('verify.verify(proof)' in source,'private-key proof remains')
check(sha(D/'GposKeygenEncryptedSignerPort.java')=='a31d6b11282526ff7a95c685e83e7f0b61cdc9e95e2fffa68c0f2cc3673e0939','unchanged port')
check('"recovered_qualified/KeyCreator.java"' in cli and '"recovered_original/KeyCreator.java"' not in cli,'only qualified source selected')
check('"recovered_qualified/KeyCreator.java": "57ffe870900005d4e63dd65ab7571296b99f667298dcd6a655460c7afbc7a1dd"' in cli,'qualified source exact pinned')
check('GPOSKEY1_PORT_PIN_MISMATCH' in cli and 'PROTECTED_ORIGINAL_OR_LAB_PACKAGE_REFUSED' in cli, 'source and package protections present')
check('SIGN-ONE' in cli and 'YES-I-ATTEST' in cli, 'Owner signing and backup gates remain')
check('transient-password-protected.p12' in cli and 'TemporaryDirectory(' in cli, 'temp protection still documented; not RAM-only')
check('apksigner' in cli and 'ANDROID9_V2_SIGNATURE_OR_PIN_REFUSED' in cli, 'Android9 signing verification still guarded')

# Run the exact source-candidate pin loader & compiler, no key material touched.
with tempfile.TemporaryDirectory() as private:
    os.environ['GPOS_KEYDRAINER_HOME']=private
    spec=importlib.util.spec_from_file_location('gpos_keydrainer_fix02', D/'gpos_keydrainer_termux_GPOSKEY1_FIX02.py')
    mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
    check(mod._gposkey1_pinned_source().resolve()==(D/'GposKeygenEncryptedSignerPort.java').resolve(), 'runtime exact pin loader passes')
    with tempfile.TemporaryDirectory(dir=private) as work:
        classes, deps=mod._gposkey1_compile(work)
        check((classes/'com/gpos/keymakerlab/KeyCreator.class').is_file(), 'actual scoped javac build uses qualified copy')
        # Wrong/absent inputs must fail closed *before* any key staged, without writing an APK.
        dummy=pathlib.Path(work)/'no-such-envelope.gposkey'
        p1=pathlib.Path(work)/'pwd1';p2=pathlib.Path(work)/'pwd2'
        p1.write_text('TESTONLY-Random-Password-AtLeast24!\n');p2.write_text('TESTONLY-Another-Password-AtLeast24!\n')
        staging=pathlib.Path(work)/'must-not-exist.p12'
        rc=subprocess.run(['java','-cp',str(classes)+os.pathsep+str(deps/'*'),mod._GPOSKEY1_JAVA,'stage',str(dummy),'gpos-key-generator','0'*64,str(p1),str(p2),str(staging)],capture_output=True,text=True)
        check(rc.returncode==41 and 'GPOSKEY1_BRIDGE_HOLD' in rc.stderr and not staging.exists(), 'missing envelope fails without staged key')

print('KARREN_FARNSWORTH_FIX02_SOURCE_PASS',checks,'CHECKS')
