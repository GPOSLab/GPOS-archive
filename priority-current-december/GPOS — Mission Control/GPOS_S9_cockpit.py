"""GPOS S9 cockpit — additive local browser adapter, no release authority."""
from http.server import HTTPServer, BaseHTTPRequestHandler
from pathlib import Path
from datetime import datetime, timezone
import json, secrets, sqlite3, subprocess, sys, shutil

R = Path.home() / 'GPOS_S9'
DB = R / 'knowledge_2026-12-16.sqlite'
TOKEN = '/' + secrets.token_urlsafe(24)
MAP = R / 'source_map.json'
JOURNAL = R / 'web_notes.jsonl'
SQL = '''SELECT event_id,release_gate,evidence_scope,finding,limitations,
next_action,filename,sha256 FROM upgrade_event JOIN source_record USING(source_id)
ORDER BY event_date DESC,sequence_no DESC'''
def records():
    mapping = json.loads(MAP.read_text(encoding='utf8'))
    ids = {x['sha256']: str(i) for i,x in mapping.items()}
    with sqlite3.connect(DB.as_uri()+'?mode=ro',uri=True) as db:
        allrows = db.execute(SQL).fetchall()
    return [dict(zip(('event','gate','scope','finding','limits','next','filename','sha'),x),
                 id=ids.get(x[-1],'')) for x in allrows]
def run(script,*args):
    p = subprocess.run([sys.executable,str(R/script),*args],cwd=R,
                       capture_output=True,text=True)
    return {'ok':p.returncode==0,'text':(p.stdout+'\n'+p.stderr).strip()}
def selected(event):
    hits = [r for r in records() if r['event']==event and r['id']]
    if len(hits)!=1: raise ValueError('Record unavailable; search again.')
    return hits[0]
last_advice = {}
def action(d):
    mode=d['mode']; q=str(d.get('q','')).strip()
    if len(q)>3000: raise ValueError('Text too long')
    if mode=='search':
        if not q: raise ValueError('Enter search words')
        words=q.casefold().split()
        rows=[r for r in records() if all(w in ' '.join(str(r[k]) for k in
              ('event','gate','scope','finding','limits','next','filename','sha')).casefold() for w in words)]
        return {'ok':True,'count':len(rows),'rows':rows[:25]}
    if mode=='log':
        lines=JOURNAL.read_text(encoding='utf8').splitlines()[-20:] if JOURNAL.is_file() else []
        return {'ok':True,'text':'\n\n'.join(lines) or 'Нет заметок'}
    r=selected(d.get('event',''))
    if mode=='source':
        # Reuse pinned source verification and the existing bounded preview.
        return run('evidence.py','source',r['id'],*([q] if q else []))
    if mode=='ask':
        if not q: raise ValueError('Enter a question')
        last_advice.pop(r['event'],None)
        a=run('ask.py',r['id'],q)
        if a['ok']: last_advice[r['event']]={'question':q,'answer':a['text']}
        return a
    if mode=='note':
        if not q: raise ValueError('Enter a note')
        note={'time':datetime.now(timezone.utc).isoformat(),'kind':'OWNER_NOTE_UNREVIEWED',
              'text':q,'event_id':r['event'],'record_id':r['id'],'sha256':r['sha'],
              'snapshot':'2026-12-16','recorded_gate':r['gate'],
              'recorded_next':r['next'],'advisory':last_advice.get(r['event']) if d.get('with_advice') is True else None}
        with JOURNAL.open('a',encoding='utf8') as f:
            f.write(json.dumps(note,ensure_ascii=False)+'\n')
        return {'ok':True,'text':'SAVED · OWNER_NOTE_UNREVIEWED · '+r['event']}
    raise ValueError('Unknown action')

PAGE = '''<!doctype html><html lang="ru"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>GPOS S9</title><style>
*{box-sizing:border-box}body{background:#0b1720;color:#edf5fa;font:16px system-ui;margin:0;padding:16px;max-width:780px;margin:auto}
h1{font-size:27px;margin:4px 0}h2{font-size:18px;margin:15px 0 8px}small{color:#a4bec8}
section{background:#172a39;border:1px solid #2e4a5b;border-radius:13px;padding:14px;margin:14px 0}
input,textarea,button{width:100%;font:inherit;padding:12px;border-radius:9px;margin:5px 0;border:1px solid #466473;color:#edf5fa;background:#0e1d29}
button{background:#7ce6d0;color:#132831;font-weight:bold}button.secondary{background:#203d4d;color:#e8f4fc}
button:disabled{opacity:.5}.hit{text-align:left;background:#203d4d;color:white;overflow-wrap:anywhere}
pre,p{white-space:pre-wrap;overflow-wrap:anywhere;line-height:1.45;margin:8px 0}
pre{font:15px/1.45 system-ui}label{font-weight:bold;color:#9ce9d9;display:block;margin-top:10px}
.gate{color:#f1c77e;font-weight:bold}.busy{color:#a1e5d8;min-height:1.5em}textarea{min-height:88px}
[hidden]{display:none!important}</style></head><body>
<h1>GPOS S9</h1><small>Снимок 16.12.2026 · локально · сверять CURRENT · Qwen advisory only</small>
<section><label for="search">Найти рабочую запись</label><input id="search" placeholder="LAB07 ORPHAN" autocomplete="off"><button id="find">Поиск</button><p id="count"></p><div id="hits"></div></section>
<section id="work" hidden><small id="rid"></small><h2 id="event"></h2><p class="gate" id="gate"></p>
<label>Зафиксированный следующий шаг</label><p id="next"></p><label>Ограничения</label><p id="limits"></p>
<details><summary>Результат и сведения об источнике</summary><p id="finding"></p><p id="filename"></p><small id="sha"></small></details>
<h2>Источник</h2><button id="source" class="secondary">Проверить файл и открыть</button>
<input id="member" placeholder="Путь файла внутри ZIP (необязательно)"><pre id="sourceout"></pre>
<h2>Консультация Qwen</h2><textarea id="question">What is the next permitted step?</textarea>
<button id="ask">Спросить по этой записи</button><pre id="advice"></pre>
<h2>Рабочая заметка</h2><textarea id="note" placeholder="Что сделано, что дальше…"></textarea>
<button id="save">Сохранить заметку с контекстом</button><small>Заметка не меняет CURRENT, HOLD или результаты проверки.</small>
<pre id="saved"></pre></section>
<p id="status" class="busy" role="status"></p><section><button id="log" class="secondary">Последние заметки</button><pre id="journal"></pre></section>
<script>
const $=id=>document.getElementById(id);let current=null,busy=false,hasAdvice=false;
function lock(v){busy=v;document.querySelectorAll('button').forEach(b=>b.disabled=v||b.dataset.unavailable==='yes');}
async function api(mode,q='',event='',with_advice=false){
 const r=await fetch(location.pathname,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({mode,q,event,with_advice})});
 const d=await r.json();if(!r.ok||!d.ok)throw Error(d.text||'Ошибка');return d;
}
async function task(fn){if(busy)return;lock(true);$('status').textContent='Выполняется…';try{await fn();$('status').textContent='Готово'}catch(e){$('status').textContent=e.message}finally{lock(false)}}
function select(r){if(!r.id)return;if($('note').value.trim()&&!confirm('Несохранённая заметка будет потеряна. Перейти?'))return;current=r;hasAdvice=false;for(const k of ['event','next','limits','finding','filename','sha'])$(k).textContent=r[k]||'Не указано';
 $('rid').textContent='Запись '+r.id;$('gate').textContent=r.gate+' · '+r.scope;
 for(const k of ['sourceout','advice','saved'])$(k).textContent='';
 $('member').value='';$('note').value='';$('question').value='What is the next permitted step?';$('work').hidden=false;$('work').scrollIntoView({behavior:'smooth'});}
$('find').onclick=()=>task(async()=>{const d=await api('search',$('search').value);$('count').textContent='Найдено: '+d.count+' · показано: '+d.rows.length;
 $('hits').textContent='';for(const r of d.rows){const b=document.createElement('button');b.className='hit';b.textContent=r.id+' · '+r.event+' · '+r.gate;if(!r.id)b.dataset.unavailable='yes';b.disabled=!r.id;b.onclick=()=>select(r);$('hits').append(b)}});
$('search').onkeydown=e=>{if(e.key==='Enter')$('find').click()};
$('source').onclick=()=>task(async()=>{$('sourceout').textContent='Проверка SHA-256…';try{$('sourceout').textContent=(await api('source',$('member').value,current.event)).text}catch(e){$('sourceout').textContent=e.message;throw e}});
$('ask').onclick=()=>task(async()=>{hasAdvice=false;$('advice').textContent='Qwen работает…';try{$('advice').textContent=(await api('ask',$('question').value,current.event)).text;hasAdvice=true}catch(e){$('advice').textContent=e.message;throw e}});
$('save').onclick=()=>task(async()=>{$('saved').textContent=(await api('note',$('note').value,current.event,hasAdvice)).text;$('note').value=''});
$('log').onclick=()=>task(async()=>{$('journal').textContent=(await api('log')).text});
</script></body></html>'''
class Handler(BaseHTTPRequestHandler):
    def log_message(self,*a): pass
    def send(self,body,status=200,ctype='application/json'):
        if ctype=='application/json': body=json.dumps(body,ensure_ascii=False)
        b=body.encode('utf8');self.send_response(status)
        for k,v in {'Content-Type':ctype+'; charset=utf-8','Content-Length':str(len(b)),
                    'Cache-Control':'no-store','Referrer-Policy':'no-referrer',
                    'X-Content-Type-Options':'nosniff',
                    'Content-Security-Policy':"default-src 'none'; style-src 'unsafe-inline'; script-src 'unsafe-inline'; connect-src 'self'; frame-ancestors 'none'; base-uri 'none'"}.items():self.send_header(k,v)
        self.end_headers();self.wfile.write(b)
    def allowed(self):return self.path==TOKEN and self.headers.get('Host')==HOST
    def do_GET(self):
        if self.allowed():self.send(PAGE,ctype='text/html')
        else:self.send({'ok':False,'text':'Not found'},404)
    def do_POST(self):
        if not self.allowed() or self.headers.get('Origin')!=URL:
            self.send({'ok':False,'text':'Not found'},404);return
        try:
            n=int(self.headers.get('Content-Length','0'))
            if not 0<n<=16000: raise ValueError('Request size')
            d=action(json.loads(self.rfile.read(n)))
            self.send(d,200 if d['ok'] else 400)
        except Exception as e:self.send({'ok':False,'text':str(e)},400)
if __name__=='__main__':
    for p in (DB,MAP,R/'ask.py',R/'evidence.py',R/'qwen_advice.py'):
        if not p.is_file():sys.exit('Missing existing component: '+str(p))
    server=HTTPServer(('127.0.0.1',0),Handler)
    HOST='127.0.0.1:'+str(server.server_port);URL='http://'+HOST
    print('GPOS S9:',URL+TOKEN,flush=True)
    if shutil.which('termux-open-url'):subprocess.Popen(['termux-open-url',URL+TOKEN])
    try:server.serve_forever()
    except KeyboardInterrupt:pass
    finally:server.server_close()
