import re,sys,json,sqlite3,subprocess
from pathlib import Path
R=Path.home()/'GPOS_S9'
rows=json.loads((R/'source_map.json').read_text())
ids={x['sha256']:int(i) for i,x in rows.items()}
q=' '.join(sys.argv[1:]).strip()
if not q: sys.exit('Use ask QUESTION or ask RECORD_ID QUESTION')
first,_,rest=q.partition(' ')
db=sqlite3.connect((R/'knowledge_2026-12-16.sqlite').as_uri()+'?mode=ro',uri=True)
events=db.execute('SELECT event_id,release_gate,evidence_scope,finding,limitations,next_action,filename,sha256 FROM upgrade_event JOIN source_record USING(source_id) ORDER BY event_date DESC,sequence_no DESC').fetchall()
db.close()
if first.isdigit() and rest:
    rid=int(first); question=rest
    hits=[x for x in events if ids.get(x[-1])==rid]
else:
    words=set(re.findall(r'[\w]+',q.casefold()))
    words-=set('what is the a an next step for of to and do how tell me current status gpos что как где какой какая следующий шаг мне у для на и по о в с'.split())
    def score(x):
        head=' '.join((x[0],x[6])).casefold()
        body=' '.join(x[3:6]).casefold()
        return sum(6*(w in head)+2*(w in body) for w in words)
    ranked=sorted([(score(x),x) for x in events],key=lambda t:t[0],reverse=True)
    ranked=[(n,x) for n,x in ranked if n>0]
    for n,x in ranked[:3]:print('MATCH',ids.get(x[-1]),x[0],x[1],x[2])
    if not ranked: sys.exit('No matching record. Use search or a record ID.')
    if len(ranked)>1 and ranked[0][0]==ranked[1][0]:
        sys.exit('Multiple equal matches. Use ask RECORD_ID QUESTION.')
    hits=[ranked[0][1]];rid=ids.get(hits[0][-1]);question=q
if len(hits)!=1 or rid is None: sys.exit('Record not found')
x=hits[0]
print('\nRECORDED SNAPSHOT 2026-12-16:',x[0],x[1],x[2],flush=True)
print('NEXT:',x[5],'\nLIMITS:',x[4],'\nSOURCE:',x[6],flush=True)
print('\nLOCAL MODEL ADVICE — verify against CURRENT; no changes authorized',flush=True)
sys.exit(subprocess.run([sys.executable,str(R/'qwen_advice.py'),str(rid),question]).returncode)
