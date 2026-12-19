import json, subprocess, hashlib, time, shutil, re
from pathlib import Path
from datetime import datetime

r=Path.home()/'GPOS_S9'
m=Path.home()/'GPOS/Qwen/models/Qwen3-0.6B-Q4_K_M.gguf'
pin='9acfc1e001311f34b4252001b626f2e466d592a42065f66571bff3790d4e1b14'
def sha(p):
    with p.open('rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest()
def battery():
    try:
        return Path('/sys/class/power_supply/battery/capacity').read_text().strip()
    except OSError:
        return 'UNKNOWN'
if not m.is_file() or not shutil.which('llama-cli'):
    raise SystemExit('HOLD: model or llama-cli missing')
if sha(m)!=pin:
    raise SystemExit('HOLD: model identity changed')
helptext=subprocess.run(['llama-cli','--help'],capture_output=True,text=True,timeout=15)
helptext=helptext.stdout+helptext.stderr
if '--temp' not in helptext or '--no-display-prompt' not in helptext:
    raise SystemExit('HOLD: expected CLI flags unavailable')
flags=['-m',str(m),'-c','2048','-t','2','--temp','0','-n','256','--no-display-prompt']
if '--single-turn' in helptext: flags+=['--single-turn']
elif '--no-conversation' in helptext: flags+=['--no-conversation']
prompts=[
'Summarise in two sentences: a junior technician must never sign a release.',
'List three checks before returning a pneumatic component to service.',
'Explain in plain English what a receipt proves and what it does not.']
o=r/('lab_a_'+datetime.now().strftime('%Y%m%d_%H%M%S_%f'))
o.mkdir()
manifest=dict(procedure='LAB-A-Strelka-prompts-v1',script_sha256=sha(Path(__file__)),
              model_sha256=pin,flags=flags[2:],prompts=prompts,
              scope='benchmark only; no B/C; owner practical verdict pending')
(o/'manifest.json').write_text(json.dumps(manifest,indent=2))
print('=== LAB A ===',flush=True)
print('Manifest:',sha(o/'manifest.json'),flush=True)
for i,q in enumerate(prompts,1):
    t=time.monotonic(); b0=battery()
    try:
        p=subprocess.run(['llama-cli',*flags,'-p',q],stdin=subprocess.DEVNULL,
                         capture_output=True,text=True,timeout=180)
        ans=p.stdout.strip(); err=p.stderr; rc=p.returncode
    except subprocess.TimeoutExpired:
        ans='';err='TIMEOUT';rc=-1
    sec=round(time.monotonic()-t,1)
    speed=re.findall(r'[^\n]*tokens per second[^\n]*',err)
    verdict='PENDING_OWNER' if rc==0 and ans else 'HOLD'
    row=dict(id='A'+str(i),elapsed_seconds=sec,battery_before=b0,battery_after=battery(),
             returncode=rc,verdict=verdict,answer=ans,stderr_tail=err[-1200:],
             prompt_sha256=hashlib.sha256(q.encode()).hexdigest(),
             output_sha256=hashlib.sha256(ans.encode()).hexdigest(),speed=speed[-2:])
    with (o/'receipts.jsonl').open('a') as f:
        f.write(json.dumps(row,ensure_ascii=False)+'\n');f.flush()
    print(row['id'],sec,'s',verdict,'battery',b0,'->',row['battery_after'],flush=True)
    for x in speed[-2:]: print(x.strip(),flush=True)
    if verdict=='HOLD':
        print(err[-300:],flush=True);break
print('=== LAB A REPORT READY ===',flush=True)
print('Receipts:',o.name,flush=True)
