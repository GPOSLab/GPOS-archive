#!/usr/bin/env python3
"""Disposable offline CP03 smoke probe. No install, no download, no existing process stop."""
import hashlib, json, math, os, pathlib, re, secrets, shutil, socket, subprocess, tempfile, time, urllib.request

HOME = pathlib.Path.home()
ROOT = HOME / 'GPOS/Qwen/models'
MODEL = ROOT / 'Qwen3-0.6B-Q4_K_M.gguf'
TEXTS = ['The aircraft hydraulic pump is leaking.', 'The aircraft hydraulic pump is leaking.', 'The hydraulic pump on the airplane has a leak.', 'Гидравлический насос самолёта протекает.', 'A chocolate cake is baking in the oven.']

def cosine(a,b):
    return math.fsum(x*y for x,y in zip(a,b))/math.sqrt(math.fsum(x*x for x in a)*math.fsum(y*y for y in b))

def check(c,msg):
    if not c: raise RuntimeError(msg)

def main():
    print('GPOS CP03: existing phone model only', flush=True)
    print('GGUF inventory:', ', '.join(p.name for p in ROOT.glob('*.gguf')) or 'NONE', flush=True)
    check(MODEL.is_file(), 'recorded model not found; do not download or guess replacement')
    binary=shutil.which('llama-server'); check(binary,'llama-server not on PATH')
    for name in ('llama-server','llama-cli','llama-embedding'):
        rc=subprocess.run(['pgrep','-x',name],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL).returncode
        check(rc==1,'existing AI process or preflight unavailable; do not interrupt it')
    h=subprocess.run([binary,'--help'],capture_output=True,text=True,timeout=30)
    opts=h.stdout+h.stderr
    flag='--embedding' if re.search(r'(?<![\w-])--embedding(?![\w-])',opts) else '--embeddings' if re.search(r'(?<![\w-])--embeddings(?![\w-])',opts) else None
    check(flag and '--pooling' in opts and '--api-key-file' in opts,'required embedding/pooling/local auth option unavailable')
    ver=subprocess.run([binary,'--version'],capture_output=True,text=True,timeout=30)
    before=MODEL.stat()
    with MODEL.open('rb') as f:
        digest=hashlib.sha256()
        for b in iter(lambda:f.read(1024*1024),b''):digest.update(b)
    with socket.socket() as s:
        s.bind(('127.0.0.1',0));port=s.getsockname()[1]
    key=secrets.token_hex(24)
    opener=urllib.request.build_opener(urllib.request.ProxyHandler({}))
    def req(path,body=None,timeout=3):
        r=urllib.request.Request(f'http://127.0.0.1:{port}'+path,data=None if body is None else json.dumps(body).encode(),headers={'Authorization':'Bearer '+key,'Content-Type':'application/json'})
        with opener.open(r,timeout=timeout) as resp:return json.load(resp)
    with tempfile.TemporaryDirectory(prefix='gpos_cp03_') as d:
        d=pathlib.Path(d);kf=d/'key';kf.write_text(key+'\n');kf.chmod(0o600)
        p=None
        try:
            with (d/'server.log').open('w') as log:
                p=subprocess.Popen([binary,'-m',str(MODEL),'-c','512','-t','2','-np','1','--host','127.0.0.1','--port',str(port),flag,'--pooling','last','--api-key-file',str(kf)],stdout=log,stderr=log)
                deadline=time.monotonic()+90
                while time.monotonic()<deadline:
                    check(p.poll() is None,'owned server exited during startup')
                    try:
                        if req('/health',timeout=1).get('status')=='ok': break
                    except (OSError, ValueError): pass
                    time.sleep(1)
                else:raise RuntimeError('owned server readiness timeout')
                t=time.monotonic(); vectors=[]
                for text in TEXTS:
                    r=req('/v1/embeddings',{'input':text},timeout=40)
                    v=r['data'][0]['embedding'];check(isinstance(v,list) and v and all(isinstance(x,(int,float)) and math.isfinite(x) for x in v) and any(x!=0 for x in v),'invalid embedding')
                    if vectors:check(len(v)==len(vectors[0]),'inconsistent dimension')
                    vectors.append(v)
                sim=[cosine(vectors[0],v) for v in vectors[1:]]
                after=MODEL.stat();check((before.st_size,before.st_mtime_ns)==(after.st_size,after.st_mtime_ns),'model file changed')
                result={'model':MODEL.name,'sha256':digest.hexdigest(),'bytes':before.st_size,'runtime_version':(ver.stdout+ver.stderr).strip()[:500],'dimension':len(vectors[0]),'calls':5,'seconds':round(time.monotonic()-t,3),'cosine':dict(zip(['duplicate','English paraphrase','Russian paraphrase','unrelated'],[round(x,6) for x in sim])),'smoke_pass':sim[0]>0.999 and sim[1]>sim[3] and sim[2]>sim[3]}
        finally:
            if p is not None and p.poll() is None:
                p.terminate()
                try:p.wait(timeout=10)
                except subprocess.TimeoutExpired:p.kill();p.wait()
            print('OWNED SERVER STOPPED:',p is not None and p.poll() is not None,flush=True)
    print(json.dumps(result,ensure_ascii=False,indent=2),flush=True)
    print('CP03_SMOKE_PASS' if result['smoke_pass'] else 'CP03_SMOKE_HOLD',flush=True)

if __name__=='__main__':
    try:main()
    except Exception as e:
        print('CP03_HOLD:',type(e).__name__,str(e))
        raise SystemExit(1)
