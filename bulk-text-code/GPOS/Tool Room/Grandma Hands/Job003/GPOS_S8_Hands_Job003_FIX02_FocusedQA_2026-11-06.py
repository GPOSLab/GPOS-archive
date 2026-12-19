from pathlib import Path
import subprocess, tempfile, os, hashlib, textwrap
root=Path('/mnt/data/GPOS_Job003_REPAIR_Sandbox')
original=root/'GPOS_S8_Hands_Job003_Bootstrap_v1_FIX01.sh'
assert hashlib.sha256(original.read_bytes()).hexdigest()=='0fb274c23eaf963d715071b413639b0a5cb77cf1c2e0598b2514d6ce50fb3739'
old='    if ! ln "$tmp" "$path" 2>/dev/null; then rm -f "$tmp"; fail "INSTALL_COLLISION_$spec"; fi'
new='    if ! (set -C; cat "$tmp" > "$path"); then rm -f "$tmp"; fail "CREATE_ONLY_FAILED_$spec"; fi\n    got="$(sha256sum "$path")"; got="${got%% *}"\n    [ "$got" = "$pin" ] || fail "WRITE_HASH_MISMATCH_$spec"'
s=original.read_text(); assert s.count(old)==1
patched=root/'bootstrap_repair_disposable.sh';patched.write_text(s.replace(old,new))
print('PATCH_SHA256',hashlib.sha256(patched.read_bytes()).hexdigest(),'bytes',patched.stat().st_size)
subprocess.run(['bash','-n',str(patched)],check=True)
print('PATCH_BASH_SYNTAX=PASS')
with tempfile.TemporaryDirectory() as tmp:
 t=Path(tmp);(t/'HOME/GPOS/Hands').mkdir(parents=True)
 (t/'HOME/GPOS/Hands/s8.key').write_text('A'*43+'=')
 b=t/'bin';b.mkdir()
 for n,code in {
 'curl':f'''#!/bin/bash
out=''; url=''; prev=''
for arg in "$@"; do
  if [ "$prev" = '-o' ]; then out="$arg"; fi
  case "$arg" in */client) url=client;; */auto-v1/worker) url=worker;; esac
  prev="$arg"
done
case "$url" in
  client) cp {root/'gpos_s8_hands_client_v1.sh'} "$out";;
  worker) cp {root/'GPOS_S8_Hands_Job003_Worker_v1.sh'} "$out";;
  *) exit 39;;
esac
''',
 'nohup':f'''#!/bin/bash
echo WORKER_START_REQUESTED >> {t/'nohup_calls'}
exit 0
''',
 'ln':'#!/bin/bash\necho "Permission denied" >&2; exit 1\n',
 'pm':'#!/bin/bash\nexit 1\n'
 }.items():
  f=b/n;f.write_text(code);f.chmod(0o755)
 env=dict(os.environ,HOME=str(t/'HOME'),PATH=str(b)+':'+os.environ['PATH'])
 def run(src):return subprocess.run(['bash',str(src)],capture_output=True,text=True,env=env)
 r=run(original)
 assert r.returncode==40 and 'INSTALL_COLLISION_client_v1.sh' in r.stdout+r.stderr,(r.returncode,r.stdout,r.stderr)
 print('REPRODUCE_ORIGINAL_NO_HARDLINK=EXPECTED_HOLD')
 r=run(patched)
 print('REPAIR_RUN',r.returncode,r.stdout,r.stderr)
 assert r.returncode==0 and 'JOB003_LOCAL_SETUP=PASS' in r.stdout
 for name,src in [('client_v1.sh','gpos_s8_hands_client_v1.sh'),('worker_v1.sh','GPOS_S8_Hands_Job003_Worker_v1.sh')]:
  v=t/'HOME/GPOS/Hands/Auto'/name
  assert v.is_file() and not v.is_symlink()
  assert v.read_bytes()==(root/src).read_bytes()
 import time
 for i in range(20):
  if (t/'nohup_calls').exists():break
  time.sleep(0.05)
 assert (t/'nohup_calls').exists(), 'async worker start request was not observed' 
 print('REPAIR_FIRST_SETUP=PASS (byte-identical originals, request worker start)')
 r=run(patched)
 assert r.returncode==0 and r.stdout.count('JOB003_PIN_OK=')==2,(r.returncode,r.stdout,r.stderr)
 print('REPAIR_IDEMPOTENT_REENTRY=PASS')
 client=t/'HOME/GPOS/Hands/Auto/client_v1.sh'
 original_bytes=client.read_bytes();client.write_text('tampered\n')
 r=run(patched)
 assert r.returncode==40 and 'EXISTING_COLLISION_client_v1.sh' in r.stdout+r.stderr
 assert client.read_text()=='tampered\n'
 print('TAMPERED_PREEXISTING_CLIENT=HOLD_UNCHANGED')
 client.unlink();os.symlink(t/'HOME/GPOS/Hands/s8.key',client)
 r=run(patched)
 assert r.returncode==40 and 'SYMLINK_client_v1.sh' in r.stdout+r.stderr
 assert client.is_symlink()
 print('SYMLINK_CLIENT=HOLD_UNCHANGED')
print('FOCUSED_LOCAL=5/5 PASS')
