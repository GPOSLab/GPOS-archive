import hashlib,json,sqlite3,sys,zipfile
from pathlib import Path
root=Path.home()/'GPOS_S9'
rows=json.loads((root/'source_map.json').read_text())
cmd=sys.argv[1] if len(sys.argv)>1 else 'db'
if cmd=='db':
    p=root/'knowledge_2026-12-16.sqlite'
    if not p.is_file(): sys.exit('Full SQLite mirror not found')
    db=sqlite3.connect(p.as_uri()+'?mode=ro',uri=True)
    q=' '.join(sys.argv[2:]).casefold().split()
    ids={x['sha256']:i for i,x in rows.items()}
    hits=[]
    for x in db.execute('SELECT event_id,release_gate,evidence_scope,finding,limitations,next_action,filename,sha256 FROM upgrade_event JOIN source_record USING(source_id) ORDER BY event_date DESC, sequence_no DESC'):
        if all(w in ' '.join(x).casefold() for w in q): hits.append(x)
    print('FOUND',len(hits))
    for x in hits[:8]: print(ids.get(x[-1],'?'),x[0],x[1],x[2],'\nNEXT:',x[5])
    sys.exit()
i=sys.argv[2] if len(sys.argv)>2 else ''
x=rows.get(i)
if not x: sys.exit('Use source RECORD_ID [ZIP_MEMBER]')
def digest(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda:f.read(1048576),b''): h.update(b)
    return h.hexdigest()
p=next((Path(s) for s in x['matches'] if Path(s).is_file() and digest(Path(s))==x['sha256']),None)
if p is None: sys.exit('Verified source unavailable')
print('SOURCE:',p,'\nSHA256:',x['sha256'])
if zipfile.is_zipfile(p):
    with zipfile.ZipFile(p) as z:
        if len(sys.argv)>3:
            name=' '.join(sys.argv[3:])
            if name not in z.namelist(): sys.exit('Member not found')
            if z.getinfo(name).file_size>10000000: sys.exit('Member too large for preview')
            with z.open(name) as f: b=f.read(8192)
        else:
            for name in z.namelist()[:50]: print(name)
            print('Members:',len(z.namelist()));sys.exit()
elif p.suffix.lower() in ('.md','.txt','.json','.py','.html','.csv','.yaml','.toml','.log','.sql'):
    with p.open('rb') as f: b=f.read(8192)
else: sys.exit('Binary source; path provided')
print(b.decode('utf8',errors='replace'))
print('Preview only. No execution. Preserve CURRENT and HOLD.')
