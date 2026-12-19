import os, pty, select, signal, time, json, re, hashlib, errno
from pathlib import Path

r=Path.home()/'GPOS_S9'
d=r/'lab_a_20261217_113826_274428'
m=Path.home()/'GPOS/Qwen/models/Qwen3-0.6B-Q4_K_M.gguf'
a=json.loads((d/'receipts.jsonl').read_text().splitlines()[0])
cfg=json.loads((d/'manifest.json').read_text())
print('A1:',a['returncode'],'captured chars',len(a['answer']),a['elapsed_seconds'],'s',flush=True)
if a['returncode']!=0:
    print('HOLD: actual nonzero CLI exit; stderr tail:',a['stderr_tail'][-300:])
    raise SystemExit(2)
if a['answer'] or a['verdict']!='HOLD':
    raise SystemExit('HOLD: expected uncaptured A1 condition not present')
if cfg['model_sha256']!='9acfc1e001311f34b4252001b626f2e466d592a42065f66571bff3790d4e1b14':
    raise SystemExit('HOLD: model identity mismatch')
out=d/'capture_fix'
out.mkdir(exist_ok=False)
def run(cmd):
    t=time.monotonic()
    pid, fd=pty.fork()
    if pid==0:
        try: os.execvp(cmd[0],cmd)
        except OSError: os._exit(127)
    buf=bytearray();timed=False
    try:
        while True:
            if time.monotonic()-t>=180:
                timed=True
                try: os.kill(pid,signal.SIGKILL)
                except ProcessLookupError: pass
                break
            if not select.select([fd],[],[],0.5)[0]:continue
            try: b=os.read(fd,8192)
            except OSError as e:
                if e.errno==errno.EIO: break
                raise
            if not b:break
            buf.extend(b)
    finally:os.close(fd)
    _,st=os.waitpid(pid,0)
    return bytes(buf),(-1 if timed else os.waitstatus_to_exitcode(st)),round(time.monotonic()-t,1)

def battery():
    try: return Path('/sys/class/power_supply/battery/capacity').read_text().strip()
    except OSError: return 'UNKNOWN'

for i,q in enumerate(cfg['prompts'][1:],2):
    b0=battery()
    raw,rc,secs=run(['llama-cli','-m',str(m),*cfg['flags'],'-p',q])
    (out/('A%d.tty'%i)).write_bytes(raw)
    plain=re.sub(r'\x1b\[[0-?]*[ -/]*[@-~]','',raw.decode('utf-8','replace')).replace('\r','')
    speed=re.findall(r'Prompt:\s*([0-9.]+)\s*t/s\s*\|\s*Generation:\s*([0-9.]+)\s*t/s',plain)
    ans=plain.rsplit('[End thinking]',1)[-1].split('[ Prompt:',1)[0].strip() if '[End thinking]' in plain else ''
    ok=rc==0 and bool(ans) and bool(speed)
    rec=dict(id='A'+str(i),elapsed_seconds=secs,returncode=rc,answer=ans,
             raw_sha256=hashlib.sha256(raw).hexdigest(),
             output_sha256=hashlib.sha256(ans.encode()).hexdigest(),
             prompt_sha256=hashlib.sha256(q.encode()).hexdigest(),
             battery_before=b0,battery_after=battery(),speed=speed,
             procedure_version='PTY-capture-v1',verdict='PENDING_OWNER' if ok else 'HOLD')
    with (out/'receipts.jsonl').open('a') as f:f.write(json.dumps(rec,ensure_ascii=False)+'\n')
    print(rec['id'],secs,'s',rec['verdict'],'t/s',speed[-1] if speed else 'UNKNOWN','battery',b0,'->',rec['battery_after'],flush=True)
    if ok: print('ANSWER:',ans,flush=True)
    if not ok:
        print('Capture failure, rc:',rc,flush=True)
        break
print('=== CAPTURE FIX REPORT READY ===',flush=True)
