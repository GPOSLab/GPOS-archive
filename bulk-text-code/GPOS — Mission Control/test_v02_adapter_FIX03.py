"""LOCAL synthetic contract tests only; no native Android/cloud/phone execution."""
import importlib.util, zipfile, io, json, base64, pathlib, tempfile, subprocess, hashlib
spec=importlib.util.spec_from_file_location('ad','/mnt/data/gpos_v02_pipe_adapter_FIX03.py')
ad=importlib.util.module_from_spec(spec);spec.loader.exec_module(ad)
checks=[]
def check(name,yes):
    assert yes, name
    checks.append(name)

# Synthetic package, not approved source. strict=False ONLY in controlled local tests.
bio=io.BytesIO()
with zipfile.ZipFile(bio,'w') as f:
    sample=b'class Dummy {}'
    f.writestr('FROGGY_V02_SOURCE_RECEIPT.json',json.dumps({'package':'com.gpos.mediaplayer.cdu','candidate_version_code':2,'file_manifest':{'src/Dummy.java':{'size':len(sample),'sha256':hashlib.sha256(sample).hexdigest()}}}))
    f.writestr('source/CDUMediaPlayerTEST/src/Dummy.java',sample)
zipdata=bio.getvalue()
old='''#!/data/data/com.termux/files/usr/bin/bash
# Exact v0.2 source embedded below as a hash-pinned input; NO separate ZIP download.
[ "$#" -eq 0 ] || hold 'no arguments expected: source already hash-pinned inside script'
for f in :; do
  hold 'SDK35 prior jar corrupt; no silent alternate'
done
# Decode the exact exported Library ZIP, verify its fingerprint and ALL source member hashes.
SOURCE_ZIP="$WORK/source-froggy-v02.zip"
python3 - "$0" "$SOURCE_ZIP" <<'GPOS_FROGGY_EMBEDDED_ADMISSION' || hold 'source missing'
print('old python')
GPOS_FROGGY_EMBEDDED_ADMISSION
python3 - "$SOURCE_ZIP" "$WORK/project" <<'GPOS_FROGGY_EXTRACT'
print('preserve extracted source receipt admission')
GPOS_FROGGY_EXTRACT
# T2-A05: qualify a read-only original VLC AAR or obtain exactly 3.7.6 into PRIVATE scratch.
if [ -z "$AAR" ]; then
  echo 'would run urllib.request'
fi
[ -f "$AAR" ] && [ -s "$AAR" ] && [ ! -L "$AAR" ] || hold 'pinned libVLC AAR not available'
# If the official SDK35 JAR contains platform resources it can be passed directly to
if [ -z "$API" ]; then
  echo 'would fetch from dl.google.com/android'
fi
[ -f "$API" ] && [ -s "$API" ] && [ ! -L "$API" ] || hold 'qualified official Android35 compilation jar not present'
for parent in "$HOME/GPOS" "$HOME/storage" "$HOME/storage/shared" "$VISIBLE" "$VISIBLE/APKs" "$VISIBLE/APKs/TEST" "$VISIBLE/APKs/TEST/CDUMediaPlayer" "$VISIBLE/Downloads";do
    :
done
[ -f "$TEST_KEY" ] || hold 'original signer gone'
printf 'VERSION_CODE=2\nINSTALL=NOT_RUN\n'
'''
raw=old.encode('ascii')+ad.START+base64.encodebytes(zipdata)+ad.END
text,z=ad.split_one_step(raw,strict=False)
check('Synthetic source split and ZIP decode', z==zipdata)
try: ad.split_one_step(raw,strict=True)
except ValueError as e: check('Strict pin rejects any nonapproved recipe', 'SOURCE_SHA' in str(e))
else: raise AssertionError('incorrect strict admission')
s=ad.adapt_bake(text)
check('Original source kept but embedded ZIP replaced by SHA-verified argument',ad.ZIP_SHA in s and 'SOURCE_ZIP="$1"' in s)
check('No public dependency fetching',not any(x in s for x in ('urllib.request','repo.maven.apache.org','dl.google.com/android')))
check('Known v0.1 private cached SDK35 considered', 'CDU_TEST_ONE_BUN_*/sdk35/android.jar' in s)
check('SDK cache CRC and SDK35 resource verification','GPOS_CHECK_PRIOR_SDK35' in s and "'resources.arsc'" in s)
check('Termux canonical shared alias allowed','GPOS_CHECK_TERMUX_SHARED' in s and 'alias.samefile(primary)' in s)
check('Original signer and no-install receipt retained','[ -f "$TEST_KEY" ]' in s and 'INSTALL=NOT_RUN' in s)
with tempfile.TemporaryDirectory(prefix='gpos_fix03_') as temp:
    work=pathlib.Path(temp); b=work/'sim_bake.sh';b.write_text(s)
    ret=subprocess.run(['bash','-n',str(b)],capture_output=True,text=True)
    check('Generated synthetic native recipe passes bash -n',ret.returncode==0)
    c=ad.client(hashlib.sha256(s.encode('ascii')).hexdigest())
    cp=work/'sim_client.sh';cp.write_text(c)
    ret=subprocess.run(['bash','-n',str(cp)],capture_output=True,text=True)
    check('Existing authenticated pipe client passes bash -n',ret.returncode==0)
    check('Client fetches only /v02/bundle and /v02/bake.sh with SHA pins',all(x in c for x in ('/v02/',ad.ZIP_SHA,'sha256sum -c --status','x-gpos-hands-device','x-gpos-hands-key')))
    check('Correct separation of prior v0.1 and new v0.2 routes',all(x in ad.additive_route_patch() for x in ('/v02/bundle','/v02/bake.sh','/v02/client.sh','existing v0.1')))
    # Exact current approved payload unavailable, so strict build MUST HOLD.
    p=work/'simulated.sh';p.write_bytes(raw)
    try:ad.build(p,work/'production_attempt')
    except ValueError as e:check('Production path refuses fake source', 'SOURCE_SHA' in str(e))
    else: raise AssertionError('production path accepted fake source')
    check('Failed approved source leaves no staged output', not (work/'production_attempt').exists())
    # In test mode only, exercise complete *synthetic* staging and no-overwrite.
    receipt=ad.build(p,work/'simulation',strict=False)
    check('Synthetic generated receipt explicitly marks NOT DEPLOYED',receipt['deployment']=='NOT_RUN_SAFETY_HOLD')
    check('Synthetic client TS source module and auth patch staged only',all((work/'simulation'/x).exists() for x in ('v02_bundle.zip','v02_bake.sh','v02_client.sh','v02_pipe_module.ts','v02_additive_routes_review.txt')))
    try:ad.build(p,work/'simulation',strict=False)
    except FileExistsError:check('No overwrite of previously staged recipes',True)
    else:raise AssertionError('allowed overwrite')
    check('Existing staged receipt intact after rejected overwrite',(work/'simulation'/'v02_prepared_receipt.json').exists())

# Security/integrity negative cases: real ZIP data gets checked against its own receipt.
def make_zip(entries, manifest=None):
    file_body=b'class Dummy {}'
    expected={'src/Dummy.java': {'size':len(file_body),'sha256':hashlib.sha256(file_body).hexdigest()}}
    if manifest is not None:expected=manifest
    mem=io.BytesIO()
    with zipfile.ZipFile(mem,'w') as z:
        z.writestr('FROGGY_V02_SOURCE_RECEIPT.json',json.dumps({'package':'com.gpos.mediaplayer.cdu','candidate_version_code':2,'file_manifest':expected}))
        for k,v in entries:z.writestr(k,v)
    return mem.getvalue()
def candidate(z):return old.encode('ascii')+ad.START+base64.encodebytes(z)+ad.END
def reject(label,z,message):
    try:ad.split_one_step(candidate(z),strict=False)
    except ValueError as ex:check(label,message in str(ex))
    else:raise AssertionError(label+' failed to reject')
base='source/CDUMediaPlayerTEST/src/Dummy.java'
reject('Changed source data rejected despite valid ZIP CRC',make_zip([(base,b'class TAMPER {}')]),'file sizes or hashes')
reject('Missing source member rejected',make_zip([]),'file sizes or hashes')
reject('Duplicate ZIP pathname rejected',make_zip([(base,b'class Dummy {}'),(base,b'class Dummy {}')]),'duplicate paths')
reject('ZIP traversal pathname rejected',make_zip([(base,b'class Dummy {}'),('source/CDUMediaPlayerTEST/../bad.java',b'x')]),'unsafe source ZIP')
reject('Absolute ZIP pathname rejected',make_zip([(base,b'class Dummy {}'),('/tmp/escape',b'x')]),'unsafe source ZIP')
reject('Windows-style ZIP pathname rejected',make_zip([(base,b'class Dummy {}'),('source\\evil.java',b'x')]),'unsafe source ZIP')
check('Local generator retains syntax admission for both scripts','checked=subprocess.run(["bash","-n"]' in pathlib.Path(ad.__file__).read_text() and 'for label,content in' in pathlib.Path(ad.__file__).read_text())
check('SDK scratch receipt says structural and CRC checks, not SHA pin','STRUCTURE_CRC_PASS' in s and 'PINNED_RESOURCE_CRC_PASS' not in s)

print('LOCAL_FIX03_CHECKS_PASS=%d/%d' % (len(checks),len(checks)))
for c in checks:print('PASS '+c)
print('NATIVE_PHONE_BUILD=NOT_RUN')
print('DEPLOY=NOT_RUN')
