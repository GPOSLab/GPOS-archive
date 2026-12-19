import os, json, re, hashlib, zipfile, tempfile
from pathlib import Path
root=Path.home()/'GPOS_S9'
index=root/'source_map.json'
rows=json.loads(index.read_text())
dest=root/'recovered_sources'
dest.mkdir(exist_ok=True)
def key(n):
    return re.sub(r'\s*\(\d+\)(?=\.[^.]+$)','',n).casefold()
wanted={}
for x in rows.values():
    if not x['matches']:
        wanted.setdefault(key(x['name']),[]).append(x)
found=0; archives=0; errors=0
for base in (Path('/sdcard/Download'),Path.home()/'GPOS'):
    for folder,dirs,files in os.walk(base,followlinks=False):
        dirs[:]=[d for d in dirs if d not in {'.git','.gradle','node_modules','build','__pycache__'}]
        for name in files:
            if not name.lower().endswith('.zip'): continue
            try:
                with zipfile.ZipFile(Path(folder)/name) as z:
                    archives+=1
                    for info in z.infolist():
                        k=key(Path(info.filename).name)
                        targets=[x for x in wanted.get(k,[]) if not x['matches']]
                        if not targets or info.is_dir() or info.file_size>80000000: continue
                        tmp=None
                        try:
                            h=hashlib.sha256()
                            with tempfile.NamedTemporaryFile(dir=dest,delete=False) as f:
                                tmp=Path(f.name)
                                with z.open(info) as r:
                                    for b in iter(lambda:r.read(1048576),b''):
                                        h.update(b); f.write(b)
                            for x in targets:
                                if h.hexdigest()!=x['sha256']: continue
                                p=dest/x['sha256']/Path(x['name']).name
                                p.parent.mkdir(exist_ok=True)
                                if p.exists():
                                    if hashlib.sha256(p.read_bytes()).hexdigest()!=x['sha256']: raise ValueError('Cache mismatch')
                                else:
                                    os.link(tmp,p)
                                x['matches'].append(str(p))
                                found+=1
                                print('RECOVERED',x['name'],flush=True)
                        except (OSError,RuntimeError,ValueError,NotImplementedError,zipfile.BadZipFile):
                            errors+=1
                        finally:
                            if tmp: tmp.unlink(missing_ok=True)
            except (OSError,RuntimeError,zipfile.BadZipFile):
                errors+=1
index.write_text(json.dumps(rows,ensure_ascii=False,indent=1))
print('NEW:',found,'| TOTAL:',sum(bool(x['matches']) for x in rows.values()),'/ 380')
print('ZIPS:',archives,'| ERRORS:',errors)
