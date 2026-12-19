#!/usr/bin/env python3
"""Mock CLI contract tests ONLY; no Android device or actual APK signature is verified."""
import tempfile, pathlib, os, subprocess
script=pathlib.Path(__file__).with_name('GPOS_KeyGen_AUSWEISE_READ_ONLY_Grandma.sh')
pkg='com.gpos.keymakerlab.sharedtrial'
pin='a'*64

def fixture(mode):
    d=tempfile.TemporaryDirectory(prefix='gpos-keygen-ausweise-')
    root=pathlib.Path(d.name)
    tools=root/'bin';tools.mkdir()
    app=root/'base.apk';app.write_bytes(b'synthetic NOT APK')
    def w(name,body):
        p=tools/name;p.write_text('#!/bin/sh\n'+body+'\n');p.chmod(0o700)
    w('pm',f'''if [ "$1" = "path" ] && [ "$2" = "{pkg}" ]; then
 { 'echo "Error: SecurityException"; exit 1' if mode=='path_block' else f'echo "package:{app}"' }
fi''')
    w('aapt',f'''echo "package: name='{ 'com.other.package' if mode=='bad_pkg' else pkg }' versionCode='6' versionName='0.6'"''')
    w('apksigner',f'''{'exit 1' if mode=='bad_signature' else f'printf "%s\\n" "Number of signers: 1" "Signer #1 certificate SHA-256 digest: {pin}"'}''')
    if mode=='missing_aapt':(tools/'aapt').unlink()
    env=os.environ.copy();env['PATH']=str(tools)+':/usr/bin:/bin'
    return d,env

def run(mode):
    d,env=fixture(mode)
    try:
        p=subprocess.run(['bash',str(script)],env=env,capture_output=True,text=True,timeout=5)
        return p.returncode,p.stdout+p.stderr
    finally:d.cleanup()

checks=[
('valid',lambda code,out:code==0 and 'PUBLIC_IDENTITIES_VERIFIED=1' in out and f'CERT_SHA256={pin}' in out and 'OVERALL=READ_ONLY_INVENTORY_COMPLETE' in out),
('bad_signature',lambda code,out:code==22 and 'STATUS=HOLD_SIGNATURE_VERIFICATION_FAILED' in out and 'PUBLIC_IDENTITIES_VERIFIED=0' in out),
('bad_pkg',lambda code,out:code==22 and 'STATUS=HOLD_BADGING_PACKAGE_OR_VERSION_MISMATCH' in out),
('path_block',lambda code,out:code==22 and 'STATUS=HOLD_PM_PATH_INACCESSIBLE' in out),
('missing_aapt',lambda code,out:code==21 and 'OVERALL=HOLD_MISSING_aapt' in out),
]
for mode,predicate in checks:
    code,out=run(mode)
    assert predicate(code,out),(mode,code,out)
    assert 'private' not in out.lower() and 'password=' not in out.lower(),mode
    print('PASS MOCK_'+mode.upper())
print('AUSWEISE_MOCK_CONTRACT_5_OF_5_PASS')
print('ANDROID_DEVICE_NOT_CONNECTED; NO_PHONE_SIGNATURE_VERIFIED')
