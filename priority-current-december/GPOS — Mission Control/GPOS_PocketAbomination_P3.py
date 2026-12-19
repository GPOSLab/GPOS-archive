#!/usr/bin/env python3
"""GPOS Pocket Abomination P3 — isolated localhost transport and unsigned bake."""
import os, re, json, time, socket, secrets, tempfile, subprocess, shutil, hashlib, threading, zipfile, struct, urllib.request
from pathlib import Path
from http.server import BaseHTTPRequestHandler, HTTPServer
L=Path.home()/"GPOS/LilBaker"
REG="gradle/verification-metadata.xml"
PIN="227c2c75c23db1e31cf5c9dd9a4d5b551b0af296dfd3ed2b06ef1f7f967dce26"
P1="65e7b51f7c783d6abf253382b77d7287c56e00ad1eca0f97436b8c316e0576be"
MODEL="gpos-pocket-lab03"
PORT=18093
PKG='com.gpos.pocketabomination'
CORE='package com.gpos.pocketabomination;\nimport java.util.Locale;\nimport java.util.regex.Pattern;\npublic final class GoldenCore {\n    public interface Memory { String read(); }\n    public interface Brain { String suggest(String drink); }\n    public enum Route { FACT, UNKNOWN, HOLD, AI }\n    public static final class Result {\n        public final Route route; public final String text;\n        Result(Route route,String text){this.route=route;this.text=text;}\n    }\n    private static Result out(Route r,String s){return new Result(r,s);}\n    public static Result dispatch(String request,Memory mem,Brain brain){\n        boolean fact="What does Alex prefer?".equals(request);\n        boolean creative="Suggest a quiet evening for Alex.".equals(request);\n        if(!fact&&!creative)return out(Route.HOLD,"Unsupported or ambiguous request");\n        String drink;\n        try {drink=mem.read();} catch(RuntimeException e){return out(Route.HOLD,"Database error");}\n        if(drink==null)return out(Route.UNKNOWN,"DRINK=UNKNOWN; MUSIC=UNKNOWN");\n        if(!"Tea".equals(drink)&&!"Coffee".equals(drink))return out(Route.HOLD,"Invalid memory");\n        if(fact)return out(Route.FACT,"DRINK="+drink+"; MUSIC=Jazz");\n        try {\n            String reply=brain.suggest(drink);\n            return acceptable(reply,drink)?out(Route.AI,reply):out(Route.HOLD,"Response quality check failed");\n        } catch(RuntimeException e){return out(Route.HOLD,"AI unavailable");}\n    }\n    public static boolean acceptable(String reply,String drink){\n        if(reply==null||(!"Tea".equals(drink)&&!"Coffee".equals(drink)))return false;\n        String s=reply.trim().toLowerCase(Locale.ROOT);\n        if(!s.startsWith("alex,")||s.contains("address alex")||s.contains("suggest a quiet evening")||s.contains("both preferences"))return false;\n        String d=drink.toLowerCase(Locale.ROOT),other=d.equals("tea")?"coffee":"tea";\n        return word(s,d)&&word(s,"jazz")&&!word(s,other)&&s.matches("(?s).*\\\\b(quiet|relax|relaxing|cozy|calm)\\\\b.*")&&s.length()<=320;\n    }\n    private static boolean word(String s,String w){return Pattern.compile("\\\\b"+w+"\\\\b").matcher(s).find();}\n}\n'
CASES='package com.gpos.pocketabomination;\nimport static com.gpos.pocketabomination.GoldenCore.Route.*;\npublic final class GoldenCases {\n    public static final String FACT="What does Alex prefer?", CHAT="Suggest a quiet evening for Alex.";\n    public static final String ECHO="Address Alex by name.\\nSuggest a quiet evening using both preferences: **drinking tea and listening to jazz**.";\n    static final class Spy implements GoldenCore.Brain {\n        int calls; String answer; boolean fail;\n        Spy(String a){answer=a;}\n        public String suggest(String d){calls++;if(fail)throw new IllegalStateException();return answer;}\n    }\n    static void check(boolean b){if(!b)throw new AssertionError("case failed");}\n    static void run(String q, GoldenCore.Memory m, Spy s, GoldenCore.Route expected,int calls,String exact){\n        GoldenCore.Result r=GoldenCore.dispatch(q,m,s);\n        check(r.route==expected);check(s.calls==calls);if(exact!=null)check(exact.equals(r.text));\n    }\n    static Spy good(){return new Spy("Alex, let\'s enjoy a quiet evening with tea and jazz.");}\n    public static void test(int n){\n        switch(n){\n        case 1:run(FACT,()->"Tea",good(),FACT_ROUTE(),0,"DRINK=Tea; MUSIC=Jazz");break;\n        case 2:run(FACT,()->null,good(),UNKNOWN,0,"DRINK=UNKNOWN; MUSIC=UNKNOWN");break;\n        case 3:run(FACT,()->"Coffee",good(),FACT_ROUTE(),0,"DRINK=Coffee; MUSIC=Jazz");break;\n        case 4:run(FACT,()->"",good(),HOLD,0,null);break;\n        case 5:run("Tell me everything.",()->"Tea",good(),HOLD,0,null);break;\n        case 6:run(FACT+" "+CHAT,()->"Tea",good(),HOLD,0,null);break;\n        case 7:run(CHAT,()->null,good(),UNKNOWN,0,null);break;\n        case 8:run(FACT,()->{throw new IllegalStateException();},good(),HOLD,0,null);break;\n        case 9:run(CHAT,()->"Tea",good(),AI,1,"Alex, let\'s enjoy a quiet evening with tea and jazz.");break;\n        case 10:run(CHAT,()->"Tea",new Spy(ECHO),HOLD,1,null);break;\n        case 11:run(CHAT,()->"Tea",new Spy("Alex, enjoy a quiet evening with coffee and jazz."),HOLD,1,null);break;\n        case 12:Spy s=good();s.fail=true;run(CHAT,()->"Tea",s,HOLD,1,null);break;\n        case 13:run(CHAT,()->"Tea",new Spy("Alex, let\'s have tea and jazz at a loud concert."),HOLD,1,null);break;\n        default:throw new AssertionError();\n        }\n    }\n    private static GoldenCore.Route FACT_ROUTE(){return GoldenCore.Route.FACT;}\n    public static void main(String[] args){for(int i=1;i<=13;i++){test(i);System.out.println("CASE "+i+" PASS");}System.out.println("CORE 13/13 PASS");}\n}\n'
P2_UI='package com.gpos.pocketabomination\n\nimport android.os.Bundle\nimport androidx.activity.ComponentActivity\nimport androidx.activity.compose.setContent\nimport androidx.compose.foundation.layout.*\nimport androidx.compose.foundation.rememberScrollState\nimport androidx.compose.foundation.verticalScroll\nimport androidx.compose.material3.*\nimport androidx.compose.runtime.*\nimport androidx.compose.ui.Modifier\nimport androidx.compose.ui.unit.dp\nimport androidx.room.Room\n\nclass MainActivity : ComponentActivity() {\n    override fun onCreate(savedInstanceState: Bundle?) {\n        super.onCreate(savedInstanceState)\n        setContent {\n            MaterialTheme {\n                var result by remember { mutableStateOf("No test run") }\n                var busy by remember { mutableStateOf(false) }\n                fun runLab(action: String) {\n                    busy = true\n                    Thread {\n                        val output = try {\n                            val db = Room.databaseBuilder(applicationContext,\n                                MemoryDb::class.java, "pocket_lab02.db").build()\n                            try {\n                                val dao = db.memory()\n                                when (action) {\n                                    "Tea", "Coffee" -> { dao.save(MemoryItem(1, action)); "Saved: $action" }\n                                    "Clear" -> { dao.clear(); "Memory cleared" }\n                                    else -> {\n                                        var calls = 0\n                                        val request = if(action == "Fact") "What does Alex prefer?"\n                                            else "Suggest a quiet evening for Alex."\n                                        val r = GoldenCore.dispatch(request, { dao.recall(1) }, { drink ->\n                                            calls++\n                                            if(action == "Echo") "Address Alex by name.\\nSuggest a quiet evening using both preferences: **drinking tea and listening to jazz**."\n                                            else "Alex, let\'s enjoy a quiet evening with ${drink.lowercase()} and jazz."\n                                        })\n                                        "${r.route}: ${r.text}\\nSimulated brain calls: $calls"\n                                    }\n                                }\n                            } finally { db.close() }\n                        } catch(e: Exception) { "HOLD: local operation failed" }\n                        runOnUiThread { if(!isDestroyed) { result = output; busy = false } }\n                    }.start()\n                }\n                Surface(modifier = Modifier.fillMaxSize()) {\n                    Column(Modifier.statusBarsPadding().navigationBarsPadding().verticalScroll(rememberScrollState()).padding(20.dp), verticalArrangement=Arrangement.spacedBy(8.dp)) {\n                        Text("POCKET ABOMINATION", style=MaterialTheme.typography.headlineSmall)\n                        Text("P2 • Native routing lab")\n                        Text("Fictional profile: Alex / Jazz. AI is simulated; no network.")\n                        HorizontalDivider()\n                        listOf("Tea" to "Save tea", "Coffee" to "Save coffee", "Clear" to "Clear memory", "Fact" to "Read preference", "Chat" to "Test simulated conversation", "Echo" to "Test rejected instruction echo").forEach { (action, label) ->\n                            Button(onClick={runLab(action)},enabled=!busy,modifier=Modifier.fillMaxWidth()) { Text(label) }\n                        }\n                        Text(if(busy) "Working…" else result)\n                    }\n                }\n            }\n        }\n    }\n}\n'
CLIENT='package com.gpos.pocketabomination;\nimport java.io.*;\nimport java.net.*;\nimport java.nio.charset.StandardCharsets;\nimport java.util.*;\nimport java.util.regex.Pattern;\n\n/** Narrow lab adapter: fixed endpoint, fixed model, fictional Tea/Coffee fixture only. */\npublic final class QwenClient implements GoldenCore.Brain {\n    static final String MODEL="gpos-pocket-lab03";\n    static final int LIMIT=32768;\n    private final String token;\n    public int attempts, validReplies;\n    public String lastFailure="";\n    public QwenClient(String token){\n        if(token==null||!token.matches("[a-f0-9]{32}"))throw new IllegalArgumentException("Invalid lab key");\n        this.token=token;\n    }\n    public String suggest(String drink){\n        if(!"Tea".equals(drink)&&!"Coffee".equals(drink))throw new IllegalArgumentException("Invalid fixture");\n        attempts++; lastFailure="";\n        HttpURLConnection c=null;\n        try {\n            c=(HttpURLConnection)new URL("http://127.0.0.1:18093/v1/chat/completions").openConnection(Proxy.NO_PROXY);\n            c.setInstanceFollowRedirects(false);c.setUseCaches(false);\n            c.setConnectTimeout(3000);c.setReadTimeout(30000);c.setRequestMethod("POST");c.setDoOutput(true);\n            c.setRequestProperty("Authorization","Bearer "+token);\n            c.setRequestProperty("Content-Type","application/json");c.setRequestProperty("Accept-Encoding","identity");\n            c.setRequestProperty("Connection","close");\n            String body="{\\"model\\":\\""+MODEL+"\\",\\"messages\\":[{\\"role\\":\\"system\\",\\"content\\":\\"You are a friendly assistant. Alex likes "+drink+" and jazz. Speak directly to Alex.\\"},{\\"role\\":\\"user\\",\\"content\\":\\"Write one short friendly sentence beginning with Alex, suggesting a quiet evening with both preferences. /no_think\\"}],\\"temperature\\":0,\\"seed\\":42,\\"max_tokens\\":100,\\"stream\\":false}";\n            byte[] bytes=body.getBytes(StandardCharsets.UTF_8);c.setFixedLengthStreamingMode(bytes.length);\n            long start=System.nanoTime();\n            try(OutputStream o=c.getOutputStream()){o.write(bytes);}\n            int status=c.getResponseCode();if(status!=200)throw new IOException("HTTP "+status);\n            String ct=c.getContentType();if(ct==null||!ct.toLowerCase(Locale.ROOT).startsWith("application/json"))throw new IOException("Content type");\n            int length=c.getContentLength();if(length>LIMIT)throw new IOException("Body too large");\n            ByteArrayOutputStream out=new ByteArrayOutputStream();\n            try(InputStream in=c.getInputStream()){\n                byte[] buf=new byte[1024];int n;\n                while((n=in.read(buf))!=-1){\n                    if(out.size()+n>LIMIT)throw new IOException("Body too large");\n                    if(System.nanoTime()-start>35000000000L)throw new IOException("Response deadline");\n                    out.write(buf,0,n);\n                }\n            }\n            String text=decode(new String(out.toByteArray(),StandardCharsets.UTF_8));\n            validReplies++;return text;\n        } catch(Exception e){\n            lastFailure=e instanceof IOException?e.getMessage():"Invalid response";\n            throw new IllegalStateException("Local AI response rejected");\n        } finally {if(c!=null)c.disconnect();}\n    }\n    static String decode(String raw) throws IOException {\n        Object v=new Json(raw).parse();Map<?,?> m=object(v);\n        if(!MODEL.equals(m.get("model"))||!"chat.completion".equals(m.get("object")))throw new IOException("Model or object mismatch");\n        Object a=m.get("choices");if(!(a instanceof List)||((List<?>)a).size()!=1)throw new IOException("Choice count");\n        Map<?,?> choice=object(((List<?>)a).get(0));\n        if(!"stop".equals(choice.get("finish_reason")))throw new IOException("Incomplete response");\n        Map<?,?> msg=object(choice.get("message"));Object t=msg.get("content");\n        if(!"assistant".equals(msg.get("role"))||!(t instanceof String)||((String)t).trim().isEmpty())throw new IOException("Invalid message");\n        return (String)t;\n    }\n    static Map<?,?> object(Object v)throws IOException{if(!(v instanceof Map))throw new IOException("Expected object");return (Map<?,?>)v;}\n    // Small bounded JSON reader for identical Android and JVM tests; no external parser dependency.\n    private static final class Json {\n        final String s;int p;Json(String s){this.s=s;}\n        IOException bad(){return new IOException("Malformed JSON");}\n        void ws(){while(p<s.length()&&" \\t\\r\\n".indexOf(s.charAt(p))>=0)p++;}\n        boolean take(char c){ws();if(p<s.length()&&s.charAt(p)==c){p++;return true;}return false;}\n        void require(char c)throws IOException{if(!take(c))throw bad();}\n        Object parse()throws IOException{if(s.length()>LIMIT)throw bad();Object v=value(0);ws();if(p!=s.length())throw bad();return v;}\n        Object value(int d)throws IOException{\n            ws();if(d>20||p>=s.length())throw bad();char c=s.charAt(p);\n            if(c==\'"\')return string();\n            if(c==\'{\'){p++;Map<String,Object> m=new LinkedHashMap<>();if(take(\'}\'))return m;do{ws();String k=string();require(\':\');if(m.containsKey(k))throw bad();m.put(k,value(d+1));}while(take(\',\'));require(\'}\');return m;}\n            if(c==\'[\'){p++;List<Object> a=new ArrayList<>();if(take(\']\'))return a;do{a.add(value(d+1));}while(take(\',\'));require(\']\');return a;}\n            for(String k:new String[]{"true","false","null"})if(s.startsWith(k,p)){p+=k.length();return k.equals("null")?null:Boolean.valueOf(k);}\n            int start=p;while(p<s.length()&&"0123456789+-.eE".indexOf(s.charAt(p))>=0)p++;\n            String num=s.substring(start,p);if(!Pattern.matches("-?(0|[1-9][0-9]*)(\\\\.[0-9]+)?([eE][+-]?[0-9]+)?",num))throw bad();return num.length(); // Numeric values are unused; type remains non-string.\n        }\n        String string()throws IOException{\n            if(p>=s.length()||s.charAt(p++)!=\'"\')throw bad();StringBuilder b=new StringBuilder();\n            while(p<s.length()){char c=s.charAt(p++);if(c==\'"\')return b.toString();if(c<32)throw bad();if(c!=\'\\\\\'){b.append(c);continue;}\n                if(p>=s.length())throw bad();c=s.charAt(p++);\n                switch(c){case \'"\':case \'\\\\\':case \'/\':b.append(c);break;case \'b\':b.append(\'\\b\');break;case \'f\':b.append(\'\\f\');break;case \'n\':b.append(\'\\n\');break;case \'r\':b.append(\'\\r\');break;case \'t\':b.append(\'\\t\');break;\n                case \'u\':if(p+4>s.length())throw bad();int code=0;for(int i=0;i<4;i++){int x=Character.digit(s.charAt(p++),16);if(x<0)throw bad();code=code*16+x;}b.append((char)code);break;default:throw bad();}\n            }throw bad();\n        }\n    }\n}\n'
PROBE='package com.gpos.pocketabomination;\nimport java.io.*;\npublic final class Probe {\n    private static final String FACT="What does Alex prefer?", CHAT="Suggest a quiet evening for Alex.";\n    static void check(boolean b,String s){if(!b)throw new AssertionError(s);}\n    public static void main(String[] args)throws Exception{\n        String key=new BufferedReader(new InputStreamReader(System.in)).readLine();\n        QwenClient q=new QwenClient(key);\n        GoldenCore.Result r=GoldenCore.dispatch(FACT,()->"Tea",q);\n        check(r.route==GoldenCore.Route.FACT&&q.attempts==0,"fact path");\n        r=GoldenCore.dispatch(CHAT,()->null,q);\n        check(r.route==GoldenCore.Route.UNKNOWN&&q.attempts==0,"unknown path");\n        System.out.println("ZERO_CALL_ROUTES_PASS");\n        if(args[0].equals("live")){\n            long start=System.nanoTime();r=GoldenCore.dispatch(CHAT,()->"Tea",q);\n            System.out.printf(java.util.Locale.ROOT,"LIVE_SECONDS=%.2f%n",(System.nanoTime()-start)/1e9);\n            System.out.println("LIVE_CALLS="+q.attempts);System.out.println("LIVE_VALID_COMPLETIONS="+q.validReplies);\n            System.out.println("LIVE_ROUTE="+r.route);System.out.println("LIVE_TEXT="+r.text);\n            if(q.validReplies==0)System.out.println("LIVE_TRANSPORT_HOLD="+q.lastFailure);\n            check(q.attempts==1&&q.validReplies==1,"real transport");\n            return;\n        }\n        String[] labels={"GOOD","ECHO","WRONG_MODEL","MALFORMED","INCOMPLETE","REDIRECT","OVERSIZE","AUTH_FAILURE","WRONG_ROLE","DUPLICATE_JSON"};\n        for(int i=0;i<labels.length;i++){\n            int before=q.validReplies;r=GoldenCore.dispatch(CHAT,()->"Tea",q);\n            check(q.attempts==i+1,labels[i]+" call count");\n            check(r.route==(i==0?GoldenCore.Route.AI:GoldenCore.Route.HOLD),labels[i]+" route");\n            check(q.validReplies-before==(i<2?1:0),labels[i]+" protocol");\n            System.out.println(labels[i]+" PASS");\n        }\n        System.out.println("HTTP_MOCK_10_PASS");\n    }\n}\n'
UI='package com.gpos.pocketabomination\n\nimport android.os.Bundle\nimport androidx.activity.ComponentActivity\nimport androidx.activity.compose.setContent\nimport androidx.compose.foundation.layout.*\nimport androidx.compose.foundation.rememberScrollState\nimport androidx.compose.foundation.verticalScroll\nimport androidx.compose.material3.*\nimport androidx.compose.runtime.*\nimport androidx.compose.ui.Modifier\nimport androidx.compose.ui.unit.dp\nimport androidx.compose.ui.text.input.PasswordVisualTransformation\nimport androidx.room.Room\n\nclass MainActivity : ComponentActivity() {\n    override fun onCreate(savedInstanceState: Bundle?) {\n        super.onCreate(savedInstanceState)\n        setContent {\n            MaterialTheme {\n                var result by remember { mutableStateOf("No test run") }\n                var busy by remember { mutableStateOf(false) }\n                var key by remember { mutableStateOf("") }\n                fun runLab(action: String) {\n                    busy = true\n                    val sessionKey = key\n                    Thread {\n                        val output = try {\n                            val db = Room.databaseBuilder(applicationContext,\n                                MemoryDb::class.java, "pocket_lab03.db").build()\n                            try {\n                                val dao = db.memory()\n                                when (action) {\n                                    "Tea", "Coffee" -> { dao.save(MemoryItem(1, action)); "Saved: $action" }\n                                    "Clear" -> { dao.clear(); "Memory cleared" }\n                                    else -> {\n                                        var calls = 0\n                                        var client: QwenClient? = null\n                                        val request = if(action == "Fact") "What does Alex prefer?"\n                                            else "Suggest a quiet evening for Alex."\n                                        val r = GoldenCore.dispatch(request, { dao.recall(1) }, { drink ->\n                                            val q = QwenClient(sessionKey)\n                                            client = q\n                                            calls++\n                                            q.suggest(drink)\n                                        })\n                                        "${r.route}: ${r.text}\\nAI calls attempted: $calls\\nValid completions: ${client?.validReplies ?: 0}"\n                                    }\n                                }\n                            } finally { db.close() }\n                        } catch(e: Exception) { "HOLD: local operation failed" }\n                        runOnUiThread { if(!isDestroyed) { result = output; busy = false } }\n                    }.start()\n                }\n                Surface(modifier = Modifier.fillMaxSize()) {\n                    Column(Modifier.statusBarsPadding().navigationBarsPadding().verticalScroll(rememberScrollState()).padding(20.dp), verticalArrangement=Arrangement.spacedBy(8.dp)) {\n                        Text("POCKET ABOMINATION", style=MaterialTheme.typography.headlineSmall)\n                        Text("P3 • Local AI connection lab")\n                        Text("Fictional profile: Alex / Jazz. Qwen requires a running authenticated local lab server.")\n                        HorizontalDivider()\n                        OutlinedTextField(value=key,onValueChange={key=it.take(32)},label={Text("Temporary lab key")},visualTransformation=PasswordVisualTransformation(),singleLine=true,enabled=!busy,modifier=Modifier.fillMaxWidth())\n                        listOf("Tea" to "Save tea", "Coffee" to "Save coffee", "Clear" to "Clear memory", "Fact" to "Read preference", "Chat" to "Ask local Qwen").forEach { (action, label) ->\n                            Button(onClick={runLab(action)},enabled=!busy,modifier=Modifier.fillMaxWidth()) { Text(label) }\n                        }\n                        Text(if(busy) "Working…" else result)\n                    }\n                }\n            }\n        }\n    }\n}\n'

def sha(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def need(ok,msg):
    if not ok:raise RuntimeError(msg)
def emit(*args):print(*args,flush=True)
def run(args,log,cwd,env=None,secret=None,timeout=120):
    r=subprocess.run(args,cwd=cwd,env=env,input=None if secret is None else secret+'\n',text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,timeout=timeout)
    out=r.stdout.replace(secret,'[REDACTED]') if secret else r.stdout
    log.write_text(out)
    emit('\n'.join(out.splitlines()[-18:]))
    return r.returncode,out

def mock_test(classes,D):
    key=secrets.token_hex(16); seen=[]; errors=[]
    good="Alex, enjoy a quiet evening with tea and jazz."
    echo="Address Alex by name.\nSuggest a quiet evening using both preferences: **drinking tea and listening to jazz**."
    def response(content=good,model=MODEL,finish="stop",role="assistant"):
        return json.dumps({"object":"chat.completion","model":model,"choices":[{"finish_reason":finish,"message":{"role":role,"content":content}}]}).encode()
    specimens=[(200,response()),(200,response(echo)),(200,response(model='wrong')),(200,b'{broken'),(200,response(finish='length')),(302,b''),(200,b'x'*33000),(401,b'{}'),(200,response(role='user')),(200,response().replace(b'"model":',b'"model":"other","model":',1))]
    class Handler(BaseHTTPRequestHandler):
        def log_message(self,*a):pass
        def do_POST(self):
            idx=len(seen);seen.append(self.path)
            try:
                assert self.path=='/v1/chat/completions'
                assert self.headers.get('Authorization')=='Bearer '+key
                size=int(self.headers['Content-Length']);assert 0<size<4096
                req=json.loads(self.rfile.read(size));assert req['model']==MODEL and req['stream'] is False
                assert req['max_tokens']==100 and req['messages'][0]['role']=='system' and 'Tea' in req['messages'][0]['content']
                assert len(req['messages'])==2 and req['messages'][1]['role']=='user'
                status,data=specimens[idx]
                self.send_response(status);self.send_header('Content-Type','application/json');self.send_header('Content-Length',str(len(data)))
                if status==302:self.send_header('Location','http://127.0.0.1:18093/redirect-forbidden')
                self.end_headers()
                try:self.wfile.write(data)
                except (BrokenPipeError,ConnectionResetError):pass
            except Exception as e:
                errors.append(type(e).__name__);self.send_error(500)
        def do_GET(self):
            seen.append(self.path);errors.append('Unexpected GET');self.send_error(500)
    class Server(HTTPServer):allow_reuse_address=True
    server=Server(('127.0.0.1',PORT),Handler)
    thread=threading.Thread(target=server.serve_forever,daemon=True);thread.start()
    try:
        rc,out=run(['java','-cp',str(classes),PKG+'.Probe','mock'],D/'http-mock.log',D,secret=key,timeout=90)
        need(rc==0 and 'HTTP_MOCK_10_PASS' in out and len(seen)==10 and not errors,'mock HTTP contract')
    finally:
        server.shutdown();server.server_close();thread.join()
    emit('MOCK HTTP: 10/10; exact POST count=10; no redirect followed')

def live_test(classes,D,M):
    helptext=subprocess.run(['llama-server','--help'],capture_output=True,text=True,timeout=30)
    opts=helptext.stdout+helptext.stderr
    need(re.search(r'(?<![\w-])--alias(?![\w-])',opts),'server alias option absent')
    key=secrets.token_hex(16);keyfile=D/'temporary.key'
    if '--api-key-file' in opts:
        fd=os.open(keyfile,os.O_CREAT|os.O_EXCL|os.O_WRONLY,0o600)
        with os.fdopen(fd,'w') as f:f.write(key+'\n')
        auth=['--api-key-file',str(keyfile)]
    else:
        need(re.search(r'(?<![\w-])--api-key(?![\w-])',opts),'server API-key option absent')
        auth=['--api-key',key]
    http=urllib.request.build_opener(urllib.request.ProxyHandler({}))
    p=None
    try:
        with (D/'server.log').open('w') as log:
            p=subprocess.Popen(['llama-server','-m',str(M),'-c','512','-t','2','-np','1','--host','127.0.0.1','--port',str(PORT),'--alias',MODEL]+auth,stdout=log,stderr=log)
            emit('=== STARTING REAL QWEN ===')
            for _ in range(60):
                need(p.poll() is None,'Qwen server stopped')
                try:
                    req=urllib.request.Request('http://127.0.0.1:18093/health',headers={'Authorization':'Bearer '+key})
                    with http.open(req,timeout=1) as r:
                        if json.load(r).get('status')=='ok':break
                except Exception:time.sleep(1)
            else:raise RuntimeError('Qwen readiness timeout')
            emit('REAL QWEN READY')
            rc,out=run(['java','-cp',str(classes),PKG+'.Probe','live'],D/'live.log',D,secret=key,timeout=85)
            need(rc==0 and 'LIVE_VALID_COMPLETIONS=1' in out and 'LIVE_CALLS=1' in out,'live HTTP transport not qualified')
            match=re.search(r'^LIVE_ROUTE=(AI|HOLD)$',out,re.M);need(match,'live route absent')
            route=match.group(1)
    finally:
        if p is not None and p.poll() is None:
            p.terminate()
            try:p.wait(timeout=10)
            except subprocess.TimeoutExpired:p.kill();p.wait()
        keyfile.unlink(missing_ok=True)
        if (D/'server.log').exists():
            text=(D/'server.log').read_text(errors='replace');(D/'server.log').write_text(text.replace(key,'[REDACTED]'))
        emit('OWNED SERVER STOPPED:',p is not None and p.poll() is not None)
    return route

def dexcheck(apk):
    classes=set()
    with zipfile.ZipFile(apk) as z:
        need(z.testzip() is None,'APK CRC')
        need('AndroidManifest.xml' in z.namelist(),'manifest missing')
        for n in z.namelist():
            if not re.fullmatch(r'classes(?:[0-9]+)?\.dex',n):continue
            b=z.read(n);need(b[:4]==b'dex\n','DEX format');u=lambda p:struct.unpack_from('<I',b,p)[0]
            sc,so,tc,to=struct.unpack_from('<4I',b,56);cc,co=struct.unpack_from('<2I',b,96)
            for i in range(cc):
                ti=u(co+32*i);need(ti<tc,'DEX type');si=u(to+4*ti);need(si<sc,'DEX string');p=u(so+4*si)
                while b[p]&128:p+=1
                p+=1;classes.add(b[p:b.index(b'\0',p)].decode('ascii',errors='replace'))
    for c in ['com/gpos/pocketabomination/'+x for x in ['GoldenCore','QwenClient','MainActivity','MemoryDb_Impl']]+['androidx/compose/runtime/Composer','okhttp3/OkHttpClient','retrofit2/Retrofit']:
        need('L'+c+';' in classes,'missing DEX definition '+c)

def main():
    D=None
    try:
        candidates=[]
        for p in L.glob('PocketAbomination02_*'):
            a=p/'build/outputs/apk/release/PocketAbomination02-release-unsigned.apk'
            if a.is_file() and (p/'receipt.json').is_file() and sha(a)==PIN:
                r=json.loads((p/'receipt.json').read_text());
                if r.get('sha256')==PIN and r.get('p1_apk')==P1 and r.get('junit')==13 and r.get('echo_mutant_rejected') is True and r.get('model_calls')==0:candidates.append((p,a,r))
        need(len(candidates)==1,'unique P2 APK and receipt selection')
        P,prior_apk,prior=candidates[0];Q=L/'ComposeAndroidStock03_yKnFHA'
        need(sha(P/REG)==sha(Q/REG)==prior['register'],'register pin')
        subprocess.run(['sha256sum','-c','admitted.sha256'],cwd=Q,check=True,stdout=subprocess.DEVNULL)
        J0=P/'src/main/java/com/gpos/pocketabomination'
        need((J0/'GoldenCore.java').read_text()==CORE and (J0/'MainActivity.kt').read_text()==P2_UI,'P2 exact core/UI')
        need((P/'qa/GoldenCases.java').read_text()==CASES,'P2 QA source')
        for name,hashval in prior['original_pins'].items():
            path=L/'PocketAbomination01_bx17cpj9'/name
            need(path.is_file() and sha(path)==hashval,'P1 protected pin '+name)
        for name,hashval in prior['qa_logs'].items():need(sha(P/name)==hashval,'P2 QA log pin '+name)
        stock=list(L.glob('DoorbellStock_v01_*'));need(len(stock)==1,'stock selection')
        S=stock[0];G=S/'gradle-8.10.2/bin/gradle';SDK=L/'DoorbellSDK_FIX03_r65g5u84/sdk';AAPT=shutil.which('aapt2')
        M=Path.home()/'GPOS/Qwen/models/Qwen3-0.6B-Q4_K_M.gguf'
        need(G.is_file() and AAPT and (SDK/'platforms/android-35/android.jar').is_file() and M.is_file(),'equipment')
        for name in ('llama-cli','llama-server'):
            need(subprocess.run(['pgrep','-x',name],stdout=subprocess.DEVNULL).returncode==1,'existing AI process: '+name)
        with socket.socket() as s:s.setsockopt(socket.SOL_SOCKET,socket.SO_REUSEADDR,1);s.bind(('127.0.0.1',PORT))
        files=['build.gradle','settings.gradle','gradle.properties',REG,'receipt.json',str(prior_apk.relative_to(P))]
        files.extend(str(p.relative_to(P)) for p in (P/'src').rglob('*') if p.is_file())
        need(all((P/f).is_file() and not (P/f).is_symlink() for f in files),'P2 regular files')
        pins={f:sha(P/f) for f in files}; D=Path(tempfile.mkdtemp(prefix='PocketAbomination03_',dir=L));emit('LAB:',D)
        for f in files:
            if f=='receipt.json' or f.endswith('.apk'):continue
            dst=D/f;dst.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(P/f,dst)
        b=(D/'build.gradle').read_text();need(b.count('com.gpos.pocketabomination.lab02')==1,'package anchor')
        (D/'build.gradle').write_text(b.replace('com.gpos.pocketabomination.lab02','com.gpos.pocketabomination.lab03'))
        (D/'settings.gradle').write_text("rootProject.name = 'PocketAbomination03'\n")
        J=D/'src/main/java/com/gpos/pocketabomination';(J/'QwenClient.java').write_text(CLIENT);(J/'MainActivity.kt').write_text(UI)
        mf=D/'src/main/AndroidManifest.xml';m=mf.read_text();need(m.count('<application ')==1,'manifest anchor')
        m=m.replace('<application ','<uses-permission android:name="android.permission.INTERNET"/>\n <application android:networkSecurityConfig="@xml/lab_network" ')
        mf.write_text(m)
        res=D/'src/main/res/xml';res.mkdir(parents=True,exist_ok=True)
        (res/'lab_network.xml').write_text('<network-security-config><base-config cleartextTrafficPermitted="false"/><domain-config cleartextTrafficPermitted="true"><domain includeSubdomains="false">127.0.0.1</domain></domain-config></network-security-config>\n')
        T=D/'qa';T.mkdir();(T/'GoldenCases.java').write_text(CASES);(T/'Probe.java').write_text(PROBE);C=T/'classes';C.mkdir()
        emit('=== JVM ROUTER AND HTTP ===')
        rc,_=run(['javac','--release','8','-d',str(C),str(J/'GoldenCore.java'),str(J/'QwenClient.java'),str(T/'GoldenCases.java'),str(T/'Probe.java')],T/'compile.log',D);need(rc==0,'Java compilation')
        rc,out=run(['java','-cp',str(C),PKG+'.GoldenCases'],T/'core.log',D);need(rc==0 and 'CORE 13/13 PASS' in out,'P2 regression')
        mock_test(C,D)
        route=live_test(C,D,M)
        emit('LIVE TRANSPORT PASS; QUALITY:', 'PASS' if route=='AI' else 'HOLD')
        env=os.environ.copy();env.update(GRADLE_USER_HOME=str(S/'gradle-home'),ANDROID_HOME=str(SDK),ANDROID_SDK_ROOT=str(SDK))
        emit('=== STRICT OFFLINE BAKE (QWEN STOPPED) ===')
        # Progress heartbeat without repeating the full Gradle log on phone.
        with (D/'bake.log').open('w') as f:
            p=subprocess.Popen(['sh',str(G),'--offline','--dependency-verification=strict','--no-daemon','--max-workers=1','-Dorg.gradle.native=false','assembleRelease'],cwd=D,env=env,stdout=f,stderr=subprocess.STDOUT)
            try:
                while p.poll() is None:
                    try:p.wait(timeout=20)
                    except subprocess.TimeoutExpired:emit('BAKE ACTIVE')
            finally:
                if p.poll() is None:p.terminate();p.wait()
        emit('\n'.join((D/'bake.log').read_text(errors='replace').splitlines()[-16:]));need(p.returncode==0,'P3 bake')
        A=list(D.glob('build/outputs/apk/release/*-unsigned.apk'));need(len(A)==1,'unsigned APK selection');dexcheck(A[0])
        badging=subprocess.check_output([AAPT,'dump','badging',str(A[0])],text=True);(D/'badging.txt').write_text(badging)
        need("package: name='com.gpos.pocketabomination.lab03'" in badging and "launchable-activity: name='com.gpos.pocketabomination.MainActivity'" in badging,'APK identity')
        need(all(sha(P/f)==h for f,h in pins.items()) and sha(D/REG)==prior['register'] and sha(Q/REG)==prior['register'],'original pin preservation')
        rec={'p2_apk':PIN,'apk':str(A[0]),'sha256':sha(A[0]),'core_regression':13,'mock_http':10,'live_model_calls':1,'live_valid_completions':1,'quality': 'PASS' if route=='AI' else 'HOLD','android_runtime':'NOT_RUN','original_pins':pins,'register':prior['register'],'logs':{str(f.relative_to(D)):sha(f) for f in D.rglob('*.log') if '.gradle' not in f.parts and 'build' not in f.parts}}
        (D/'receipt.json').write_text(json.dumps(rec,indent=2))
        emit('APK:',A[0]);emit('SHA256:',rec['sha256']);emit('ORIGINALS: VERIFIED');emit('ANDROID RUNTIME: NOT RUN');emit('LIVE QUALITY:',rec['quality']);emit('POCKET_ABOMINATION_P3_PASS')
    except Exception as e:
        emit('P3 HOLD:',str(e));emit('LAB:',D);raise SystemExit(1)

if __name__=='__main__':main()
