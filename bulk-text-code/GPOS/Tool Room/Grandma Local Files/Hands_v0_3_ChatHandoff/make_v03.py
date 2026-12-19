from pathlib import Path
from shutil import copy2
src=Path('/mnt/data/gpos_grandma_voice_v02')
out=Path('/mnt/data/gpos_grandma_chat_handoff_v03')
for f in ('gpos_files_v1_1.py','voice_controls_v0_2.js'):
    copy2(src/f,out/f)
s=(src/'hands_panel_v0_2.py').read_text()
def patch(a,b):
    global s
    n=s.count(a)
    assert n==1,(a[:80],n)
    s=s.replace(a,b)
patch('from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer', 'from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer\nfrom http.cookies import SimpleCookie, CookieError')
patch('"""GPOS Grandma Hands — local-only on-device control panel, v0.2 voice pilot.', '"""GPOS Grandma Hands — local-only control panel, v0.3 chat handoff candidate.')
patch("MAX_INPUT = 4096", "MAX_INPUT = 4096\nHANDOFF = frozenset(('scan', 'plan', 'status', 'help', 'home'))\nCOOKIE_NAME = 'GPOSHandsV03'\nCOOKIE_PATH = '/handoff/'")
patch("Local Termux control panel v0.2 · 127.0.0.1 only", "Local Termux control panel v0.3 · 127.0.0.1 only")
patch("self.send_header('Content-Security-Policy', \"default-src 'none'; script-src 'self'; style-src 'unsafe-inline'; form-action 'self'; base-uri 'none'; frame-ancestors 'none'\")\n        self.end_headers()", "self.send_header('Content-Security-Policy', \"default-src 'none'; script-src 'self'; style-src 'unsafe-inline'; form-action 'self'; base-uri 'none'; frame-ancestors 'none'\")\n        if getattr(self, '_issue_handoff_cookie', False):\n            self.send_header('Set-Cookie', f'{COOKIE_NAME}={self.server.token}; Path={COOKIE_PATH}; HttpOnly; SameSite=Lax; Max-Age=86400')\n        self.end_headers()")
# route read-only GET before normal authenticated resource GET
patch("    def do_GET(self):\n        if self.authorized_path()", '''    def authenticated_handoff_cookie(self):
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
        if self.authorized_path()''')
# Only initial full URL with untrusted query None gives cookie; verified path. Do not create on voice.js.
patch("        try:\n            engine = load_engine()\n            self.respond(dashboard(self.server.token, engine))", "        try:\n            engine = load_engine()\n            self._issue_handoff_cookie = True\n            self.respond(dashboard(self.server.token, engine))")
patch("print('USAGE: hands_panel_v0_1.py serve')", "print('USAGE: hands_panel_v0_3.py serve')")
(out/'hands_panel_v0_3.py').write_text(s)
# Copy unchanged established regression, adjust filename only.
t=(src/'test_hands_v02_regression.py').read_text()
t=t.replace('hands_panel_v0_2.py','hands_panel_v0_3.py')
(out/'test_hands_v03_regression.py').write_text(t)
# Create v0.3 no-ZIP builder by changing v0.2 only in deployment package identity.
b=(src/'build_nozip_installer.py').read_text()
for a,z in [('hands_panel_v0_2.py','hands_panel_v0_3.py'),('Hands_v0_2','Hands_v0_3'),('v0.2 setup','v0.3 setup'),('install_v0_2_nozip.py','install_v0_3_nozip.py'),('GPOS_HANDS_VOICE_V02_ONE_PASTE_NOZIP.txt','GPOS_HANDS_CHAT_V03_ONE_PASTE_NOZIP.txt'),('GPOS_HANDS_VOICE_LOCAL_PASS','GPOS_HANDS_CHAT_LOCAL_PASS')]:
    b=b.replace(a,z)
(out/'build_nozip_installer.py').write_text(b)
print('v0.3 candidate created; new source chars:',len(s))
