import os,pty,select,signal,time,json,re,errno,hashlib,subprocess
from pathlib import Path

d=Path.home()/'GPOS_S9/lab_a_20261217_113826_274428'
m=Path.home()/'GPOS/Qwen/models/Qwen3-0.6B-Q4_K_M.gguf'
cfg=json.loads((d/'manifest.json').read_text())
h=subprocess.run(['llama-cli','--help'],capture_output=True,text=True,timeout=15)
budget='--reasoning-budget' in h.stdout+h.stderr
method='reasoning-budget-0' if budget else 'Qwen-no-think-prompt'
flags=cfg['flags']+(['--reasoning-budget','0'] if budget else [])
out=d/('direct_'+str(time.time_ns()))
out.mkdir()
print('MODE:',method,flush=True)

for i in (2,3):
    q=cfg['prompts'][i-1]+('' if budget else '\n/no_think')
    print('=== DIRECT A%d ==='%i,flush=True)
    t=time.monotonic()
    pid,fd=pty.fork()
    if pid==0:
        os.execvp('llama-cli',['llama-cli','-m',str(m),*flags,'-p',q])
    timed=False
    p=out/('A%d.tty'%i)
    with p.open('wb') as f:
        while True:
            if time.monotonic()-t>=180:
                timed=True
                try: os.kill(pid,signal.SIGKILL)
                except ProcessLookupError: pass
                break
            if not select.select([fd],[],[],0.5)[0]:continue
            try: b=os.read(fd,8192)
            except OSError as e:
                if e.errno==errno.EIO:break
                raise
            if not b:break
            f.write(b);f.flush()
    os.close(fd)
    _,st=os.waitpid(pid,0)
    rc=-1 if timed else os.waitstatus_to_exitcode(st)
    raw=p.read_bytes()
    s=re.sub(r'\x1b\[[0-?]*[ -/]*[@-~]','',raw.decode('utf-8','replace')).replace('\r','')
    speed=re.findall(r'Prompt:\s*([0-9.]+)\s*t/s\s*\|\s*Generation:\s*([0-9.]+)\s*t/s',s)
    rec=dict(id='A'+str(i),method=method,flags=flags,returncode=rc,seconds=round(time.monotonic()-t,1),speed=speed[-1] if speed else None,raw_sha256=hashlib.sha256(raw).hexdigest(),prompt_sha256=hashlib.sha256(q.encode()).hexdigest(),verdict='PENDING_REVIEW' if rc==0 and raw else 'HOLD')
    with (out/'receipts.jsonl').open('a') as f:f.write(json.dumps(rec)+'\n')
    print(s[-850:])
    print(json.dumps(rec))
    if rc!=0:break
print('=== DIRECT TEST REPORT READY ===')
