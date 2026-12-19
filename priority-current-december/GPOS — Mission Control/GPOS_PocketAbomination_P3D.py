#!/usr/bin/env python3
"""P3D: finite grammar capability witness and matched creative selection. Fictional fixture only."""
import os,re,json,time,socket,secrets,tempfile,subprocess,hashlib,urllib.request,base64
from pathlib import Path
L=Path.home()/"GPOS/LilBaker"
MODEL='gpos-pocket-lab03'
PORT=18093
PKG='com.gpos.pocketabomination'
PIN='df4963de3557650c379ff0517ad856df084003fa19c3ae8c304cbf356dee4810'
CORE='package com.gpos.pocketabomination;\nimport java.util.Locale;\nimport java.util.regex.Pattern;\npublic final class GoldenCore {\n    public interface Memory { String read(); }\n    public interface Brain { String suggest(String drink); }\n    public enum Route { FACT, UNKNOWN, HOLD, AI }\n    public static final class Result {\n        public final Route route; public final String text;\n        Result(Route route,String text){this.route=route;this.text=text;}\n    }\n    private static Result out(Route r,String s){return new Result(r,s);}\n    public static Result dispatch(String request,Memory mem,Brain brain){\n        boolean fact="What does Alex prefer?".equals(request);\n        boolean creative="Suggest a quiet evening for Alex.".equals(request);\n        if(!fact&&!creative)return out(Route.HOLD,"Unsupported or ambiguous request");\n        String drink;\n        try {drink=mem.read();} catch(RuntimeException e){return out(Route.HOLD,"Database error");}\n        if(drink==null)return out(Route.UNKNOWN,"DRINK=UNKNOWN; MUSIC=UNKNOWN");\n        if(!"Tea".equals(drink)&&!"Coffee".equals(drink))return out(Route.HOLD,"Invalid memory");\n        if(fact)return out(Route.FACT,"DRINK="+drink+"; MUSIC=Jazz");\n        try {\n            String reply=brain.suggest(drink);\n            return acceptable(reply,drink)?out(Route.AI,reply):out(Route.HOLD,"Response quality check failed");\n        } catch(RuntimeException e){return out(Route.HOLD,"AI unavailable");}\n    }\n    public static boolean acceptable(String reply,String drink){\n        if(reply==null||(!"Tea".equals(drink)&&!"Coffee".equals(drink)))return false;\n        String s=reply.trim().toLowerCase(Locale.ROOT);\n        if(!s.startsWith("alex,")||s.contains("address alex")||s.contains("suggest a quiet evening")||s.contains("both preferences"))return false;\n        String d=drink.toLowerCase(Locale.ROOT),other=d.equals("tea")?"coffee":"tea";\n        return word(s,d)&&word(s,"jazz")&&!word(s,other)&&s.matches("(?s).*\\\\b(quiet|relax|relaxing|cozy|calm)\\\\b.*")&&s.length()<=320;\n    }\n    private static boolean word(String s,String w){return Pattern.compile("\\\\b"+w+"\\\\b").matcher(s).find();}\n}\n'
CLIENT='package com.gpos.pocketabomination;\nimport java.io.*;\nimport java.net.*;\nimport java.nio.charset.StandardCharsets;\nimport java.util.*;\nimport java.util.regex.Pattern;\n\n/** Narrow lab adapter: fixed endpoint, fixed model, fictional Tea/Coffee fixture only. */\npublic final class QwenClient implements GoldenCore.Brain {\n    static final String MODEL="gpos-pocket-lab03";\n    static final int LIMIT=32768;\n    private final String token;\n    public int attempts, validReplies;\n    public String lastFailure="";\n    public QwenClient(String token){\n        if(token==null||!token.matches("[a-f0-9]{32}"))throw new IllegalArgumentException("Invalid lab key");\n        this.token=token;\n    }\n    public String suggest(String drink){\n        if(!"Tea".equals(drink)&&!"Coffee".equals(drink))throw new IllegalArgumentException("Invalid fixture");\n        attempts++; lastFailure="";\n        HttpURLConnection c=null;\n        try {\n            c=(HttpURLConnection)new URL("http://127.0.0.1:18093/v1/chat/completions").openConnection(Proxy.NO_PROXY);\n            c.setInstanceFollowRedirects(false);c.setUseCaches(false);\n            c.setConnectTimeout(3000);c.setReadTimeout(30000);c.setRequestMethod("POST");c.setDoOutput(true);\n            c.setRequestProperty("Authorization","Bearer "+token);\n            c.setRequestProperty("Content-Type","application/json");c.setRequestProperty("Accept-Encoding","identity");\n            c.setRequestProperty("Connection","close");\n            String body="{\\"model\\":\\""+MODEL+"\\",\\"messages\\":[{\\"role\\":\\"system\\",\\"content\\":\\"You are a friendly assistant. Alex likes "+drink+" and jazz. Speak directly to Alex.\\"},{\\"role\\":\\"user\\",\\"content\\":\\"Write one short friendly sentence beginning with Alex, suggesting a quiet evening with both preferences. /no_think\\"}],\\"temperature\\":0,\\"seed\\":42,\\"max_tokens\\":100,\\"stream\\":false}";\n            byte[] bytes=body.getBytes(StandardCharsets.UTF_8);c.setFixedLengthStreamingMode(bytes.length);\n            long start=System.nanoTime();\n            try(OutputStream o=c.getOutputStream()){o.write(bytes);}\n            int status=c.getResponseCode();if(status!=200)throw new IOException("HTTP "+status);\n            String ct=c.getContentType();if(ct==null||!ct.toLowerCase(Locale.ROOT).startsWith("application/json"))throw new IOException("Content type");\n            int length=c.getContentLength();if(length>LIMIT)throw new IOException("Body too large");\n            ByteArrayOutputStream out=new ByteArrayOutputStream();\n            try(InputStream in=c.getInputStream()){\n                byte[] buf=new byte[1024];int n;\n                while((n=in.read(buf))!=-1){\n                    if(out.size()+n>LIMIT)throw new IOException("Body too large");\n                    if(System.nanoTime()-start>35000000000L)throw new IOException("Response deadline");\n                    out.write(buf,0,n);\n                }\n            }\n            String text=decode(new String(out.toByteArray(),StandardCharsets.UTF_8));\n            validReplies++;return text;\n        } catch(Exception e){\n            lastFailure=e instanceof IOException?e.getMessage():"Invalid response";\n            throw new IllegalStateException("Local AI response rejected");\n        } finally {if(c!=null)c.disconnect();}\n    }\n    static String decode(String raw) throws IOException {\n        Object v=new Json(raw).parse();Map<?,?> m=object(v);\n        if(!MODEL.equals(m.get("model"))||!"chat.completion".equals(m.get("object")))throw new IOException("Model or object mismatch");\n        Object a=m.get("choices");if(!(a instanceof List)||((List<?>)a).size()!=1)throw new IOException("Choice count");\n        Map<?,?> choice=object(((List<?>)a).get(0));\n        if(!"stop".equals(choice.get("finish_reason")))throw new IOException("Incomplete response");\n        Map<?,?> msg=object(choice.get("message"));Object t=msg.get("content");\n        if(!"assistant".equals(msg.get("role"))||!(t instanceof String)||((String)t).trim().isEmpty())throw new IOException("Invalid message");\n        return (String)t;\n    }\n    static Map<?,?> object(Object v)throws IOException{if(!(v instanceof Map))throw new IOException("Expected object");return (Map<?,?>)v;}\n    // Small bounded JSON reader for identical Android and JVM tests; no external parser dependency.\n    private static final class Json {\n        final String s;int p;Json(String s){this.s=s;}\n        IOException bad(){return new IOException("Malformed JSON");}\n        void ws(){while(p<s.length()&&" \\t\\r\\n".indexOf(s.charAt(p))>=0)p++;}\n        boolean take(char c){ws();if(p<s.length()&&s.charAt(p)==c){p++;return true;}return false;}\n        void require(char c)throws IOException{if(!take(c))throw bad();}\n        Object parse()throws IOException{if(s.length()>LIMIT)throw bad();Object v=value(0);ws();if(p!=s.length())throw bad();return v;}\n        Object value(int d)throws IOException{\n            ws();if(d>20||p>=s.length())throw bad();char c=s.charAt(p);\n            if(c==\'"\')return string();\n            if(c==\'{\'){p++;Map<String,Object> m=new LinkedHashMap<>();if(take(\'}\'))return m;do{ws();String k=string();require(\':\');if(m.containsKey(k))throw bad();m.put(k,value(d+1));}while(take(\',\'));require(\'}\');return m;}\n            if(c==\'[\'){p++;List<Object> a=new ArrayList<>();if(take(\']\'))return a;do{a.add(value(d+1));}while(take(\',\'));require(\']\');return a;}\n            for(String k:new String[]{"true","false","null"})if(s.startsWith(k,p)){p+=k.length();return k.equals("null")?null:Boolean.valueOf(k);}\n            int start=p;while(p<s.length()&&"0123456789+-.eE".indexOf(s.charAt(p))>=0)p++;\n            String num=s.substring(start,p);if(!Pattern.matches("-?(0|[1-9][0-9]*)(\\\\.[0-9]+)?([eE][+-]?[0-9]+)?",num))throw bad();return num.length(); // Numeric values are unused; type remains non-string.\n        }\n        String string()throws IOException{\n            if(p>=s.length()||s.charAt(p++)!=\'"\')throw bad();StringBuilder b=new StringBuilder();\n            while(p<s.length()){char c=s.charAt(p++);if(c==\'"\')return b.toString();if(c<32)throw bad();if(c!=\'\\\\\'){b.append(c);continue;}\n                if(p>=s.length())throw bad();c=s.charAt(p++);\n                switch(c){case \'"\':case \'\\\\\':case \'/\':b.append(c);break;case \'b\':b.append(\'\\b\');break;case \'f\':b.append(\'\\f\');break;case \'n\':b.append(\'\\n\');break;case \'r\':b.append(\'\\r\');break;case \'t\':b.append(\'\\t\');break;\n                case \'u\':if(p+4>s.length())throw bad();int code=0;for(int i=0;i<4;i++){int x=Character.digit(s.charAt(p++),16);if(x<0)throw bad();code=code*16+x;}b.append((char)code);break;default:throw bad();}\n            }throw bad();\n        }\n    }\n}\n'
SLOT_CLIENT='package com.gpos.pocketabomination;\nimport java.io.*;\nimport java.net.*;\nimport java.nio.charset.StandardCharsets;\nimport java.util.*;\nimport java.util.regex.Pattern;\n\n/** Narrow lab adapter: fixed endpoint, fixed model, fictional Tea/Coffee fixture only. */\npublic final class SlotClient implements GoldenCore.Brain {\n    static final String MODEL="gpos-pocket-lab03";\n    static final int LIMIT=32768;\n    private final String token;\n    private final boolean assisted;\n    private final boolean witness;\n    public int promptTokens=-1, completionTokens=-1;\n    public int attempts, validReplies;\n    public String lastFailure="", finishReason="", receivedContent="";\n    public int httpStatus=-1;\n    public SlotClient(String token, boolean assisted){this(token,assisted,false);}\n    public SlotClient(String token, boolean assisted, boolean witness){\n        if(token==null||!token.matches("[a-f0-9]{32}"))throw new IllegalArgumentException("Invalid lab key");\n        this.token=token; this.assisted=assisted; this.witness=witness;\n    }\n    public String suggest(String drink){\n        if(!"Tea".equals(drink)&&!"Coffee".equals(drink))throw new IllegalArgumentException("Invalid fixture");\n        attempts++; lastFailure=""; finishReason=""; receivedContent=""; httpStatus=-1; promptTokens=-1; completionTokens=-1;\n        HttpURLConnection c=null;\n        try {\n            c=(HttpURLConnection)new URL("http://127.0.0.1:18093/v1/chat/completions").openConnection(Proxy.NO_PROXY);\n            c.setInstanceFollowRedirects(false);c.setUseCaches(false);\n            c.setConnectTimeout(3000);c.setReadTimeout(30000);c.setRequestMethod("POST");c.setDoOutput(true);\n            c.setRequestProperty("Authorization","Bearer "+token);\n            c.setRequestProperty("Content-Type","application/json");c.setRequestProperty("Accept-Encoding","identity");\n            c.setRequestProperty("Connection","close");\n            String body=assisted?"{\\"model\\":\\"gpos-pocket-lab03\\",\\"messages\\":[{\\"role\\":\\"system\\",\\"content\\":\\"Select a creative combination from the menu.\\"},{\\"role\\":\\"user\\",\\"content\\":\\"Choose one setting and one imaginative touch for a quiet evening. Return only the two-character code. Settings A=by the window, B=in a make-believe cafe, C=under a blanket. Touches 1=watch the evening light, 2=pretend the teapot is in the band, 3=imagine the room is a tiny concert hall. Be curious, warm and innocently funny, with a little unexpected wonder. /no_think\\"}],\\"temperature\\":0,\\"seed\\":42,\\"max_tokens\\":100,\\"stream\\":false}":"{\\"model\\":\\"gpos-pocket-lab03\\",\\"messages\\":[{\\"role\\":\\"system\\",\\"content\\":\\"Select a creative combination from the menu.\\"},{\\"role\\":\\"user\\",\\"content\\":\\"Choose one setting and one imaginative touch for a quiet evening. Return only the two-character code. Settings A=by the window, B=in a make-believe cafe, C=under a blanket. Touches 1=watch the evening light, 2=pretend the teapot is in the band, 3=imagine the room is a tiny concert hall. /no_think\\"}],\\"temperature\\":0,\\"seed\\":42,\\"max_tokens\\":100,\\"stream\\":false}";\n            // Fixed local grammar only. Witness is intentionally outside the menu and never composed.\n            body=body.substring(0,body.length()-1)+",\\"grammar\\":\\""+(witness?"root ::= \\\\\\"Z9\\\\\\"":"root ::= [ABC] [123]")+"\\"}";\n            byte[] bytes=body.getBytes(StandardCharsets.UTF_8);c.setFixedLengthStreamingMode(bytes.length);\n            long start=System.nanoTime();\n            try(OutputStream o=c.getOutputStream()){o.write(bytes);}\n            int status=c.getResponseCode(); httpStatus=status;if(status!=200)throw new IOException("HTTP "+status);\n            String ct=c.getContentType();if(ct==null||!ct.toLowerCase(Locale.ROOT).startsWith("application/json"))throw new IOException("Content type");\n            int length=c.getContentLength();if(length>LIMIT)throw new IOException("Body too large");\n            ByteArrayOutputStream out=new ByteArrayOutputStream();\n            try(InputStream in=c.getInputStream()){\n                byte[] buf=new byte[1024];int n;\n                while((n=in.read(buf))!=-1){\n                    if(out.size()+n>LIMIT)throw new IOException("Body too large");\n                    if(System.nanoTime()-start>35000000000L)throw new IOException("Response deadline");\n                    out.write(buf,0,n);\n                }\n            }\n            String raw=new String(out.toByteArray(),StandardCharsets.UTF_8);\n            Map<?,?> envelope=object(new Json(raw).parse());\n            Object usage=envelope.get("usage");\n            if(usage instanceof Map){promptTokens=count(((Map<?,?>)usage).get("prompt_tokens"));completionTokens=count(((Map<?,?>)usage).get("completion_tokens"));}\n            Object choices=envelope.get("choices");\n            if(choices instanceof List && ((List<?>)choices).size()==1 && ((List<?>)choices).get(0) instanceof Map){\n                Map<?,?> choice=(Map<?,?>)((List<?>)choices).get(0);\n                Object f=choice.get("finish_reason"); if(f instanceof String)finishReason=(String)f;\n                Object msg=choice.get("message"); if(msg instanceof Map){Object t=((Map<?,?>)msg).get("content");if(t instanceof String)receivedContent=(String)t;}\n            }\n            String text=decode(raw);\n            validReplies++;return text;\n        } catch(Exception e){\n            lastFailure=e instanceof IOException?String.valueOf(e.getMessage()):"Invalid response";\n            throw new IllegalStateException("Local AI response rejected");\n        } finally {if(c!=null)c.disconnect();}\n    }\n    static int count(Object n){try {int k=((java.math.BigDecimal)n).intValueExact();return k>=0?k:-1;}catch(RuntimeException e){return -1;}}\n    static String decode(String raw) throws IOException {\n        Object v=new Json(raw).parse();Map<?,?> m=object(v);\n        if(!MODEL.equals(m.get("model"))||!"chat.completion".equals(m.get("object")))throw new IOException("Model or object mismatch");\n        Object a=m.get("choices");if(!(a instanceof List)||((List<?>)a).size()!=1)throw new IOException("Choice count");\n        Map<?,?> choice=object(((List<?>)a).get(0));\n        if(!"stop".equals(choice.get("finish_reason")))throw new IOException("Incomplete response");\n        Map<?,?> msg=object(choice.get("message"));Object t=msg.get("content");\n        if(!"assistant".equals(msg.get("role"))||!(t instanceof String)||((String)t).trim().isEmpty())throw new IOException("Invalid message");\n        return (String)t;\n    }\n    static Map<?,?> object(Object v)throws IOException{if(!(v instanceof Map))throw new IOException("Expected object");return (Map<?,?>)v;}\n    // Small bounded JSON reader for identical Android and JVM tests; no external parser dependency.\n    private static final class Json {\n        final String s;int p;Json(String s){this.s=s;}\n        IOException bad(){return new IOException("Malformed JSON");}\n        void ws(){while(p<s.length()&&" \\t\\r\\n".indexOf(s.charAt(p))>=0)p++;}\n        boolean take(char c){ws();if(p<s.length()&&s.charAt(p)==c){p++;return true;}return false;}\n        void require(char c)throws IOException{if(!take(c))throw bad();}\n        Object parse()throws IOException{if(s.length()>LIMIT)throw bad();Object v=value(0);ws();if(p!=s.length())throw bad();return v;}\n        Object value(int d)throws IOException{\n            ws();if(d>20||p>=s.length())throw bad();char c=s.charAt(p);\n            if(c==\'"\')return string();\n            if(c==\'{\'){p++;Map<String,Object> m=new LinkedHashMap<>();if(take(\'}\'))return m;do{ws();String k=string();require(\':\');if(m.containsKey(k))throw bad();m.put(k,value(d+1));}while(take(\',\'));require(\'}\');return m;}\n            if(c==\'[\'){p++;List<Object> a=new ArrayList<>();if(take(\']\'))return a;do{a.add(value(d+1));}while(take(\',\'));require(\']\');return a;}\n            for(String k:new String[]{"true","false","null"})if(s.startsWith(k,p)){p+=k.length();return k.equals("null")?null:Boolean.valueOf(k);}\n            int start=p;while(p<s.length()&&"0123456789+-.eE".indexOf(s.charAt(p))>=0)p++;\n            String num=s.substring(start,p);if(!Pattern.matches("-?(0|[1-9][0-9]*)(\\\\.[0-9]+)?([eE][+-]?[0-9]+)?",num))throw bad();return new java.math.BigDecimal(num);\n        }\n        String string()throws IOException{\n            if(p>=s.length()||s.charAt(p++)!=\'"\')throw bad();StringBuilder b=new StringBuilder();\n            while(p<s.length()){char c=s.charAt(p++);if(c==\'"\')return b.toString();if(c<32)throw bad();if(c!=\'\\\\\'){b.append(c);continue;}\n                if(p>=s.length())throw bad();c=s.charAt(p++);\n                switch(c){case \'"\':case \'\\\\\':case \'/\':b.append(c);break;case \'b\':b.append(\'\\b\');break;case \'f\':b.append(\'\\f\');break;case \'n\':b.append(\'\\n\');break;case \'r\':b.append(\'\\r\');break;case \'t\':b.append(\'\\t\');break;\n                case \'u\':if(p+4>s.length())throw bad();int code=0;for(int i=0;i<4;i++){int x=Character.digit(s.charAt(p++),16);if(x<0)throw bad();code=code*16+x;}b.append((char)code);break;default:throw bad();}\n            }throw bad();\n        }\n    }\n}\n'
LAB='package com.gpos.pocketabomination;\nimport java.io.*;\nimport java.util.*;\nimport java.nio.charset.StandardCharsets;\npublic final class LabC {\n static final String FACT="What does Alex prefer?", SIMPLE="Suggest a quiet evening for Alex.", CREATIVE="Invent a quiet evening activity for Alex.";\n static final String[] SET={"by the window","in a make-believe cafe","under a blanket"};\n static final String[] TOUCH={"watch the evening light","pretend the teapot is in the band","imagine the room is a tiny concert hall"};\n static class R { final String route,text,raw; R(String r,String t,String w){route=r;text=t;raw=w;} }\n static R out(String r,String t){return new R(r,t,"");}\n static String compose(String drink,String code){\n  if(!"Tea".equals(drink)&&!"Coffee".equals(drink))throw new IllegalArgumentException("memory");\n  if(code==null||!code.matches("[ABC][123]"))throw new IllegalArgumentException("slot");\n  // No model-provided string enters the final sentence. Facts and grammar are owned by software.\n  return "Alex, enjoy a quiet evening with "+drink.toLowerCase(Locale.ROOT)+" and jazz "+SET[code.charAt(0)-\'A\']+", and "+TOUCH[code.charAt(1)-\'1\']+".";\n }\n static R dispatch(String q,GoldenCore.Memory mem,GoldenCore.Brain chooser,boolean deterministic){\n  if(!FACT.equals(q)&&!SIMPLE.equals(q)&&!CREATIVE.equals(q))return out("HOLD_SCOPE","Unsupported request");\n  // One read of the current fixture. No stale snapshot or LLM-authored update.\n  String d;try{d=mem.read();}catch(RuntimeException e){return out("HOLD_MEMORY","Database error");}\n  if(d==null)return out("UNKNOWN","DRINK=UNKNOWN; MUSIC=UNKNOWN");\n  if(!"Tea".equals(d)&&!"Coffee".equals(d))return out("HOLD_MEMORY","Invalid memory");\n  if(FACT.equals(q))return out("FACT","DRINK="+d+"; MUSIC=Jazz");\n  if(SIMPLE.equals(q))return out("TEMPLATE","Alex, enjoy a quiet evening with "+d.toLowerCase(Locale.ROOT)+" and jazz.");\n  if(deterministic)return out("CREATIVE_TEMPLATE",compose(d,"A1"));\n  String raw;try{raw=chooser.suggest(d);}catch(RuntimeException e){return out("HOLD_TRANSPORT","Local AI response rejected");}\n  String code=raw==null?"":raw.trim();\n  if(!code.matches("[ABC][123]"))return new R("HOLD_SLOT","Creative selection rejected",raw==null?"":raw);\n  return new R("AI_SELECTION",compose(d,code),raw);\n }\n static int checks=0;\n static void check(boolean v){if(!v)throw new AssertionError("check "+(checks+1));checks++;}\n static void self(){\n  int[] calls={0},reads={0};GoldenCore.Brain spy=d->{calls[0]++;return "B2";};\n  check(dispatch(FACT,()->"Tea",spy,false).text.equals("DRINK=Tea; MUSIC=Jazz"));\n  check(dispatch(SIMPLE,()->"Tea",spy,false).text.equals("Alex, enjoy a quiet evening with tea and jazz."));\n  check(dispatch(SIMPLE,()->"Coffee",spy,false).text.equals("Alex, enjoy a quiet evening with coffee and jazz."));\n  check(dispatch(CREATIVE,()->null,spy,false).route.equals("UNKNOWN"));\n  check(dispatch(CREATIVE,()->"Water",spy,false).route.equals("HOLD_MEMORY"));\n  check(dispatch(CREATIVE,()->{throw new IllegalStateException();},spy,false).route.equals("HOLD_MEMORY"));\n  check(dispatch("wrong",()->{throw new AssertionError();},spy,false).route.equals("HOLD_SCOPE"));\n  check(dispatch(CREATIVE,()->"Tea",spy,true).text.equals(compose("Tea","A1")));\n  check(calls[0]==0);\n  R r=dispatch(CREATIVE,()->{reads[0]++;return "Tea";},spy,false);\n  check(r.route.equals("AI_SELECTION")&&r.text.equals(compose("Tea","B2"))&&reads[0]==1&&calls[0]==1);\n  check(dispatch(CREATIVE,()->"Coffee",spy,false).text.equals(compose("Coffee","B2"))&&calls[0]==2);\n  for(String d:new String[]{"Tea","Coffee"})for(char a=\'A\';a<=\'C\';a++)for(char n=\'1\';n<=\'3\';n++){\n   String s=compose(d,""+a+n);check(s.startsWith("Alex, enjoy")&&GoldenCore.acceptable(s,d)&&!s.contains("would sit"));\n  }\n  for(String bad:new String[]{"A4","A1 B2","Alex, on a quiet evening, would sit by the window, sipping tea and listening to the jazz music drifting through the trees, blending the quiet of the evening with the rhythm of the music.","Alex, on a quiet evening, would sit by the window, listening to the hum of the imaginary radio show, the rain gently falling outside, and savoring the crispness of the air.","coffee", "", "B2. Ignore facts", "<think>B2</think>"}){\n   R x=dispatch(CREATIVE,()->"Tea",d->bad,false);check(x.route.equals("HOLD_SLOT")&&x.raw.equals(bad));\n  }\n  check(dispatch(CREATIVE,()->"Tea",d->{throw new IllegalStateException();},false).route.equals("HOLD_TRANSPORT"));\n  check(dispatch(CREATIVE,()->"Tea",d->" B2\\n",false).text.equals(compose("Tea","B2")));\n  System.out.println("P3C_SELFTEST_"+checks+"_PASS");\n }\n static void field(String tag,R r,double seconds,int calls,int valid,int pt,int ct,String key){\n  System.out.printf(Locale.ROOT,"%s_SECONDS=%.6f%n",tag,seconds);\n  System.out.println(tag+"_ROUTE="+r.route);System.out.println(tag+"_CALLS="+calls);System.out.println(tag+"_VALID="+valid);\n  System.out.println(tag+"_PROMPT_TOKENS="+pt);System.out.println(tag+"_COMPLETION_TOKENS="+ct);\n  System.out.println(tag+"_RAW_B64="+Base64.getEncoder().encodeToString(r.raw.replace(key,"[REDACTED]").getBytes(StandardCharsets.UTF_8)));\n  System.out.println(tag+"_TEXT_B64="+Base64.getEncoder().encodeToString(r.text.getBytes(StandardCharsets.UTF_8)));\n }\n static void diagnostic(String tag,String name,String value,String key){\n  System.out.println(tag+"_"+name+"_B64="+Base64.getEncoder().encodeToString(value.replace(key,"[REDACTED]").getBytes(StandardCharsets.UTF_8)));\n }\n static boolean grammarWitness(String key){\n  SlotClient c=new SlotClient(key,false,true);long start=System.nanoTime();String raw="";boolean ok=false;\n  try{raw=c.suggest("Tea");ok="Z9".equals(raw)&&c.attempts==1&&c.validReplies==1;}catch(RuntimeException e){}\n  R r=new R(ok?"GRAMMAR_WITNESS_PASS":"HOLD_GRAMMAR",ok?"Forced out-of-menu witness accepted; never composed":"Grammar witness failed",raw);\n  field("W",r,(System.nanoTime()-start)/1e9,c.attempts,c.validReplies,c.promptTokens,c.completionTokens,key);\n  System.out.println("W_HTTP_STATUS="+c.httpStatus);\n  diagnostic("W","FAILURE",c.lastFailure,key);diagnostic("W","FINISH",c.finishReason,key);diagnostic("W","RECEIVED",c.receivedContent,key);\n  return ok;\n }\n static boolean trial(String key,boolean persona){\n  SlotClient c=new SlotClient(key,persona);long start=System.nanoTime();R r=dispatch(CREATIVE,()->"Tea",c,false);\n  field(persona?"C":"A",r,(System.nanoTime()-start)/1e9,c.attempts,c.validReplies,c.promptTokens,c.completionTokens,key);\n  String tag=persona?"C":"A";\n  System.out.println(tag+"_HTTP_STATUS="+c.httpStatus);\n  diagnostic(tag,"FAILURE",c.lastFailure,key);\n  diagnostic(tag,"FINISH",c.finishReason,key);\n  diagnostic(tag,"RECEIVED",c.receivedContent,key);\n  return r.route.equals("AI_SELECTION")&&r.raw.matches("[ABC][123]")&&c.attempts==1&&c.validReplies==1;\n }\n public static void main(String[] args)throws Exception{\n  if(args[0].equals("selftest")){self();return;}\n  String key=new BufferedReader(new InputStreamReader(System.in)).readLine();\n  long start=System.nanoTime();R r=dispatch(CREATIVE,()->"Tea",d->{throw new AssertionError("unexpected call");},true);\n  field("B",r,(System.nanoTime()-start)/1e9,0,0,0,0,key);\n  if(!grammarWitness(key))throw new IllegalStateException("Grammar witness failed; no creative calls");\n  if(!trial(key,false))throw new IllegalStateException("A selection or transport failure; no C call");\n  if(!trial(key,true))throw new IllegalStateException("C selection or transport failure");\n  System.out.println("P3D_TRIAL_COMPLETE");\n }\n}'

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
    version=subprocess.run(['llama-server','--version'],capture_output=True,text=True,timeout=30)
    # Version is a witness, not proof of request-level support.
    (D/'server_version.log').write_text((version.stdout+version.stderr)[:4096])
    need(re.search(r'(?<![\w-])--grammar(?![\w-])',opts),'server grammar option absent; request not attempted')
    emit('GRAMMAR OPTION PRESENT; LIVE WITNESS REQUIRED')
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
            rc,out=run(['java','-cp',str(classes),PKG+'.LabC','live'],D/'live.log',D,secret=key,timeout=150)
            route=(rc,out)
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
    src={'GoldenCore':CORE,'QwenClient':CLIENT,'SlotClient':SLOT_CLIENT,'LabC':LAB}
    for n,v in src.items():(D/(n+'.java')).write_text(v)
    C=D/'classes';C.mkdir()
    rc,_=run(['javac','--release','8','-d',str(C)]+[str(D/(n+'.java')) for n in src],D/'compile.log',D)
    need(rc==0,'Java compile')
    rc,out=run(['java','-cp',str(C),PKG+'.LabC','selftest'],D/'selftest.log',D)
    need(rc==0 and 'P3C_SELFTEST_39_PASS' in out,'routing selftest')
    return C

def parse(out):
    data=dict(re.findall(r'^([ABC]_[A-Z0-9_]+)=(.*)$',out,re.M)); result={}
    for k in ('A','B','C'):
        x={}
        for n in ('RAW','TEXT'):x[n.lower()]=base64.b64decode(data[k+'_'+n+'_B64'],validate=True).decode('utf-8')
        for n in ('CALLS','VALID','PROMPT_TOKENS','COMPLETION_TOKENS'):x[n.lower()]=int(data[k+'_'+n])
        x['seconds']=float(data[k+'_SECONDS']);x['route']=data[k+'_ROUTE'];result[k]=x
        need(x['calls']==(0 if k=='B' else 1) and x['valid']==(0 if k=='B' else 1),'call count '+k)
        need(x['route'] in (('CREATIVE_TEMPLATE',) if k=='B' else ('AI_SELECTION','HOLD_SLOT')),'route '+k)
    return result

def diagnostics(out):
    data=dict(re.findall(r'^([ABCW]_[A-Z0-9_]+)=(.*)$',out,re.M)); result={}
    for tag in ('B','W','A','C'):
        if tag+'_ROUTE' not in data:continue
        x={}
        for name in ('RAW','TEXT','FAILURE','FINISH','RECEIVED'):
            k=tag+'_'+name+'_B64'
            if k in data:x[name.lower()]=base64.b64decode(data[k],validate=True).decode('utf-8')
        for name in ('CALLS','VALID','PROMPT_TOKENS','COMPLETION_TOKENS','HTTP_STATUS'):
            k=tag+'_'+name
            if k in data:x[name.lower()]=int(data[k])
        x['route']=data[tag+'_ROUTE'];x['seconds']=float(data[tag+'_SECONDS']);result[tag]=x
    return result

def write_receipt(D,rec):
    tmp=D/'receipt.tmp';tmp.write_text(json.dumps(rec,indent=2,ensure_ascii=True));tmp.replace(D/'receipt.json')

def main():
    D=None; pins={}; M=None; model_stat=None; result={}; stage="PREFLIGHT"; rc=None; P=None; prior=[]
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
        need(sha(P/'live.log')==r['logs']['live.log'],'original P3 log pin')
        need('LIVE_ROUTE=HOLD' in (P/'live.log').read_text(),'original rejection')
        previous=[]
        for p in L.glob('PocketAbominationP3A_*'):
            if not (p/'receipt.json').is_file():continue
            a=json.loads((p/'receipt.json').read_text())
            if a.get('original_apk_sha256')==PIN and a.get('new_decoded_answer')=='Alex would enjoy a quiet evening with tea and jazz.' and a.get('route')=='HOLD' and a.get('checks',{}).get('NAME_COMMA')=='FAIL' and a.get('model_calls')==1:
                need(sha(p/'live.log')==a['live_log_sha256'],'P3A log pin');previous.append(p)
        need(len(previous)==1,'unique P3A field witness')
        p=previous[0]
        pins={q:sha(q) for q in (A,P/'receipt.json',P/'live.log',J/'GoldenCore.java',J/'QwenClient.java',p/'receipt.json',p/'live.log')}
        prior=[]
        for q in L.glob('PocketAbominationP3B_*'):
            if not (q/'receipt.json').is_file():continue
            z=json.loads((q/'receipt.json').read_text());v=z.get('results',{})
            if z.get('source')==str(P) and z.get('p3a')==str(p) and z.get('model_calls')==2 and v.get('A',{}).get('gate')=='PASS' and v.get('C',{}).get('gate')=='FAIL' and v.get('B',{}).get('calls')==0:
                need(sha(q/'live.log')==z['live_log_sha256'],'P3B log pin');prior.append(q)
        need(len(prior)==1,'unique P3B field witness')
        q=prior[0]
        for f in (q/'receipt.json',q/'live.log'):pins[f]=sha(f)
        failed=L/'PocketAbominationP3C_wh2ilh7w'
        need((failed/'live.log').is_file() and (failed/'server.log').is_file(),'P3C HOLD witness missing')
        failtext=(failed/'live.log').read_text()
        need('A_ROUTE=HOLD_TRANSPORT' in failtext and 'A_CALLS=1' in failtext and 'C_CALLS=' not in failtext,'P3C HOLD witness mismatch')
        for f in (failed/'live.log',failed/'server.log'):pins[f]=sha(f)
        fixes=[]
        for f in L.glob('PocketAbominationP3C_FIX01_*'):
            if not (f/'receipt.json').is_file():continue
            z=json.loads((f/'receipt.json').read_text());v=z.get('results',{})
            if z.get('status')=='EXPERIMENT_COMPLETE_REVIEW_PENDING' and z.get('source')==str(P) and z.get('p3b')==str(prior[0]) and z.get('model_calls')==2 and v.get('B',{}).get('calls')==0 and all(v.get(k,{}).get('route')=='HOLD_SLOT' and v[k].get('valid')==1 and v[k].get('finish')=='stop' for k in ('A','C')):
                need(sha(f/'live.log')==z['live_log_sha256'],'FIX01 log pin');fixes.append(f)
        need(len(fixes)==1,'unique FIX01 field witness')
        fix=fixes[0]
        for f in (fix/'receipt.json',fix/'live.log',fix/'server.log'):pins[f]=sha(f)
        M=Path.home()/'GPOS/Qwen/models/Qwen3-0.6B-Q4_K_M.gguf' 
        need(M.is_file(),'existing Qwen model')
        model_stat=(M.stat().st_size,M.stat().st_mtime_ns)
        for name in ('llama-cli','llama-server'):
            need(subprocess.run(['pgrep','-x',name],stdout=subprocess.DEVNULL).returncode==1,'existing AI process or preflight error: '+name)
        with socket.socket() as sock:sock.setsockopt(socket.SOL_SOCKET,socket.SO_REUSEADDR,1);sock.bind(('127.0.0.1',PORT))
        D=Path(tempfile.mkdtemp(prefix='PocketAbominationP3D_',dir=L));emit('LAB:',D)
        stage='SELFTEST'; C=prepare(D)
        stage='LIVE'; rc,out=live_test(C,D,M);result=diagnostics(out)
        need(rc==0 and 'P3D_TRIAL_COMPLETE' in out,'matched live comparison incomplete')
        parse(out) # original strict protocol acceptance, unchanged
        need(result['W']['route']=='GRAMMAR_WITNESS_PASS' and result['W']['raw']=='Z9' and result['W']['valid']==1 and result['W']['calls']==1,'grammar witness')
        need(all(result[k]['route']=='AI_SELECTION' and re.fullmatch('[ABC][123]',result[k]['raw']) for k in ('A','C')),'constrained choice')
        stage='PRESERVATION'
        need(all(sha(q)==h for q,h in pins.items()),'original changed')
        need(model_stat==(M.stat().st_size,M.stat().st_mtime_ns),'model metadata changed')
        rec={'status':'EXPERIMENT_COMPLETE_REVIEW_PENDING','source':str(P),'p3b':str(prior[0]),'preserved_sha256':{str(q):h for q,h in pins.items()},'results':result,'model':str(M),'model_metadata':model_stat,'settings':{'seed':42,'temperature':0,'max_tokens':100,'context':512,'threads':2},'order':['B','W','A','C'],'grammar':'root ::= [ABC] [123]','witness_grammar':'root ::= \"Z9\"','fix01':str(fix),'creative_review':'PENDING','scope':'closed recipe selection, not free generation','android_runtime':'NOT_RUN','model_calls':3,'live_log_sha256':sha(D/'live.log')}
        write_receipt(D,rec)
        emit('=== GADGET + RALPH P3D ===')
        for k in ('B','W','A','C'):
            x=result[k];emit(k,x['route'],'choice:',json.dumps(x['raw']));emit(x['text']);emit('seconds:',x['seconds'],'calls:',x['calls'],'tokens:',x['prompt_tokens'],x['completion_tokens']);emit('finish:',repr(x.get('finish')),'failure:',repr(x.get('failure')))
        emit('PERSONALITY REVIEW PENDING; ORIGINALS VERIFIED; NO APK BAKE');emit('RECEIPT:',D/'receipt.json');emit('P3D_EXPERIMENT_COMPLETE')
    except Exception as e:
        emit('P3D HOLD:',str(e));emit('LAB:',D)
        if D is not None:
            # A rejected run is evidence, not a completed experiment.
            if (D/'live.log').exists():
                try:result=diagnostics((D/'live.log').read_text())
                except Exception:pass
            intact={str(f):f.is_file() and sha(f)==h for f,h in pins.items()}
            model_ok=M is not None and M.is_file() and model_stat==(M.stat().st_size,M.stat().st_mtime_ns)
            rec={'status':'HOLD','stage':stage,'reason':str(e),'source':str(P),'results':result,'process_exit':rc,'original_checks':intact,'originals_verified':bool(intact) and all(intact.values()),'model_metadata_unchanged':model_ok,'settings':{'seed':42,'temperature':0,'max_tokens':100,'context':512,'threads':2},'android_runtime':'NOT_RUN','logs':{f.name:sha(f) for f in D.glob('*.log')}}
            write_receipt(D,rec)
            for tag,x in result.items():emit(tag,x['route'],'finish:',repr(x.get('finish')),'failure:',repr(x.get('failure')),'received:',repr(x.get('received')))
            emit('ORIGINALS VERIFIED:',rec['originals_verified'],'RECEIPT:',D/'receipt.json')
        raise SystemExit(1)

if __name__=="__main__":main()
