import os, sys, re, html, hashlib, json
from pathlib import Path
root=Path.home()/'GPOS_S9'
download=Path('/sdcard/Download')
def digest(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda:f.read(1048576),b''): h.update(b)
    return h.hexdigest()
def key(name):
    return re.sub(r'\s*\(\d+\)(?=\.[^.]+$)','',name).casefold()
out=root/'source_map.json'
if len(sys.argv)>1:
    a=json.loads(out.read_text())
    i=sys.argv[1]
    if i not in a: sys.exit('Unknown record ID')
    x=a[i]
    print(x['name'],x['sha256'])
    paths=[p for p in x['matches'] if Path(p).is_file() and digest(Path(p))==x['sha256']]
    print('\n'.join(paths) if paths else 'SOURCE NOT LOCATED')
    sys.exit()
cards=re.findall(r'<details>(.*?)</details>',(download/'GPOS_Phone.html').read_text(),re.S)
if len(cards)!=380: sys.exit('Unexpected snapshot')
records={}; names={}
for i,c in enumerate(cards,1):
    d={html.unescape(k):html.unescape(v) for k,v in re.findall(r'<p><b>(.*?)</b><br>(.*?)</p>',c,re.S)}
    x={'name':d['Источник'],'sha256':d['SHA-256'],'matches':[]}
    records[str(i)]=x
    names.setdefault(key(x['name']),[]).append(x)
checked=0; wrong=0; errors=0
for base in (download,Path.home()/'GPOS'):
    for folder,dirs,files in os.walk(base,followlinks=False):
        dirs[:]=[d for d in dirs if d not in {'.git','.gradle','node_modules','__pycache__','build'}]
        for name in files:
            if key(name) not in names: continue
            p=Path(folder)/name
            try: h=digest(p)
            except OSError:
                errors+=1; continue
            checked+=1
            hits=[x for x in names[key(name)] if h==x['sha256']]
            if not hits: wrong+=1
            for x in hits: x['matches'].append(str(p))
out.write_text(json.dumps(records,ensure_ascii=False,indent=1))
n=sum(bool(x['matches']) for x in records.values())
print('SOURCE MATCHED:',n,'/ 380')
print('NOT LOCATED:',380-n,'| CANDIDATES:',checked,'| WRONG HASH:',wrong,'| ERRORS:',errors)
print('SAVED',out)
