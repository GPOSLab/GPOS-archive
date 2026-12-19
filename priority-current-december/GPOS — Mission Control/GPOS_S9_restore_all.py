import os, sys, json, hashlib, sqlite3, shutil, tempfile, subprocess, zipfile
from pathlib import Path

R=Path.home()/'GPOS_S9'; D=Path('/sdcard/Download')
M=R/'source_map.json'
rows=json.loads(M.read_text())
assert len(rows)==380
def sha(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda:f.read(1048576),b''): h.update(b)
    return h.hexdigest()
def demand(ok,msg):
    if not ok: raise SystemExit('HOLD: '+msg)
tables=['asset','source_record','upgrade_event','evidence_relation','learning_cycle_group','learning_cycle_evidence']
pins={'asset':'PRIMARY KEY(asset_id)','source_record':'PRIMARY KEY(source_id)',
'upgrade_event':'PRIMARY KEY(event_id), FOREIGN KEY(asset_id) REFERENCES asset(asset_id), FOREIGN KEY(source_id) REFERENCES source_record(source_id)',
'evidence_relation':'PRIMARY KEY(event_id,prior_event_id), FOREIGN KEY(event_id) REFERENCES upgrade_event(event_id), FOREIGN KEY(prior_event_id) REFERENCES upgrade_event(event_id)',
'learning_cycle_group':'PRIMARY KEY(cycle_event_id,group_key), FOREIGN KEY(cycle_event_id) REFERENCES upgrade_event(event_id), FOREIGN KEY(runtime_event_id) REFERENCES upgrade_event(event_id)',
'learning_cycle_evidence':'PRIMARY KEY(cycle_event_id,group_key,relation_kind,source_id,source_anchor,anchor_text), FOREIGN KEY(cycle_event_id,group_key) REFERENCES learning_cycle_group(cycle_event_id,group_key), FOREIGN KEY(source_id) REFERENCES source_record(source_id)'}
small=D/'GPOS_Knowledge_380_2026-12-16.zip'
full=D/'GPOS_2026-12-16.zip'
parts=[D/(full.name+'.%03d'%i) for i in range(1,6)]
z=None
if small.is_file():
    demand(sha(small)=='7f4fc43036a3547b8df3f9220f60c57ddabddf860eed4c12ff51203a739cf076','Compact archive digest mismatch')
    z=zipfile.ZipFile(small)
    read=z.read
    reg=None
elif full.is_file() or all(p.is_file() for p in parts):
    if not full.is_file():
        demand(shutil.disk_usage(R).free>7_000_000_000,'Need 7 GB free for restore')
        print('Joining archive...',flush=True)
        f=tempfile.NamedTemporaryFile(dir=R,delete=False)
        with f:
            for p in parts:
                with p.open('rb') as inp: shutil.copyfileobj(inp,f,1048576)
        full=Path(f.name)
    demand(sha(full)=='7bdc9a16ac687560c35a4483dad681a9e00f5c8a08c090e9ad1f246bc933bc93','Full archive digest mismatch')
    seven=shutil.which('7z') or shutil.which('7zz')
    if not seven:
        subprocess.run(['pkg','install','-y','7zip'],check=True)
        seven=shutil.which('7z') or shutil.which('7zz')
    demand(seven,'7-Zip unavailable')
    folder=Path(tempfile.mkdtemp(prefix='backup_restore_',dir=R))
    print('Enter archive password when 7-Zip requests it.',flush=True)
    subprocess.run([seven,'x',str(full),'-o'+str(folder)],check=True)
    def read(n):
        p=(folder/n).resolve()
        demand(folder.resolve() in p.parents,'Archive path')
        return p.read_bytes()
    reg={x['source_id']:x['stored'] for x in json.loads(read('registered.json'))}
else:
    print('LOCAL SOURCE MATCHED:',sum(bool(x['matches']) for x in rows.values()),'/ 380')
    print('Waiting for compact archive or five Dropbox parts in Download.')
    print('Existing GPOS AI remains available. Re-run restore_all.py when archive arrives.')
    sys.exit(0)
data={t:json.loads(read('db/'+t+'.json')) for t in tables}
demand([len(data[t]) for t in tables]==[22,380,380,529,12,24],'Unexpected table counts')
byhash={x['sha256']:x for x in rows.values()}
demand(set(byhash)=={x['sha256'] for x in data['source_record']},'Snapshot identity mismatch')
for s in data['source_record']:
    h=s['sha256']; name=s['filename']
    b=read(reg[s['source_id']] if reg is not None else 'sources/'+s['source_id']+'/'+name)
    demand(len(b)==s['bytes_count'] and hashlib.sha256(b).hexdigest()==h,name)
    p=R/'recovered_sources'/h/Path(name).name
    p.parent.mkdir(parents=True,exist_ok=True)
    if p.exists():
        demand(sha(p)==h,'Existing source mismatch '+name)
    else:
        p.write_bytes(b)
    if str(p) not in byhash[h]['matches']: byhash[h]['matches'].append(str(p))
if z: z.close()
fd,tmp=tempfile.mkstemp(prefix='knowledge_',suffix='.sqlite',dir=R);os.close(fd)
conn=sqlite3.connect(tmp)
conn.execute('PRAGMA foreign_keys=ON')
conn.execute('BEGIN')
conn.execute('PRAGMA defer_foreign_keys=ON')
for t,a in data.items():
    keys=list(a[0])
    columns=','.join(k+(' INTEGER' if isinstance(a[0][k],int) else ' TEXT') for k in keys)
    conn.execute('CREATE TABLE '+t+'('+columns+','+pins[t]+')')
    vals=[tuple(json.dumps(r[k],ensure_ascii=False) if isinstance(r[k],(list,dict)) else r[k] for k in keys) for r in a]
    conn.executemany('INSERT INTO '+t+' VALUES('+','.join('?' for k in keys)+')',vals)
    demand(set(conn.execute('SELECT * FROM '+t))==set(vals),'Row comparison '+t)
demand(not conn.execute('PRAGMA foreign_key_check').fetchall(),'Foreign key issue')
conn.commit()
demand(conn.execute('PRAGMA integrity_check').fetchone()==('ok',),'SQLite integrity')
conn.close()
db=R/'knowledge_2026-12-16.sqlite'
if db.exists():
    db=R/Path(tmp).name
else:
    os.replace(tmp,db)
M.write_text(json.dumps(rows,ensure_ascii=False,indent=1))
print('SOURCE MATCHED: 380/380')
print('SIX TABLES: 1347 rows | integrity OK | foreign keys OK')
print('DB:',db)
print('GPOS RESTORE READY')
