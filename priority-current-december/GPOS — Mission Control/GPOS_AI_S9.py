import sqlite3, subprocess, sys
from pathlib import Path
root = Path.home()/'GPOS_S9'
db = sqlite3.connect((root/'phone_index.sqlite').as_uri()+'?mode=ro', uri=True)
rows = db.execute('SELECT id,body FROM records ORDER BY id').fetchall()
print('GPOS AI | S9 | OFFLINE |',len(rows),'records')
while True:
    q = input('\nGPOS AI > ').strip()
    if q.lower() in ('exit','quit'): break
    if not q: continue
    if q.isdigit():
        hits = [(i,t) for i,t in rows if i==int(q)]
    else:
        hits = [(i,t) for i,t in rows if all(w in t.lower() for w in q.lower().split())]
    print('FOUND:',len(hits))
    if not hits: continue
    for i,t in hits[:8]:
        print(i,t.split('Проверка',1)[0].strip()[:200])
    pick = str(hits[0][0]) if len(hits)==1 else input('Record ID (Enter = back): ').strip()
    if not pick.isdigit() or int(pick) not in {i for i,t in hits}: continue
    if subprocess.run([sys.executable,str(root/'context.py'),pick]).returncode:
        print('Context failed. No AI call.')
        continue
    question = input('Qwen question (Enter = skip): ').strip()
    if question:
        print('ADVISORY ONLY. Recorded HOLD remains unchanged.',flush=True)
        subprocess.run([sys.executable,str(root/'qwen_advice.py'),pick,question])
db.close()
