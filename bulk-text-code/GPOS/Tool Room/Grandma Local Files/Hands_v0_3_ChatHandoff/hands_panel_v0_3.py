#!/data/data/com.termux/files/usr/bin/python3
"""GPOS Grandma Hands — local-only control panel, v0.3 chat handoff candidate.

No cloud, GitHub, Grandpa or remote-LAN access. No arbitrary shell actions.
Does not change original GPOS file-engine source. Android 9 Termux + stdlib only.
"""
from __future__ import annotations
import contextlib
import hashlib
import hmac
import html
import importlib.util
import io
import json
import os
from pathlib import Path
import secrets
import socket
import stat
import sys
import threading
import time
import urllib.parse
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from http.cookies import SimpleCookie, CookieError

HOST = '127.0.0.1'
PORT = 8765
HERE = Path(__file__).resolve().parent
TOOL = HERE / 'gpos_files_v1_1.py'
TOOL_SHA = 'f3f961ca253c65f66c10bf0a30297397ec1abb940aecf371447247e83172e57e'
TOKEN_FILE = HERE / '.local_session'
VOICE_SCRIPT = HERE / 'voice_controls_v0_2.js'
VOICE_SHA = 'af0ac21b2dbbd019b1a91b1d085025cf1c9a8253318a88189dd8fcf64c65c931'
ROOT = Path.home() / 'storage/shared/GPOS'
RECEIPTS = Path.home() / 'GPOS/LocalTools'
MAX_INPUT = 4096
HANDOFF = frozenset(('scan', 'plan', 'status', 'help', 'home'))
COOKIE_NAME = 'GPOSHandsV03'
COOKIE_PATH = '/handoff/'

CSS = '''
:root{color-scheme:dark}*{box-sizing:border-box}body{background:#11171c;color:#e9f1f4;font-family:system-ui,sans-serif;max-width:720px;margin:auto;padding:16px;font-size:17px}
h1{font-size:24px;margin:6px 0 12px}h2{font-size:19px}p{line-height:1.38}.card{padding:14px;border:1px solid #3d4d59;border-radius:14px;margin:12px 0;background:#1b242c}
button,select,input[type=text]{display:block;min-height:52px;width:100%;font-size:18px;padding:10px;margin:10px 0;border-radius:10px}
button{background:#d8edb3;color:#152009;font-weight:750;border:0}button.warn{background:#f0bc76;color:#251505}button.stop{background:#f7bac0;color:#30080c}select,input[type=text]{background:#29343e;color:white;border:1px solid #77848e}button:disabled{opacity:.45}
pre{white-space:pre-wrap;word-break:break-word;background:#070b0e;padding:12px;border-radius:10px;font-size:14px;max-height:340px;overflow:auto}
small,.muted{color:#bac8cf}.good{color:#b5eab5}.hold{color:#ffca9f}a{color:#c5e4fb}label{display:block;font-size:16px;margin-top:8px}summary{font-size:18px;min-height:44px;cursor:pointer}
'''

class SafetyError(Exception):
    pass


def start_token():
    if HERE.is_symlink():
        raise SafetyError('UNSAFE_INSTALL_DIRECTORY')
    if TOKEN_FILE.is_symlink():
        raise SafetyError('UNSAFE_TOKEN_LINK')
    if TOKEN_FILE.exists():
        if not TOKEN_FILE.is_file() or (TOKEN_FILE.stat().st_mode & 0o077):
            raise SafetyError('TOKEN_PERMISSIONS_UNSAFE')
        token = TOKEN_FILE.read_text(encoding='ascii').strip()
        if len(token) != 43 or any(c not in 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_' for c in token):
            raise SafetyError('INVALID_EXISTING_TOKEN')
        return token
    token = secrets.token_urlsafe(32)
    fd = os.open(TOKEN_FILE, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    with os.fdopen(fd, 'w', encoding='ascii') as out:
        out.write(token + '\n')
    return token


def load_engine():
    if TOOL.is_symlink() or not TOOL.is_file():
        raise SafetyError('MISSING_OR_LINKED_ENGINE')
    raw = TOOL.read_bytes()
    if hashlib.sha256(raw).hexdigest() != TOOL_SHA:
        raise SafetyError('ENGINE_SHA_CHANGED')
    spec = importlib.util.spec_from_file_location('gpos_local_files_immutable', str(TOOL))
    if spec is None or spec.loader is None:
        raise SafetyError('ENGINE_LOAD_FAILED')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def safe_item_list(engine):
    engine.guarded_root(ROOT)
    srcs = []
    for rel in engine.SOURCE_SHELVES:
        folder = ROOT / rel
        if folder.is_symlink() or not folder.is_dir():
            continue
        for p in sorted(folder.iterdir(), key=lambda z: z.name.casefold()):
            if len(srcs) >= 100:
                return srcs
            if p.is_symlink() or p.name.startswith('.') or not p.is_file():
                continue
            try:
                engine.require_regular(p)
                srcs.append((rel + '/' + p.name, p.stat().st_size))
            except (OSError, engine.Hold):
                continue
    return srcs


def transfer_preflight(engine, operation, source_rel, dest_rel):
    if operation not in ('copy','move'):
        raise SafetyError('ACTION_NOT_ALLOWED')
    engine.guarded_root(ROOT)
    src = engine.path_parts(ROOT, source_rel, engine.SOURCE_SHELVES)
    dst = engine.path_parts(ROOT, dest_rel, engine.DEST_SHELVES)
    if src.name != dst.name:
        raise SafetyError('NAME_MUST_BE_PRESERVED')
    if src.parent == dst.parent:
        raise SafetyError('SAME_FOLDER')
    if engine.SENSITIVE_NAME.search(src.name) or engine.SENSITIVE_NAME.search(dst.name):
        raise SafetyError('PROTECTED_ARTIFACT')
    meta = engine.require_regular(src)
    if dst.exists() or dst.is_symlink():
        raise SafetyError('DESTINATION_EXISTS')
    if dst.parent.is_symlink() or not dst.parent.is_dir():
        raise SafetyError('TARGET_FOLDER_MISSING')
    return {'operation':operation,'source':source_rel,'dest':dest_rel,
            'size':meta.st_size,'dev':meta.st_dev,'inode':meta.st_ino,
            'mtime_ns':meta.st_mtime_ns}


def escaped(s):
    return html.escape(str(s), quote=True)


def card(body):
    return '<section class="card">'+body+'</section>'


def form(token, action, label, extra='', button_class=''):
    return (f'<form method="post" action="/t/{token}/action">'
            f'<input type="hidden" name="token" value="{token}">'
            f'<input type="hidden" name="act" value="{action}">'
            + extra + f'<button class="{button_class}" type="submit">{escaped(label)}</button></form>')


def layout(token, body):
    voice = ('<section class="card" aria-label="Voice instructions">'
             '<h2>🎙️ Speak to Grandma</h2>'
             '<p>Speak once to scan folders, preview a plan, or ask for status.</p>'
             '<button id="voice-speak" type="button">🎙️ SPEAK ONE COMMAND</button>'
             '<p id="voice-status" role="status" aria-live="polite">Checking voice support…</p>'
             '<label for="voice-text">Or use keyboard voice typing</label>'
             '<input type="text" id="voice-text" placeholder="Say scan folders" autocomplete="off">'
             '<button id="voice-run" type="button">RUN READ-ONLY COMMAND</button>'
             '<button id="voice-read" type="button">🔊 READ RESULT</button>'
             '<p class="muted"><small>Voice recognition may use a browser speech provider and internet. '
             'This is not verified offline on Android 9. Spoken commands never move files, '
             'change folders, install apps or stop the service.</small></p></section>')
    page = ('<!doctype html><html lang="en"><head><meta charset="UTF-8">'
            '<meta name="viewport" content="width=device-width,initial-scale=1">'
            '<meta name="robots" content="noindex,nofollow"><title>Grandma Hands</title>'
            f'<style>{CSS}</style></head><body><h1>🍺 GPOS Grandma Hands</h1>'
            '<p class="muted">Grandma only · Offline file operations · No cloud polling</p>'
            + voice + body + f'<p><a href="/t/{token}/">Home</a></p>'
            '<p class="muted"><small>Local Termux control panel v0.3 · 127.0.0.1 only</small></p>'
            f'<script defer src="/t/{token}/voice.js"></script></body></html>')
    return page.encode('utf8')


def dashboard(token, engine):
    parts = [card('<h2>1. Inspect</h2>'
                  +form(token,'scan','SCAN GPOS folders')
                  +form(token,'plan','PREVIEW organizing Downloads'))]
    try:
        sources = safe_item_list(engine)
        files = ''.join(f'<option value="{escaped(path)}">{escaped(path)} · {size} bytes</option>' for path,size in sources)
        target_opts = ''.join(f'<option value="{escaped(t)}">{escaped(t)}</option>' for t in engine.DEST_SHELVES)
        if sources:
            fields = ('<label>Existing source file</label><select name="source" required>'+files+'</select>'
                      '<label>Destination folder (original filename preserved)</label><select name="shelf" required>'+target_opts+'</select>'
                      '<label>Operation</label><select name="operation">'
                      '<option value="copy">Copy — keep original (recommended)</option>'
                      '<option value="move">Move — delete original only after verification</option>'
                      '</select>')
            parts.append(card('<h2>2. File operation</h2><p>Nothing moves until you review and confirm.</p>'
                              +form(token,'preview','PREVIEW selected file',fields)))
        else:
            parts.append(card('<h2>2. File operation</h2><p>No eligible regular files under Downloads or Test.</p>'))
    except (engine.Hold, OSError, SafetyError) as exc:
        parts.append(card('<p class="hold">File options unavailable: '+escaped(exc)+'</p>'))
    parts.append(card('<h2>3. Local controls</h2>'
                      +form(token,'folders','Create missing approved folders','',button_class='warn')
                      +'<p><small>Folder creation is additive. It never deletes the old APK folder.</small></p>'
                      +form(token,'stop','STOP control panel','',button_class='stop')))
    return ''.join(parts)


class GrandmaServer(ThreadingHTTPServer):
    daemon_threads = True
    allow_reuse_address = True

    def __init__(self, address, handler, token):
        self.token = token
        self.pending = {}
        self.pending_lock = threading.Lock()
        super().__init__(address, handler)


class Handler(BaseHTTPRequestHandler):
    server: GrandmaServer
    def log_message(self, fmt, *args):
        # Don't record secrets, paths or browser token in log files.
        pass

    def headers_for(self, content_type, length, status=200):
        self.send_response(status)
        self.send_header('Content-Type', content_type)
        self.send_header('Content-Length', str(length))
        self.send_header('Cache-Control','no-store')
        self.send_header('Referrer-Policy','no-referrer')
        self.send_header('X-Content-Type-Options','nosniff')
        self.send_header('X-Frame-Options','DENY')
        self.send_header('Content-Security-Policy', "default-src 'none'; script-src 'self'; style-src 'unsafe-inline'; form-action 'self'; base-uri 'none'; frame-ancestors 'none'")
        if getattr(self, '_issue_handoff_cookie', False):
            self.send_header('Set-Cookie', f'{COOKIE_NAME}={self.server.token}; Path={COOKIE_PATH}; HttpOnly; SameSite=Lax; Max-Age=86400')
        self.end_headers()

    def respond(self, text, code=200):
        body = layout(self.server.token, text)
        self.headers_for('text/html; charset=utf-8', len(body), code)
        self.wfile.write(body)

    def authorized_path(self):
        if self.client_address[0] != HOST:
            return False
        return self.headers.get('Host') == f'{HOST}:{PORT}' and self.path.split('?',1)[0] in (
            f'/t/{self.server.token}/', f'/t/{self.server.token}/action', f'/t/{self.server.token}/voice.js')

    def authenticated_handoff_cookie(self):
        # Cookie is minted only by a prior authenticated local dashboard visit.
        # A URL sent through ChatGPT never contains this private credential.
        raw = self.headers.get('Cookie', '')
        if len(raw) > 1024:
            return False
        try:
            jar = SimpleCookie()
            jar.load(raw)
            value = jar[COOKIE_NAME].value if COOKIE_NAME in jar else ''
        except (CookieError, ValueError, KeyError):
            return False
        return hmac.compare_digest(value, self.server.token)

    def do_handoff(self):
        if self.client_address[0] != HOST or self.headers.get('Host') != f'{HOST}:{PORT}':
            self.send_error(404)
            return
        # A handoff link can DISPLAY a proposed command, never execute it.
        if '?' in self.path:
            self.send_error(404)
            return
        parts = self.path.split('/')
        if len(parts) != 3 or parts[:2] != ['', 'handoff'] or parts[2] not in HANDOFF:
            self.send_error(404)
            return
        if not self.authenticated_handoff_cookie():
            # Do not disclose private token, file names or installed source.
            body = (b'GPOS Hands not paired in this browser. '
                    b'Open the private local Hands page once from Termux. '
                    b'No command was executed.')
            self.headers_for('text/plain; charset=utf-8', len(body), 403)
            self.wfile.write(body)
            return
        name = parts[2]
        if name in ('scan','plan'):
            caption = ('Read-only folder inventory' if name == 'scan' else
                       'Read-only organizing proposal')
            # Reuse existing token-protected POST handler, no new execution authority.
            body = card('<h2>GPOS Command Card</h2>'
                        '<p>Requested from ChatGPT: <strong>'+escaped(caption)+'</strong>.</p>'
                        '<p>Check the action. Nothing runs from opening this link.</p>'
                        +form(self.server.token, name, 'RUN '+name.upper()+' (READ ONLY)'))
        else:
            description = {
                'status':'Local Hands control page is responding. No file operation performed.',
                'help':'Supported: SCAN and PLAN. Moving, deleting, installing and signing are excluded.',
                'home':'Open local Hands using the Home link below.'
            }[name]
            body = card('<h2>GPOS Command Card</h2><p>'+escaped(description)+'</p>')
        self.respond(body)

    def do_GET(self):
        if self.path.startswith('/handoff/'):
            return self.do_handoff()
        if self.authorized_path() and self.path == f'/t/{self.server.token}/voice.js':
            if VOICE_SCRIPT.is_symlink() or not VOICE_SCRIPT.is_file():
                self.send_error(503)
                return
            data = VOICE_SCRIPT.read_bytes()
            if hashlib.sha256(data).hexdigest() != VOICE_SHA:
                self.send_error(503)
                return
            self.headers_for('application/javascript; charset=utf-8',len(data))
            self.wfile.write(data)
            return
        if not self.authorized_path() or self.path.split('?',1)[0] != f'/t/{self.server.token}/':
            self.send_error(404)
            return
        try:
            engine = load_engine()
            self._issue_handoff_cookie = True
            self.respond(dashboard(self.server.token, engine))
        except (SafetyError, OSError) as exc:
            self.respond(card('<p class="hold">HOLD: '+escaped(exc)+'</p>'), 503)

    def do_POST(self):
        if not self.authorized_path() or self.path != f'/t/{self.server.token}/action':
            self.send_error(404)
            return
        origin = self.headers.get('Origin')
        referer = self.headers.get('Referer')
        # Only same-origin browser form submissions; no outside-site CSRF.
        base = f'http://{HOST}:{PORT}'
        if origin and origin != base:
            self.send_error(403)
            return
        if not origin and (not referer or not referer.startswith(base+f'/t/{self.server.token}/')):
            self.send_error(403)
            return
        if self.headers.get('Content-Type','').split(';')[0].strip().lower() != 'application/x-www-form-urlencoded':
            self.send_error(415)
            return
        try:
            length = int(self.headers.get('Content-Length','0'))
            if not (1 <= length <= MAX_INPUT):
                self.send_error(413)
                return
            params = urllib.parse.parse_qs(self.rfile.read(length).decode('utf-8'), strict_parsing=True, max_num_fields=12)
            if not all(len(v)==1 for v in params.values()):
                raise SafetyError('DUPLICATE_INPUT')
            inp = {k:v[0] for k,v in params.items()}
            if not hmac.compare_digest(inp.get('token',''), self.server.token):
                self.send_error(403)
                return
            action = inp.get('act','')
            engine = load_engine()
            if action in ('scan','plan','folders'):
                out = io.StringIO()
                with contextlib.redirect_stdout(out):
                    if action == 'scan': engine.scan(ROOT,RECEIPTS)
                    elif action == 'plan': engine.plan(ROOT,RECEIPTS)
                    else: engine.folders(ROOT,RECEIPTS)
                payload = out.getvalue()
                extra = ''
                if action == 'scan':
                    # Display a bounded file list, not only counts, when requested.
                    named=[]
                    for src,sz in safe_item_list(engine):
                        named.append(src+' · '+str(sz)+' bytes')
                    extra = '<h2>Eligible files</h2><pre>'+escaped('\n'.join(named) or '(none)')+'</pre>'
                self.respond(card(f'<p class="good">{escaped(action.upper())} COMPLETE</p><pre>{escaped(payload)}</pre>'+extra))
                return
            if action == 'preview':
                source = inp.get('source','')
                shelf = inp.get('shelf','')
                operation = inp.get('operation','')
                if shelf not in engine.DEST_SHELVES or source not in [p for p,_ in safe_item_list(engine)]:
                    raise SafetyError('INVALID_FILE_SELECTION')
                src = engine.path_parts(ROOT,source,engine.SOURCE_SHELVES)
                dest = shelf+'/'+src.name
                info = transfer_preflight(engine,operation,source,dest)
                nonce=secrets.token_urlsafe(24)
                with self.server.pending_lock:
                    self.server.pending.clear()
                    self.server.pending[nonce]=(time.monotonic()+180,info)
                extra = '<input type="hidden" name="nonce" value="'+escaped(nonce)+'">'
                detail = ('<h2>Review before changing files</h2><pre>'
                          +escaped(json.dumps({'operation':operation,'source':source,'destination':dest,'bytes':info['size']},indent=2))
                          +'</pre><p class="hold">This is your final action confirmation. No automatic cleanup or overwrites.</p>')
                self.respond(card(detail+form(self.server.token,'confirm','CONFIRM '+operation.upper(),extra,'warn')))
                return
            if action == 'confirm':
                nonce = inp.get('nonce','')
                with self.server.pending_lock:
                    v = self.server.pending.pop(nonce, None)
                if v is None:
                    raise SafetyError('EXPIRED_OR_REPLAYED_CONFIRMATION')
                expires, info = v
                if time.monotonic() > expires:
                    raise SafetyError('CONFIRMATION_EXPIRED')
                fresh = transfer_preflight(engine, info['operation'],info['source'],info['dest'])
                if fresh != info:
                    raise SafetyError('FILE_CHANGED_AFTER_PREVIEW')
                out = io.StringIO()
                with contextlib.redirect_stdout(out):
                    engine.transfer(ROOT,RECEIPTS,info['source'],info['dest'],info['operation']=='move')
                self.respond(card('<p class="good">VERIFIED '+escaped(info['operation'].upper())+' COMPLETE</p><pre>'+escaped(out.getvalue())+'</pre>'))
                return
            if action == 'stop':
                self.respond(card('<p>Local control stopped. Original files preserved.</p>'))
                threading.Thread(target=self.server.shutdown,daemon=True).start()
                return
            raise SafetyError('UNKNOWN_ACTION')
        except (ValueError, UnicodeDecodeError, KeyError) as exc:
            self.respond(card('<p class="hold">HOLD: BAD_REQUEST</p>'), 400)
        except Exception as exc:
            # Fail closed without an exception traceback, private file content or credentials.
            if isinstance(exc, (SafetyError, OSError)) or exc.__class__.__name__ == 'Hold':
                why = str(exc)
            else:
                why = 'INTERNAL_CHECK_FAILED'
            self.respond(card('<p class="hold">HOLD: '+escaped(why)+'</p>'), 409)


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv != ['serve']:
        print('USAGE: hands_panel_v0_3.py serve')
        return 2
    try:
        load_engine().guarded_root(ROOT)
        if VOICE_SCRIPT.is_symlink() or hashlib.sha256(VOICE_SCRIPT.read_bytes()).hexdigest() != VOICE_SHA:
            raise SafetyError('VOICE_SCRIPT_PIN')
        token=start_token()
        with GrandmaServer((HOST,PORT), Handler,token) as server:
            url=f'http://{HOST}:{PORT}/t/{token}/'
            print('GPOS_HANDS_LOCAL_READY=YES', flush=True)
            print('GPOS_HANDS_BROWSER_URL='+url,flush=True)
            server.serve_forever(poll_interval=0.2)
        print('GPOS_HANDS_LOCAL_STOPPED',flush=True)
        return 0
    except (OSError,SafetyError) as e:
        print('GPOS_HANDS_HOLD='+str(e),file=sys.stderr)
        return 40

if __name__=='__main__':
    sys.exit(main())
