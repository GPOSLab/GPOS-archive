import sqlite3, subprocess, sys, json, hashlib
from datetime import datetime, timezone
from pathlib import Path
root = Path.home()/'GPOS_S9'
db = sqlite3.connect((root/'phone_index.sqlite').as_uri()+'?mode=ro',uri=True)
journal = root/'work_journal.jsonl'
def record(kind, **fields):
    item = dict(time=datetime.now(timezone.utc).isoformat(),kind=kind,**fields)
    with journal.open('a') as f:
        f.write(json.dumps(item,ensure_ascii=False)+'\n')
    print('SAVED',kind)
def run(name,*args):
    return subprocess.run([sys.executable,str(root/name),*args]).returncode
print('GPOS AI | S9 | OFFLINE')
print('search | record ID | rules WORD | note TEXT | packet ID QUESTION | reply PROVIDER TEXT | log | exit')
while True:
    q = input('\nGPOS AI > ').strip()
    cmd,_,arg = q.partition(' ')
    if cmd == 'exit': break
    if cmd == 'search': run('search.py'); continue
    if cmd == 'rules':
        files = sorted(Path('/sdcard/Download').glob('GPOS_Mission_Control_Project_Sources_R4_Foundation_Reconciliation_CANDIDATE_2026-12-10*.md'))
        if not files or not arg:
            print('Need local R4 candidate and search word'); continue
        p = files[0]
        print('SOURCE CANDIDATE:',p.name)
        hits = [(i,line) for i,line in enumerate(p.read_text().splitlines(),1) if arg.casefold() in line.casefold()]
        for i,line in hits[:8]: print(i,line)
        print('FOUND:',len(hits)); continue
    if cmd == 'note' and arg:
        record('OWNER_NOTE_UNREVIEWED',text=arg); continue
    if cmd == 'packet':
        i,_,question = arg.partition(' ')
        row = db.execute('SELECT body FROM records WHERE id=?',(i,)).fetchone() if i.isdigit() else None
        if not row or not question:
            print('Use packet ID QUESTION'); continue
        text = 'GPOS snapshot 2026-12-16. Advisory only. Preserve HOLD. Verify CURRENT. Do not execute or claim unperformed checks.\n\n'+row[0]+'\n\nQuestion: '+question+'\n'
        digest = hashlib.sha256(text.encode()).hexdigest()
        p = root/('packet-'+datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S%fZ')+'-'+digest[:8]+'.txt')
        p.write_text(text)
        record('PACKET',file=p.name,sha256=digest,record_id=int(i))
        print(text,'\nPRIVATE PACKET:',p); continue
    if cmd == 'reply':
        provider,_,answer = arg.partition(' ')
        packets = sorted(root.glob('packet-*.txt'))
        if not packets or not answer:
            print('Create packet first; use reply PROVIDER TEXT'); continue
        p = packets[-1]
        record('ADVISORY_UNREVIEWED',provider=provider,packet=p.name,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),text=answer); continue
    if cmd == 'log':
        if journal.exists():
            print('\n'.join(journal.read_text().splitlines()[-8:]))
        else: print('Journal empty')
        continue
    if q.isdigit():
        if run('context.py',q)==0:
            question = input('Question for local Qwen (Enter = skip): ').strip()
            if question:
                print('ADVISORY ONLY. HOLD unchanged.',flush=True)
                run('qwen_advice.py',q,question)
        continue
    print('search | ID | rules WORD | note TEXT | packet ID QUESTION | reply PROVIDER TEXT | log | exit')
db.close()
