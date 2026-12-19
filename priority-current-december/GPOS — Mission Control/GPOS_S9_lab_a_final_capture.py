import os,pty,select,signal,time,json,re,errno,hashlib
from pathlib import Path

d=Path.home()/'GPOS_S9/lab_a_20261217_113826_274428'
m=Path.home()/'GPOS/Qwen/models/Qwen3-0.6B-Q4_K_M.gguf'
cfg=json.loads((d/'manifest.json').read_text())
old=d/'capture_fix'
a2=json.loads((old/'receipts.jsonl').read_text().splitlines()[0])
raw=(old/'A2.tty').read_bytes()

def sha(b):
    return hashlib.sha256(b).hexdigest()

def clean(b):
    s=b.decode('utf-8','replace')
    return re.sub(r'\x1b\[[0-?]*[ -/]*[@-~]','',s).replace('\r','')

if a2['returncode']!=0 or sha(raw)!=a2['raw_sha256']:
    raise SystemExit('HOLD: A2 receipt mismatch')

print('=== A2 RECOVERED TRANSCRIPT ===')
print(clean(raw)[-1000:])

out=d/('final_capture_'+str(time.time_ns()))
out.mkdir()

print('=== A3 RUNNING ===',flush=True)
t=time.monotonic()
pid,fd=pty.fork()
if pid==0:
    os.execvp('llama-cli',['llama-cli','-m',str(m),*cfg['flags'],'-p',cfg['prompts'][2]])

timed=False
with (out/'A3.tty').open('wb') as f:
    while True:
        if time.monotonic()-t>=180:
            timed=True
            try: os.kill(pid,signal.SIGKILL)
            except ProcessLookupError: pass
            break
        if not select.select([fd],[],[],0.5)[0]:
            continue
        try: b=os.read(fd,8192)
        except OSError as e:
            if e.errno==errno.EIO: break
            raise
        if not b: break
        f.write(b)
        f.flush()

os.close(fd)
_,st=os.waitpid(pid,0)
raw=(out/'A3.tty').read_bytes()
rc=-1 if timed else os.waitstatus_to_exitcode(st)
sec=round(time.monotonic()-t,1)
s=clean(raw)
receipt=dict(id='A3',returncode=rc,seconds=sec,
             raw_sha256=sha(raw),
             verdict='PENDING_REVIEW' if rc==0 and raw else 'HOLD')
(out/'receipt.json').write_text(json.dumps(receipt,indent=2))
print(s[-1000:])
print(json.dumps(receipt))
print('=== LAB A FIELD REPORT READY ===')
