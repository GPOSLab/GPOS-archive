from http.server import HTTPServer,BaseHTTPRequestHandler
from pathlib import Path
import json,secrets,subprocess,sys,shutil
from datetime import datetime,timezone
R=Path.home()/'GPOS_S9'
token='/'+secrets.token_urlsafe(24)
page='''<!doctype html><html lang="ru"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>GPOS AI</title>
<style>
*{box-sizing:border-box}body{margin:0;background:#0b1720;color:#e8f4fc;font:16px system-ui;padding:16px;max-width:720px;margin:auto}h1{font-size:24px;margin:6px 0}small{color:#a4c5cc}textarea,select,button{font:inherit;width:100%;border-radius:10px;padding:12px;margin-top:10px;border:1px solid #355264}textarea{min-height:100px;color:white;background:#172a39}select{color:white;background:#172a39}button{background:#7ce6d0;color:#10252e;font-weight:bold}button:disabled{opacity:.5}pre{background:#172a39;padding:13px;white-space:pre-wrap;overflow-wrap:anywhere;border-radius:10px;font:15px/1.5 system-ui;min-height:120px}
</style><h1>GPOS AI</h1><small>Локальная память · Qwen · Advisory only</small>
<select id="mode"><option value="ask">Спросить AI</option><option value="db">Поиск по памяти</option><option value="source">Открыть источник</option><option value="note">Сохранить заметку</option><option value="log">Заметки браузера</option></select>
<textarea id="q" placeholder="What is the next step for LAB07 ORPHAN?"></textarea><button id="go">Выполнить</button><pre id="out">Готов к работе</pre>
<script>
const go=document.querySelector('#go'),q=document.querySelector('#q'),m=document.querySelector('#mode'),out=document.querySelector('#out');
m.onchange=()=>{q.placeholder=m.value==='source'?'1 README.md':m.value==='db'?'LAB07 ORPHAN':m.value==='note'?'Текст заметки':m.value==='log'?'Нажми Выполнить':'What is the next step for LAB07 ORPHAN?'};
go.onclick=async()=>{go.disabled=true;out.textContent='Выполняется...';try{const r=await fetch(location.pathname,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({mode:m.value,q:q.value})});out.textContent=await r.text()}catch(e){out.textContent=String(e)}finally{go.disabled=false}};
</script></html>'''
class Handler(BaseHTTPRequestHandler):
    def log_message(self,*a): pass
    def send(self,body,code=200,ctype='text/plain'):
        b=body.encode('utf-8');self.send_response(code)
        self.send_header('Content-Type',ctype+'; charset=utf-8')
        self.send_header('Content-Length',str(len(b)))
        self.send_header('Cache-Control','no-store')
        self.send_header('Referrer-Policy','no-referrer')
        self.send_header('Content-Security-Policy',"default-src 'none'; style-src 'unsafe-inline'; script-src 'unsafe-inline'; connect-src 'self'; frame-ancestors 'none'; base-uri 'none'")
        self.end_headers();self.wfile.write(b)
    def allowed(self):
        return self.path==token and self.headers.get('Host')==host
    def do_GET(self):
        if self.allowed():self.send(page,ctype='text/html')
        else:self.send('Not found',404)
    def do_POST(self):
        if not self.allowed() or self.headers.get('Origin',url)!=url:
            self.send('Not found',404);return
        try:
            n=int(self.headers.get('Content-Length','0'))
            if not 0<n<=12000: raise ValueError('Request size')
            d=json.loads(self.rfile.read(n));mode=d['mode'];q=d['q'].strip()
            if len(q)>1200: raise ValueError('Question too long')
            if mode=='note':
                if not q:raise ValueError('Empty note')
                with (R/'web_notes.jsonl').open('a') as f:
                    f.write(json.dumps(dict(time=datetime.now(timezone.utc).isoformat(),kind='OWNER_NOTE_UNREVIEWED',text=q),ensure_ascii=False)+'\n')
                self.send('SAVED OWNER_NOTE_UNREVIEWED');return
            if mode=='log':
                p=R/'web_notes.jsonl'
                self.send('\n'.join(p.read_text().splitlines()[-8:]) if p.is_file() else 'Journal empty');return
            if mode=='ask':args=['ask.py',q]
            elif mode in ('db','source'):args=['evidence.py',mode,*q.split()]
            else:raise ValueError('Unknown action')
            r=subprocess.run([sys.executable,str(R/args[0]),*args[1:]],cwd=R,capture_output=True,text=True)
            self.send((r.stdout+'\n'+r.stderr).strip() or 'No output',200 if r.returncode==0 else 400)
        except Exception as e:self.send(str(e),400)
server=HTTPServer(('127.0.0.1',0),Handler)
host='127.0.0.1:'+str(server.server_port);url='http://'+host
print('GPOS AI BROWSER:',url+token,flush=True)
if shutil.which('termux-open-url'):
    subprocess.Popen(['termux-open-url',url+token])
try:server.serve_forever()
except KeyboardInterrupt:pass
finally:server.server_close()
