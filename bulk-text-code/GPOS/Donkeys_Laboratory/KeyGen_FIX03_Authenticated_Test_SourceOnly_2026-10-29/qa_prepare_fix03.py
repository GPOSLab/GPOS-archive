"""GPOS Donkey source-only payload admission. Not a phone transfer/deployment."""
import ast, base64, gzip, hashlib, json, pathlib, subprocess, sys, tempfile, os
B=pathlib.Path('/mnt/data/GPOS_KeyGen_Grandma_Manual_Test_Card_2026-10-29/sources_readonly/GPOS_KeyGen_Android9_Bottling_ONE_GO_FIX01_2026-10-28.py')
F=pathlib.Path('/mnt/data/GPOS_KeyGen_FIX03_Keydrainer_Source_Intake_CHECKED_2026-10-28/GposKeygenEncryptedSignerPort.java')
O=pathlib.Path('/mnt/data/GPOS_KeyGen_FIX03_S8_Bakery_Admission_2026-10-29')
OLD='a31d6b11282526ff7a95c685e83e7f0b61cdc9e95e2fffa68c0f2cc3673e0939'
NEW='b4552c2372d61b599ee95086da3bb9563c665222c90d1f0619e70e0c76e19b24'
BASE='80d19fd8dd12fedfa7b855905235846369f633f173b67582f6def5b6e1147b71'
sha=lambda b:hashlib.sha256(b).hexdigest()
assert sha(B.read_bytes())==BASE, 'FIX01 protected source SHA mismatch'
assert sha(F.read_bytes())==NEW, 'FIX03 protected Java SHA mismatch'
s=B.read_text()
t=ast.parse(s)
stat=next(x for x in t.body if isinstance(x,ast.Assign) and any(isinstance(y,ast.Name) and y.id=='EMBEDDED' for y in x.targets))
assert stat.lineno==stat.end_lineno, 'EMBEDDED no longer single line'
d=ast.literal_eval(stat.value)
assert set(d)=={'recovered_qualified/KeyCreator.java','recovered_original/DonkeyEncryptedBackup.java','GposKeygenEncryptedSignerPort.java','GPOS_GPOSKEY1_JvmBridgeFixture.java','__native_runner.py'}
extracted={}
for name,entry in d.items():
 data=gzip.decompress(base64.b85decode(entry['body']))
 assert sha(data)==entry['sha256'], 'original embedded pin mismatch: '+name
 extracted[name]=data
assert sha(extracted['GposKeygenEncryptedSignerPort.java'])==OLD
orig_runner=extracted['__native_runner.py']
assert orig_runner.count(OLD.encode())==1
runner=orig_runner.replace(OLD.encode(),NEW.encode())
assert runner.count(b'FIX02 port recovered')==1
runner=runner.replace(b'FIX02 port recovered',b'FIX03 port recovered')
assert runner.count(b'source bridge FIX02')==1
runner=runner.replace(b'source bridge FIX02',b'source bridge FIX03')
for old_phrase,new_phrase in [(b'the FIX02 bridge',b'the FIX03 bridge'),(b'Existing qualified FIX02 source + pinned jars',b'Existing qualified FIX03 source + pinned jars')]:
 assert runner.count(old_phrase)==1
 runner=runner.replace(old_phrase,new_phrase)
ast.parse(runner.decode())
compile(runner.decode(),'<isolated-native-runner>','exec')
assert OLD.encode() not in runner
extracted['__native_runner.py']=runner
extracted['GposKeygenEncryptedSignerPort.java']=F.read_bytes()
for name in ('__native_runner.py','GposKeygenEncryptedSignerPort.java'):
 data=extracted[name]
 d[name]={'sha256':sha(data),'body':base64.b85encode(gzip.compress(data,mtime=0)).decode()}
lines=s.splitlines(keepends=True)
lines[stat.lineno-1]='EMBEDDED = '+repr(d)+'\n'
output=''.join(lines)
assert output.count('EMBEDDED = ')==1
ast.parse(output)
compile(output,'<isolated-S8-FIX03>','exec')
C=O/'GPOS_KeyGen_GPOSKEY1_FIX03_SYNTHETIC_BAKERY_PAYLOAD_STAGED_NOT_DELIVERED.py'
C.write_text(output)
assert sha(C.read_bytes())==sha(output.encode())
# Safest test: run without Android tools, fail closed BEFORE generating a single key/APK.
with tempfile.TemporaryDirectory(prefix='gpos-src-qa-') as q:
 env=os.environ.copy();env['HOME']=q;env['PREFIX']=q+'/fakeprefix'
 p=subprocess.run([sys.executable,str(C)],cwd=q,env=env,capture_output=True,text=True,timeout=20)
 assert p.returncode==41, f'Unexpected fail-closed code {p.returncode}'
 assert '"verdict": "HOLD"' in p.stdout
 assert '"key_created": false' in p.stdout
 assert '"android_signing_performed": false' in p.stdout
 assert not any(pathlib.Path(q).iterdir()), 'Unexpected fixture files written'
# Reparse exact final embedded payload, all five items.
final=ast.parse(C.read_text())
assign=next(x for x in final.body if isinstance(x,ast.Assign) and any(isinstance(y,ast.Name) and y.id=='EMBEDDED' for y in x.targets))
assert ast.literal_eval(assign.value)==d
assert all(sha(gzip.decompress(base64.b85decode(entry['body'])))==entry['sha256'] for entry in d.values())
checks={'original_fix01_integrity':'PASS','hardened_fix03_java_integrity':'PASS','five_embedded_source_hashes':'PASS','no_drift_three_unmodified_embedded_sources':'PASS','native_runner_repin_exactly_once':'PASS','python_ast_and_compile':'PASS','fail_closed_without_android_tools':'PASS','no_key_or_apk_written_in_preflight':'PASS'}
assert all(extracted[name]==gzip.decompress(base64.b85decode(ast.literal_eval(stat.value)[name]['body'])) for name in ('recovered_qualified/KeyCreator.java','recovered_original/DonkeyEncryptedBackup.java','GPOS_GPOSKEY1_JvmBridgeFixture.java'))
receipt={
 'schema':'gpos.keygen.s8_bakery_fix03_synthetic_source_admission/1',
 'date_local':'2026-10-29 America/Toronto',
 'scope':'ISOLATED_SOURCE_ONLY_NOT_DEPLOYED_NOT_FOR_OWNER_DOWNLOAD',
 'original_fix01_sha256':BASE,
 'java_fix03_sha256':NEW,
 'staged_synthetic_fixture_sha256':sha(C.read_bytes()),
 'staged_synthetic_fixture_size_bytes':C.stat().st_size,
 'embedded_source_hashes':{n:v['sha256'] for n,v in d.items()},
 'checks':checks,
 'real_gposkey1_android9_apksigner':'NOT_RUN_NO_ANDROID_SDK',
 'live_supabase_v9_mutation':False,'owner_phone_action':False,'real_signing_key_created':False,
 'owner_gate':'PURPLE: any live endpoint extension or phone test beyond Owner-approved scope',
 'next':'Prepare/add authenticated optional endpoint within existing KeyGen Bakery ONLY after separate approval; do not disturb v9 /bundle, client.py, LAB06 or source pins. The endpoint is not yet live.'
}
R=O/'GPOS_KeyGen_FIX03_S8_Bakery_Source_Admission_Receipt_2026-10-29.json'
R.write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps({'candidate_sha256':receipt['staged_synthetic_fixture_sha256'],'bytes':C.stat().st_size,'checks':checks,'preflight_exit':41,'receipt_sha256':sha(R.read_bytes())},indent=2))
