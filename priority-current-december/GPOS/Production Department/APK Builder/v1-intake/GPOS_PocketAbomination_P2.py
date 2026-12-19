#!/usr/bin/env python3
import os, re, shutil, hashlib, tempfile, subprocess, zipfile, struct, json
from pathlib import Path
L=Path.home()/"GPOS/LilBaker"
P=L/"PocketAbomination01_bx17cpj9"
Q=L/"ComposeAndroidStock03_yKnFHA"
REG="gradle/verification-metadata.xml"
APK="build/outputs/apk/release/PocketAbomination01-release-unsigned.apk"
PIN="65e7b51f7c783d6abf253382b77d7287c56e00ad1eca0f97436b8c316e0576be"
def sha(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def need(v,s):
    if not v:raise SystemExit('HOLD: '+s)
def cmd(args,cwd,log,env=None):
    with log.open('w') as f:
        r=subprocess.run(args,cwd=cwd,env=env,stdout=f,stderr=subprocess.STDOUT)
    print('\n'.join(log.read_text(errors='replace').splitlines()[-12:]),flush=True)
    return r.returncode

CORE = 'package com.gpos.pocketabomination;\nimport java.util.Locale;\nimport java.util.regex.Pattern;\npublic final class GoldenCore {\n    public interface Memory { String read(); }\n    public interface Brain { String suggest(String drink); }\n    public enum Route { FACT, UNKNOWN, HOLD, AI }\n    public static final class Result {\n        public final Route route; public final String text;\n        Result(Route route,String text){this.route=route;this.text=text;}\n    }\n    private static Result out(Route r,String s){return new Result(r,s);}\n    public static Result dispatch(String request,Memory mem,Brain brain){\n        boolean fact="What does Alex prefer?".equals(request);\n        boolean creative="Suggest a quiet evening for Alex.".equals(request);\n        if(!fact&&!creative)return out(Route.HOLD,"Unsupported or ambiguous request");\n        String drink;\n        try {drink=mem.read();} catch(RuntimeException e){return out(Route.HOLD,"Database error");}\n        if(drink==null)return out(Route.UNKNOWN,"DRINK=UNKNOWN; MUSIC=UNKNOWN");\n        if(!"Tea".equals(drink)&&!"Coffee".equals(drink))return out(Route.HOLD,"Invalid memory");\n        if(fact)return out(Route.FACT,"DRINK="+drink+"; MUSIC=Jazz");\n        try {\n            String reply=brain.suggest(drink);\n            return acceptable(reply,drink)?out(Route.AI,reply):out(Route.HOLD,"Response quality check failed");\n        } catch(RuntimeException e){return out(Route.HOLD,"AI unavailable");}\n    }\n    public static boolean acceptable(String reply,String drink){\n        if(reply==null||(!"Tea".equals(drink)&&!"Coffee".equals(drink)))return false;\n        String s=reply.trim().toLowerCase(Locale.ROOT);\n        if(!s.startsWith("alex,")||s.contains("address alex")||s.contains("suggest a quiet evening")||s.contains("both preferences"))return false;\n        String d=drink.toLowerCase(Locale.ROOT),other=d.equals("tea")?"coffee":"tea";\n        return word(s,d)&&word(s,"jazz")&&!word(s,other)&&s.matches("(?s).*\\\\b(quiet|relax|relaxing|cozy|calm)\\\\b.*")&&s.length()<=320;\n    }\n    private static boolean word(String s,String w){return Pattern.compile("\\\\b"+w+"\\\\b").matcher(s).find();}\n}\n'
CASES = 'package com.gpos.pocketabomination;\nimport static com.gpos.pocketabomination.GoldenCore.Route.*;\npublic final class GoldenCases {\n    public static final String FACT="What does Alex prefer?", CHAT="Suggest a quiet evening for Alex.";\n    public static final String ECHO="Address Alex by name.\\nSuggest a quiet evening using both preferences: **drinking tea and listening to jazz**.";\n    static final class Spy implements GoldenCore.Brain {\n        int calls; String answer; boolean fail;\n        Spy(String a){answer=a;}\n        public String suggest(String d){calls++;if(fail)throw new IllegalStateException();return answer;}\n    }\n    static void check(boolean b){if(!b)throw new AssertionError("case failed");}\n    static void run(String q, GoldenCore.Memory m, Spy s, GoldenCore.Route expected,int calls,String exact){\n        GoldenCore.Result r=GoldenCore.dispatch(q,m,s);\n        check(r.route==expected);check(s.calls==calls);if(exact!=null)check(exact.equals(r.text));\n    }\n    static Spy good(){return new Spy("Alex, let\'s enjoy a quiet evening with tea and jazz.");}\n    public static void test(int n){\n        switch(n){\n        case 1:run(FACT,()->"Tea",good(),FACT_ROUTE(),0,"DRINK=Tea; MUSIC=Jazz");break;\n        case 2:run(FACT,()->null,good(),UNKNOWN,0,"DRINK=UNKNOWN; MUSIC=UNKNOWN");break;\n        case 3:run(FACT,()->"Coffee",good(),FACT_ROUTE(),0,"DRINK=Coffee; MUSIC=Jazz");break;\n        case 4:run(FACT,()->"",good(),HOLD,0,null);break;\n        case 5:run("Tell me everything.",()->"Tea",good(),HOLD,0,null);break;\n        case 6:run(FACT+" "+CHAT,()->"Tea",good(),HOLD,0,null);break;\n        case 7:run(CHAT,()->null,good(),UNKNOWN,0,null);break;\n        case 8:run(FACT,()->{throw new IllegalStateException();},good(),HOLD,0,null);break;\n        case 9:run(CHAT,()->"Tea",good(),AI,1,"Alex, let\'s enjoy a quiet evening with tea and jazz.");break;\n        case 10:run(CHAT,()->"Tea",new Spy(ECHO),HOLD,1,null);break;\n        case 11:run(CHAT,()->"Tea",new Spy("Alex, enjoy a quiet evening with coffee and jazz."),HOLD,1,null);break;\n        case 12:Spy s=good();s.fail=true;run(CHAT,()->"Tea",s,HOLD,1,null);break;\n        case 13:run(CHAT,()->"Tea",new Spy("Alex, let\'s have tea and jazz at a loud concert."),HOLD,1,null);break;\n        default:throw new AssertionError();\n        }\n    }\n    private static GoldenCore.Route FACT_ROUTE(){return GoldenCore.Route.FACT;}\n    public static void main(String[] args){for(int i=1;i<=13;i++){test(i);System.out.println("CASE "+i+" PASS");}System.out.println("CORE 13/13 PASS");}\n}\n'
UI = 'package com.gpos.pocketabomination\n\nimport android.os.Bundle\nimport androidx.activity.ComponentActivity\nimport androidx.activity.compose.setContent\nimport androidx.compose.foundation.layout.*\nimport androidx.compose.foundation.rememberScrollState\nimport androidx.compose.foundation.verticalScroll\nimport androidx.compose.material3.*\nimport androidx.compose.runtime.*\nimport androidx.compose.ui.Modifier\nimport androidx.compose.ui.unit.dp\nimport androidx.room.Room\n\nclass MainActivity : ComponentActivity() {\n    override fun onCreate(savedInstanceState: Bundle?) {\n        super.onCreate(savedInstanceState)\n        setContent {\n            MaterialTheme {\n                var result by remember { mutableStateOf("No test run") }\n                var busy by remember { mutableStateOf(false) }\n                fun runLab(action: String) {\n                    busy = true\n                    Thread {\n                        val output = try {\n                            val db = Room.databaseBuilder(applicationContext,\n                                MemoryDb::class.java, "pocket_lab02.db").build()\n                            try {\n                                val dao = db.memory()\n                                when (action) {\n                                    "Tea", "Coffee" -> { dao.save(MemoryItem(1, action)); "Saved: $action" }\n                                    "Clear" -> { dao.clear(); "Memory cleared" }\n                                    else -> {\n                                        var calls = 0\n                                        val request = if(action == "Fact") "What does Alex prefer?"\n                                            else "Suggest a quiet evening for Alex."\n                                        val r = GoldenCore.dispatch(request, { dao.recall(1) }, { drink ->\n                                            calls++\n                                            if(action == "Echo") "Address Alex by name.\\nSuggest a quiet evening using both preferences: **drinking tea and listening to jazz**."\n                                            else "Alex, let\'s enjoy a quiet evening with ${drink.lowercase()} and jazz."\n                                        })\n                                        "${r.route}: ${r.text}\\nSimulated brain calls: $calls"\n                                    }\n                                }\n                            } finally { db.close() }\n                        } catch(e: Exception) { "HOLD: local operation failed" }\n                        runOnUiThread { if(!isDestroyed) { result = output; busy = false } }\n                    }.start()\n                }\n                Surface(modifier = Modifier.fillMaxSize()) {\n                    Column(Modifier.statusBarsPadding().navigationBarsPadding().verticalScroll(rememberScrollState()).padding(20.dp), verticalArrangement=Arrangement.spacedBy(8.dp)) {\n                        Text("POCKET ABOMINATION", style=MaterialTheme.typography.headlineSmall)\n                        Text("P2 • Native routing lab")\n                        Text("Fictional profile: Alex / Jazz. AI is simulated; no network.")\n                        HorizontalDivider()\n                        listOf("Tea" to "Save tea", "Coffee" to "Save coffee", "Clear" to "Clear memory", "Fact" to "Read preference", "Chat" to "Test simulated conversation", "Echo" to "Test rejected instruction echo").forEach { (action, label) ->\n                            Button(onClick={runLab(action)},enabled=!busy,modifier=Modifier.fillMaxWidth()) { Text(label) }\n                        }\n                        Text(if(busy) "Working…" else result)\n                    }\n                }\n            }\n        }\n    }\n}\n'

def main():
    need((P/APK).is_file() and sha(P/APK)==PIN,'P1 APK fingerprint')
    need(sha(P/REG)==sha(Q/REG),'register mismatch')
    subprocess.run(['sha256sum','-c','admitted.sha256'],cwd=Q,check=True,stdout=subprocess.DEVNULL)
    stock=list(L.glob('DoorbellStock_v01_*'));need(len(stock)==1,'stock selection')
    S=stock[0]; G=S/'gradle-8.10.2/bin/gradle'; SDK=L/'DoorbellSDK_FIX03_r65g5u84/sdk'
    AAPT=shutil.which('aapt2');need(G.is_file() and AAPT and (SDK/'platforms/android-35/android.jar').is_file(),'equipment')
    for name in ('llama-server','llama-cli'):
        need(subprocess.run(['pgrep','-x',name],stdout=subprocess.DEVNULL).returncode==1,'stop existing AI first')
    archive=S/'gradle-bin.zip'
    need(archive.is_file() and sha(archive)=='31c55713e40233a8303827ceb42ca48a47267a0ad4bab9177123121e71524c26','JUnit donor archive identity')
    files=['build.gradle','settings.gradle','gradle.properties',REG,APK]
    files += [str(p.relative_to(P)) for p in (P/'src').rglob('*') if p.is_file()]
    need(all((P/f).is_file() and not (P/f).is_symlink() for f in files),'P1 source files')
    pins={f:sha(P/f) for f in files}; regpin=sha(Q/REG)
    D=Path(tempfile.mkdtemp(prefix='PocketAbomination02_',dir=L)); print('LAB:',D,flush=True)
    for f in files:
        if f==APK:continue
        dst=D/f;dst.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(P/f,dst)
    b=(D/'build.gradle').read_text();need(b.count('com.gpos.pocketabomination.lab01')==1,'package anchor')
    (D/'build.gradle').write_text(b.replace('com.gpos.pocketabomination.lab01','com.gpos.pocketabomination.lab02'))
    (D/'settings.gradle').write_text("rootProject.name = 'PocketAbomination02'\n")
    J=D/'src/main/java/com/gpos/pocketabomination'
    (J/'GoldenCore.java').write_text(CORE)
    (J/'MainActivity.kt').write_text(UI)
    dao=J/'MemoryDao.java';a=dao.read_text();need(a.count('String recall(int id);')==1,'DAO anchor');dao.write_text(a.replace('String recall(int id);','String recall(int id);\n    @Query("DELETE FROM memory") void clear();'))
    T=D/'qa';T.mkdir();(T/'GoldenCases.java').write_text(CASES)
    (T/'GoldenJUnit.java').write_text('package com.gpos.pocketabomination;\nimport org.junit.Test;\npublic class GoldenJUnit {\n'+''.join('@Test public void case%02d(){ GoldenCases.test(%d); }\n'%(n,n) for n in range(1,14))+'}\n')
    jars=[]
    with zipfile.ZipFile(archive) as z:
        for n in ('junit-4.13.2.jar','hamcrest-core-1.3.jar'):
            matches=[x for x in z.namelist() if x.endswith('/'+n)];need(len(matches)==1,'JUnit archive member '+n)
            dst=T/n;dst.write_bytes(z.read(matches[0]));jars.append(str(dst))
    cp=os.pathsep.join(jars); C=T/'classes';C.mkdir()
    print('=== MAYYA JUNIT ===',flush=True)
    need(cmd(['javac','-cp',cp,'-d',str(C),str(J/'GoldenCore.java'),str(T/'GoldenCases.java'),str(T/'GoldenJUnit.java')],D,T/'compile.log')==0,'JUnit compile')
    need(cmd(['java','-cp',str(C)+os.pathsep+cp,'org.junit.runner.JUnitCore','com.gpos.pocketabomination.GoldenJUnit'],D,T/'junit.log')==0,'JUnit tests')
    need('OK (13 tests)' in (T/'junit.log').read_text(),'JUnit count')
    # Deliberately defective checker must be caught by the actual echo fixture.
    mut=T/'mutant';mut.mkdir();MC=mut/'classes';MC.mkdir()
    anchor='if(reply==null||'
    need(CORE.count(anchor)==1,'mutation anchor')
    (mut/'GoldenCore.java').write_text(CORE.replace(anchor,'if(reply!=null && reply.startsWith("Address Alex by name."))return true;\n        '+anchor))
    need(cmd(['javac','-cp',cp,'-d',str(MC),str(mut/'GoldenCore.java'),str(T/'GoldenCases.java'),str(T/'GoldenJUnit.java')],D,mut/'compile.log')==0,'mutant compile')
    rc=cmd(['java','-cp',str(MC)+os.pathsep+cp,'org.junit.runner.JUnitCore','com.gpos.pocketabomination.GoldenJUnit'],D,mut/'junit.log')
    mt=(mut/'junit.log').read_text();need(rc==1 and 'case10(' in mt and 'Tests run: 13,  Failures: 1' in mt,'mutant not isolated')
    print('QA: 13/13; ECHO MUTANT REJECTED',flush=True)
    env=os.environ.copy();env.update(GRADLE_USER_HOME=str(S/'gradle-home'),ANDROID_HOME=str(SDK),ANDROID_SDK_ROOT=str(SDK))
    print('=== STRICT OFFLINE BAKE ===',flush=True)
    need(cmd(['sh',str(G),'--offline','--dependency-verification=strict','--no-daemon','--max-workers=1','-Dorg.gradle.native=false','assembleRelease'],D,D/'bake.log',env)==0,'P2 build')
    A=list(D.glob('build/outputs/apk/release/*-unsigned.apk'));need(len(A)==1,'APK selection')
    with zipfile.ZipFile(A[0]) as z:
        need(z.testzip() is None,'APK CRC'); classes=set()
        for n in z.namelist():
            if not re.fullmatch(r'classes(?:[0-9]+)?\.dex',n):continue
            data=z.read(n);need(data[:4]==b'dex\n','DEX magic')
            u=lambda p:struct.unpack_from('<I',data,p)[0]
            sc,so,tc,to=struct.unpack_from('<4I',data,56);cc,co=struct.unpack_from('<2I',data,96)
            for i in range(cc):
                ti=u(co+32*i);need(ti<tc,'DEX type');si=u(to+4*ti);need(si<sc,'DEX string');p=u(so+4*si)
                while data[p]&128:p+=1
                p+=1;classes.add(data[p:data.index(b'\0',p)].decode('ascii',errors='replace'))
        for c in ['com/gpos/pocketabomination/GoldenCore','com/gpos/pocketabomination/MainActivity','com/gpos/pocketabomination/MemoryDb_Impl','androidx/compose/runtime/Composer','okhttp3/OkHttpClient','retrofit2/Retrofit']:
            need('L'+c+';' in classes,'missing class '+c)
    badging=subprocess.check_output([AAPT,'dump','badging',str(A[0])],text=True);(D/'badging.txt').write_text(badging)
    need("package: name='com.gpos.pocketabomination.lab02'" in badging and "launchable-activity: name='com.gpos.pocketabomination.MainActivity'" in badging,'identity')
    need(all(sha(P/f)==h for f,h in pins.items()) and sha(D/REG)==regpin and sha(Q/REG)==regpin,'protected pins')
    rec={'p1_apk':PIN,'apk':str(A[0]),'sha256':sha(A[0]),'junit':13,'echo_mutant_rejected':True,'model_calls':0,'runtime':'NOT_RUN','original_pins':pins,'register':regpin,'qa_logs':{str(f.relative_to(D)):sha(f) for f in T.rglob('*.log')}}
    (D/'receipt.json').write_text(json.dumps(rec,indent=2))
    print('APK:',A[0]);print('SHA256:',rec['sha256']);print('ORIGINALS: VERIFIED');print('QWEN CALLS: 0');print('POCKET_ABOMINATION_P2_PASS')

if __name__=='__main__':main()
