#!/usr/bin/env python3
"""P3A: diagnostic-only, one fictional-data inference, exact P3 transport/gate."""
import os, re, json, time, socket, secrets, tempfile, subprocess, hashlib, urllib.request, base64, shutil
from pathlib import Path
L=Path.home()/"GPOS/LilBaker"
MODEL="gpos-pocket-lab03"
PORT=18093
PKG="com.gpos.pocketabomination"
PIN="df4963de3557650c379ff0517ad856df084003fa19c3ae8c304cbf356dee4810"
CORE='package com.gpos.pocketabomination;\nimport java.util.Locale;\nimport java.util.regex.Pattern;\npublic final class GoldenCore {\n    public interface Memory { String read(); }\n    public interface Brain { String suggest(String drink); }\n    public enum Route { FACT, UNKNOWN, HOLD, AI }\n    public static final class Result {\n        public final Route route; public final String text;\n        Result(Route route,String text){this.route=route;this.text=text;}\n    }\n    private static Result out(Route r,String s){return new Result(r,s);}\n    public static Result dispatch(String request,Memory mem,Brain brain){\n        boolean fact="What does Alex prefer?".equals(request);\n        boolean creative="Suggest a quiet evening for Alex.".equals(request);\n        if(!fact&&!creative)return out(Route.HOLD,"Unsupported or ambiguous request");\n        String drink;\n        try {drink=mem.read();} catch(RuntimeException e){return out(Route.HOLD,"Database error");}\n        if(drink==null)return out(Route.UNKNOWN,"DRINK=UNKNOWN; MUSIC=UNKNOWN");\n        if(!"Tea".equals(drink)&&!"Coffee".equals(drink))return out(Route.HOLD,"Invalid memory");\n        if(fact)return out(Route.FACT,"DRINK="+drink+"; MUSIC=Jazz");\n        try {\n            String reply=brain.suggest(drink);\n            return acceptable(reply,drink)?out(Route.AI,reply):out(Route.HOLD,"Response quality check failed");\n        } catch(RuntimeException e){return out(Route.HOLD,"AI unavailable");}\n    }\n    public static boolean acceptable(String reply,String drink){\n        if(reply==null||(!"Tea".equals(drink)&&!"Coffee".equals(drink)))return false;\n        String s=reply.trim().toLowerCase(Locale.ROOT);\n        if(!s.startsWith("alex,")||s.contains("address alex")||s.contains("suggest a quiet evening")||s.contains("both preferences"))return false;\n        String d=drink.toLowerCase(Locale.ROOT),other=d.equals("tea")?"coffee":"tea";\n        return word(s,d)&&word(s,"jazz")&&!word(s,other)&&s.matches("(?s).*\\\\b(quiet|relax|relaxing|cozy|calm)\\\\b.*")&&s.length()<=320;\n    }\n    private static boolean word(String s,String w){return Pattern.compile("\\\\b"+w+"\\\\b").matcher(s).find();}\n}\n'
CLIENT='package com.gpos.pocketabomination;\nimport java.io.*;\nimport java.net.*;\nimport java.nio.charset.StandardCharsets;\nimport java.util.*;\nimport java.util.regex.Pattern;\n\n/** Narrow lab adapter: fixed endpoint, fixed model, fictional Tea/Coffee fixture only. */\npublic final class QwenClient implements GoldenCore.Brain {\n    static final String MODEL="gpos-pocket-lab03";\n    static final int LIMIT=32768;\n    private final String token;\n    public int attempts, validReplies;\n    public String lastFailure="";\n    public QwenClient(String token){\n        if(token==null||!token.matches("[a-f0-9]{32}"))throw new IllegalArgumentException("Invalid lab key");\n        this.token=token;\n    }\n    public String suggest(String drink){\n        if(!"Tea".equals(drink)&&!"Coffee".equals(drink))throw new IllegalArgumentException("Invalid fixture");\n        attempts++; lastFailure="";\n        HttpURLConnection c=null;\n        try {\n            c=(HttpURLConnection)new URL("http://127.0.0.1:18093/v1/chat/completions").openConnection(Proxy.NO_PROXY);\n            c.setInstanceFollowRedirects(false);c.setUseCaches(false);\n            c.setConnectTimeout(3000);c.setReadTimeout(30000);c.setRequestMethod("POST");c.setDoOutput(true);\n            c.setRequestProperty("Authorization","Bearer "+token);\n            c.setRequestProperty("Content-Type","application/json");c.setRequestProperty("Accept-Encoding","identity");\n            c.setRequestProperty("Connection","close");\n            String body="{\\"model\\":\\""+MODEL+"\\",\\"messages\\":[{\\"role\\":\\"system\\",\\"content\\":\\"You are a friendly assistant. Alex likes "+drink+" and jazz. Speak directly to Alex.\\"},{\\"role\\":\\"user\\",\\"content\\":\\"Write one short friendly sentence beginning with Alex, suggesting a quiet evening with both preferences. /no_think\\"}],\\"temperature\\":0,\\"seed\\":42,\\"max_tokens\\":100,\\"stream\\":false}";\n            byte[] bytes=body.getBytes(StandardCharsets.UTF_8);c.setFixedLengthStreamingMode(bytes.length);\n            long start=System.nanoTime();\n            try(OutputStream o=c.getOutputStream()){o.write(bytes);}\n            int status=c.getResponseCode();if(status!=200)throw new IOException("HTTP "+status);\n            String ct=c.getContentType();if(ct==null||!ct.toLowerCase(Locale.ROOT).startsWith("application/json"))throw new IOException("Content type");\n            int length=c.getContentLength();if(length>LIMIT)throw new IOException("Body too large");\n            ByteArrayOutputStream out=new ByteArrayOutputStream();\n            try(InputStream in=c.getInputStream()){\n                byte[] buf=new byte[1024];int n;\n                while((n=in.read(buf))!=-1){\n                    if(out.size()+n>LIMIT)throw new IOException("Body too large");\n                    if(System.nanoTime()-start>35000000000L)throw new IOException("Response deadline");\n                    out.write(buf,0,n);\n                }\n            }\n            String text=decode(new String(out.toByteArray(),StandardCharsets.UTF_8));\n            validReplies++;return text;\n        } catch(Exception e){\n            lastFailure=e instanceof IOException?e.getMessage():"Invalid response";\n            throw new IllegalStateException("Local AI response rejected");\n        } finally {if(c!=null)c.disconnect();}\n    }\n    static String decode(String raw) throws IOException {\n        Object v=new Json(raw).parse();Map<?,?> m=object(v);\n        if(!MODEL.equals(m.get("model"))||!"chat.completion".equals(m.get("object")))throw new IOException("Model or object mismatch");\n        Object a=m.get("choices");if(!(a instanceof List)||((List<?>)a).size()!=1)throw new IOException("Choice count");\n        Map<?,?> choice=object(((List<?>)a).get(0));\n        if(!"stop".equals(choice.get("finish_reason")))throw new IOException("Incomplete response");\n        Map<?,?> msg=object(choice.get("message"));Object t=msg.get("content");\n        if(!"assistant".equals(msg.get("role"))||!(t instanceof String)||((String)t).trim().isEmpty())throw new IOException("Invalid message");\n        return (String)t;\n    }\n    static Map<?,?> object(Object v)throws IOException{if(!(v instanceof Map))throw new IOException("Expected object");return (Map<?,?>)v;}\n    // Small bounded JSON reader for identical Android and JVM tests; no external parser dependency.\n    private static final class Json {\n        final String s;int p;Json(String s){this.s=s;}\n        IOException bad(){return new IOException("Malformed JSON");}\n        void ws(){while(p<s.length()&&" \\t\\r\\n".indexOf(s.charAt(p))>=0)p++;}\n        boolean take(char c){ws();if(p<s.length()&&s.charAt(p)==c){p++;return true;}return false;}\n        void require(char c)throws IOException{if(!take(c))throw bad();}\n        Object parse()throws IOException{if(s.length()>LIMIT)throw bad();Object v=value(0);ws();if(p!=s.length())throw bad();return v;}\n        Object value(int d)throws IOException{\n            ws();if(d>20||p>=s.length())throw bad();char c=s.charAt(p);\n            if(c==\'"\')return string();\n            if(c==\'{\'){p++;Map<String,Object> m=new LinkedHashMap<>();if(take(\'}\'))return m;do{ws();String k=string();require(\':\');if(m.containsKey(k))throw bad();m.put(k,value(d+1));}while(take(\',\'));require(\'}\');return m;}\n            if(c==\'[\'){p++;List<Object> a=new ArrayList<>();if(take(\']\'))return a;do{a.add(value(d+1));}while(take(\',\'));require(\']\');return a;}\n            for(String k:new String[]{"true","false","null"})if(s.startsWith(k,p)){p+=k.length();return k.equals("null")?null:Boolean.valueOf(k);}\n            int start=p;while(p<s.length()&&"0123456789+-.eE".indexOf(s.charAt(p))>=0)p++;\n            String num=s.substring(start,p);if(!Pattern.matches("-?(0|[1-9][0-9]*)(\\\\.[0-9]+)?([eE][+-]?[0-9]+)?",num))throw bad();return num.length(); // Numeric values are unused; type remains non-string.\n        }\n        String string()throws IOException{\n            if(p>=s.length()||s.charAt(p++)!=\'"\')throw bad();StringBuilder b=new StringBuilder();\n            while(p<s.length()){char c=s.charAt(p++);if(c==\'"\')return b.toString();if(c<32)throw bad();if(c!=\'\\\\\'){b.append(c);continue;}\n                if(p>=s.length())throw bad();c=s.charAt(p++);\n                switch(c){case \'"\':case \'\\\\\':case \'/\':b.append(c);break;case \'b\':b.append(\'\\b\');break;case \'f\':b.append(\'\\f\');break;case \'n\':b.append(\'\\n\');break;case \'r\':b.append(\'\\r\');break;case \'t\':b.append(\'\\t\');break;\n                case \'u\':if(p+4>s.length())throw bad();int code=0;for(int i=0;i<4;i++){int x=Character.digit(s.charAt(p++),16);if(x<0)throw bad();code=code*16+x;}b.append((char)code);break;default:throw bad();}\n            }throw bad();\n        }\n    }\n}\n'
PROBE='package com.gpos.pocketabomination;\nimport java.io.*;\nimport java.util.*;\nimport java.util.regex.Pattern;\nimport java.nio.charset.StandardCharsets;\npublic final class Probe {\n    static boolean word(String s,String w){return Pattern.compile("\\\\b"+w+"\\\\b").matcher(s).find();}\n    static boolean[] checks(String reply){\n        String s=reply.trim().toLowerCase(Locale.ROOT);\n        return new boolean[]{s.startsWith("alex,"),word(s,"tea"),word(s,"jazz"),!word(s,"coffee"),\n          s.matches("(?s).*\\\\b(quiet|relax|relaxing|cozy|calm)\\\\b.*"),s.length()<=320,\n          !s.contains("address alex"),!s.contains("suggest a quiet evening"),!s.contains("both preferences")};\n    }\n    static final String[] NAMES={"NAME_COMMA","TEA","JAZZ","NO_COFFEE","RELAX_WORD","LENGTH","NO_ADDRESS_ECHO","NO_SUGGEST_ECHO","NO_PREFERENCES_ECHO"};\n    static boolean report(String text,boolean print){\n        boolean all=true; boolean[] r=checks(text);\n        for(int i=0;i<r.length;i++){all &= r[i];if(print)System.out.println("CHECK_"+NAMES[i]+"="+(r[i]?"PASS":"FAIL"));}\n        if(all!=GoldenCore.acceptable(text,"Tea"))throw new AssertionError("Predicate mismatch");\n        return all;\n    }\n    static void check(boolean ok){if(!ok)throw new AssertionError("Diagnostic test failed");}\n    public static void main(String[] args)throws Exception{\n        if(args[0].equals("selftest")){\n            String good="Alex, enjoy a quiet evening with tea and jazz.";\n            check(report(good,false));\n            String[] bad={"Alex enjoy a quiet evening with tea and jazz.","Alex, enjoy a quiet evening with jazz.","Alex, enjoy a quiet evening with tea.","Alex, enjoy a quiet evening with tea, coffee and jazz.","Alex, enjoy tea and jazz.",good+new String(new char[330]).replace(\'\\0\',\'x\'),good+" Address Alex.",good+" Suggest a quiet evening.",good+" Both preferences."};\n            for(int i=0;i<bad.length;i++){check(!report(bad[i],false));check(!checks(bad[i])[i]);}\n            System.out.println("PREDICATE_SELFTEST_10_PASS");return;\n        }\n        String key=new BufferedReader(new InputStreamReader(System.in)).readLine();\n        QwenClient q=new QwenClient(key);\n        final String[] captured={null};\n        long start=System.nanoTime();\n        GoldenCore.Result r=GoldenCore.dispatch("Suggest a quiet evening for Alex.",()->"Tea", drink->{captured[0]=q.suggest(drink);return captured[0];});\n        System.out.printf(Locale.ROOT,"LIVE_SECONDS=%.2f%n",(System.nanoTime()-start)/1e9);\n        System.out.println("LIVE_CALLS="+q.attempts);\n        System.out.println("LIVE_VALID_COMPLETIONS="+q.validReplies);\n        System.out.println("LIVE_ROUTE="+r.route);\n        if(captured[0]==null){System.out.println("TRANSPORT_HOLD="+q.lastFailure);throw new AssertionError("No decoded reply");}\n        String safe=captured[0].replace(key,"[REDACTED]");\n        System.out.println("REPLY_B64="+Base64.getEncoder().encodeToString(safe.getBytes(StandardCharsets.UTF_8)));\n        boolean accepted=report(captured[0],true);\n        check(q.attempts==1 && q.validReplies==1 && accepted==(r.route==GoldenCore.Route.AI));\n        System.out.println("DIAGNOSTIC_COMPLETE");\n    }\n}\n'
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

def prepare(D):
    for name,source in [('GoldenCore',CORE),('QwenClient',CLIENT),('Probe',PROBE)]:
        (D/(name+'.java')).write_text(source)
    C=D/'classes';C.mkdir()
    rc,_=run(['javac','--release','8','-d',str(C)]+[str(D/(n+'.java')) for n in ('GoldenCore','QwenClient','Probe')],D/'compile.log',D)
    need(rc==0,'Java compile')
    rc,out=run(['java','-cp',str(C),PKG+'.Probe','selftest'],D/'selftest.log',D)
    need(rc==0 and 'PREDICATE_SELFTEST_10_PASS' in out,'diagnostic selftest')
    return C

def main():
    D=None
    try:
        candidates=[]
        for p in L.glob('PocketAbomination03_*'):
            a=p/'build/outputs/apk/release/PocketAbomination03-release-unsigned.apk'
            if a.is_file() and (p/'receipt.json').is_file() and sha(a)==PIN:
                r=json.loads((p/'receipt.json').read_text())
                if r.get('sha256')==PIN and r.get('quality')=='HOLD' and r.get('live_model_calls')==1 and r.get('live_valid_completions')==1:candidates.append((p,a,r))
        need(len(candidates)==1,'unique P3 source/APK/receipt')
        P,A,r=candidates[0];J=P/'src/main/java/com/gpos/pocketabomination'
        need((J/'GoldenCore.java').read_text()==CORE and (J/'QwenClient.java').read_text()==CLIENT,'exact original Java')
        need(sha(P/'live.log')==r['logs']['live.log'],'original live log pin')
        need('LIVE_ROUTE=HOLD' in (P/'live.log').read_text(),'original rejection')
        pins={p:sha(p) for p in (A,P/'receipt.json',P/'live.log',J/'GoldenCore.java',J/'QwenClient.java')}
        M=Path.home()/'GPOS/Qwen/models/Qwen3-0.6B-Q4_K_M.gguf'
        need(M.is_file(),'existing Qwen model')
        for name in ('llama-cli','llama-server'):
            need(subprocess.run(['pgrep','-x',name],stdout=subprocess.DEVNULL).returncode==1,'existing AI process or preflight error: '+name)
        with socket.socket() as s:s.setsockopt(socket.SOL_SOCKET,socket.SO_REUSEADDR,1);s.bind(('127.0.0.1',PORT))
        D=Path(tempfile.mkdtemp(prefix='PocketAbominationP3A_',dir=L));emit('LAB:',D)
        C=prepare(D)
        route=live_test(C,D,M)
        out=(D/'live.log').read_text()
        need('DIAGNOSTIC_COMPLETE' in out,'diagnostic marker')
        match=re.search(r'^REPLY_B64=([A-Za-z0-9+/=]+)$',out,re.M);need(match,'reply capture')
        answer=base64.b64decode(match.group(1),validate=True).decode('utf-8')
        checks=dict(re.findall(r'^CHECK_([A-Z_]+)=(PASS|FAIL)$',out,re.M));need(len(checks)==9,'predicate count')
        need(all(sha(p)==h for p,h in pins.items()),'original changed')
        rec={'source':str(P),'original_apk_sha256':PIN,'original_live_log_sha256':pins[P/'live.log'],'new_decoded_answer':answer,'checks':checks,'route':route,'model_calls':1,'same_request_and_gate':True,'original_rejected_answer_recovered':False,'android_runtime':'NOT_RUN','live_log_sha256':sha(D/'live.log')}
        (D/'receipt.json').write_text(json.dumps(rec,indent=2,ensure_ascii=True))
        emit('=== P3A DIAGNOSTIC ===');emit('ANSWER:',json.dumps(answer,ensure_ascii=False))
        for k,v in checks.items():emit(k,v)
        emit('QUALITY:',route);emit('QWEN CALLS: 1');emit('ORIGINALS VERIFIED; NO APK BAKE');emit('RECEIPT:',D/'receipt.json');emit('P3A_DIAGNOSTIC_COMPLETE')
    except Exception as e:
        emit('P3A HOLD:',str(e));emit('LAB:',D);raise SystemExit(1)

if __name__=='__main__':main()
