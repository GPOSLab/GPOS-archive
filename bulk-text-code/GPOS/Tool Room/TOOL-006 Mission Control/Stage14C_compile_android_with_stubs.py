from pathlib import Path
import subprocess, sys, re, shutil
root=Path(__file__).resolve().parents[1]
stubs=root/'test'/'android_stubs'
files={
'android/content/Context.java':'''package android.content; import android.content.pm.PackageManager; public class Context {public static final int MODE_PRIVATE=0; public Context getApplicationContext(){return this;} public SharedPreferences getSharedPreferences(String n,int m){return null;} public int checkSelfPermission(String p){return 0;} public PackageManager getPackageManager(){return null;}public ComponentName startService(Intent i){return null;}}''',
'android/content/ComponentName.java':'package android.content;public class ComponentName {}',
'android/content/Intent.java':'''package android.content;public class Intent {public Intent(String a){}public Intent setClassName(String p,String c){return this;}public Intent putExtra(String k,String v){return this;}public Intent putExtra(String k,String[] v){return this;}public Intent putExtra(String k,boolean v){return this;}}''',
'android/content/SharedPreferences.java':'''package android.content;import java.util.Map;public interface SharedPreferences {boolean contains(String k);Map<String,?> getAll();Editor edit();interface Editor {Editor putBoolean(String k, boolean b); boolean commit();}}''',
'android/content/pm/PackageInfo.java':'''package android.content.pm;public class PackageInfo {public SigningInfo signingInfo;}''',
'android/content/pm/SigningInfo.java':'''package android.content.pm;public class SigningInfo {public Signature[] getApkContentsSigners(){return null;}}''',
'android/content/pm/Signature.java':'''package android.content.pm;public class Signature {public byte[] toByteArray(){return null;}}''',
'android/content/pm/PackageManager.java':'''package android.content.pm;public class PackageManager {public static final int PERMISSION_GRANTED=0,GET_SIGNING_CERTIFICATES=134217728;public PackageInfo getPackageInfo(String p,int flags){return null;}}''',
'androidx/annotation/NonNull.java':'package androidx.annotation;public @interface NonNull {}',
'androidx/work/Worker.java':'''package androidx.work;import android.content.Context;public abstract class Worker {public Worker(Context c,WorkerParameters p){}public Context getApplicationContext(){return null;}public Data getInputData(){return null;}public abstract Result doWork();public static class Result {public static Result success(){return new Result();}public static Result failure(){return new Result();}}}''',
'androidx/work/WorkerParameters.java':'package androidx.work;public class WorkerParameters {}',
'androidx/work/Data.java':'''package androidx.work;public class Data {public String getString(String k){return null;}public static class Builder {public Builder putString(String a,String b){return this;}public Data build(){return new Data();}}}''',
'androidx/work/OneTimeWorkRequest.java':'''package androidx.work;public class OneTimeWorkRequest {public static class Builder {public Builder(Class<?> c){}public Builder setInputData(Data d){return this;}public Builder addTag(String t){return this;}public OneTimeWorkRequest build(){return new OneTimeWorkRequest();}}}''',
'androidx/work/WorkManager.java':'''package androidx.work;import android.content.Context;public class WorkManager {public static WorkManager getInstance(Context c){return new WorkManager();}public void enqueueUniqueWork(String n,ExistingWorkPolicy p,OneTimeWorkRequest w){}}''',
'androidx/work/ExistingWorkPolicy.java':'package androidx.work;public enum ExistingWorkPolicy {KEEP}',
'com/google/firebase/messaging/FirebaseMessagingService.java':'''package com.google.firebase.messaging;import android.content.Context;public class FirebaseMessagingService extends Context {public void onMessageReceived(RemoteMessage m){}public void onNewToken(String t){}}''',
'com/google/firebase/messaging/RemoteMessage.java':'''package com.google.firebase.messaging;import java.util.Map;public class RemoteMessage {public Object getNotification(){return null;}public Map<String,String> getData(){return null;}}''',
'org/json/JSONObject.java':'''package org.json;public class JSONObject {public JSONObject(String s){}public int length(){return 0;}public boolean has(String s){return false;}public String getString(String s){return "";}public long getLong(String s){return 0;}}'''
}
for p,t in files.items():
 q=stubs/p;q.parent.mkdir(parents=True,exist_ok=True);q.write_text(t+'\n')
sources=list(stubs.rglob('*.java'))+list((root/'android').rglob('*.java'))+[root/'java/com/gpos/wake/WakeGate.java']
args=['javac','--release','8','-d',str(root/'classes_android')]+[str(x) for x in sources]
p=subprocess.run(args,capture_output=True,text=True)
if p.returncode: print(p.stdout,p.stderr);sys.exit(p.returncode)
print('STAGE14C_ANDROID_ADAPTER_JAVA8_STUB_COMPILE_PASS='+str(len(sources)))
