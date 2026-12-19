#!/data/data/com.termux/files/usr/bin/bash
set -euo pipefail
shopt -s nullglob
L="$HOME/GPOS/LilBaker"
S=("$L"/DoorbellStock_v01_*)
[ "${#S[@]}" -eq 1 ]
Q="$L/NetworkStock01_XNnQYH"
K="$L/RoomStock01_xnNc5c"
[ -s "$Q/admitted.sha256" ]
grep -q '^BUILD SUCCESSFUL' "$Q/stock-offline.log"
grep -q '^NETWORK_STOCK_RESOLVED_okHttpStock=7$' "$Q/stock-offline.log"
grep -q '^NETWORK_STOCK_RESOLVED_retrofitStock=3$' "$Q/stock-offline.log"
(cd "$Q"; sha256sum -c admitted.sha256)
(cd "$K"; sha256sum -c admitted.sha256)
cmp "$Q/baseline.xml" "$K/gradle/verification-metadata.xml"
G="${S[0]}/gradle-8.10.2/bin/gradle"
SDK="$L/DoorbellSDK_FIX03_r65g5u84/sdk"
[ -f "$G" ] && [ -f "$SDK/platforms/android-35/android.jar" ]
AAPT=$(command -v aapt2)
export GRADLE_USER_HOME="${S[0]}/gradle-home"
export ANDROID_HOME="$SDK" ANDROID_SDK_ROOT="$SDK"
D=$(mktemp -d "$L/NetworkGradle02_XXXXXX")
cd "$D"
printf 'LAB=%s\n' "$D"
mkdir -p gradle src/main/java/com/gpos/networklab
cp "$Q/gradle/verification-metadata.xml" gradle/
cat > settings.gradle <<'EOF'
rootProject.name = 'GPOSNetworkGradle02'
EOF
cat > gradle.properties <<EOF
org.gradle.jvmargs=-Xmx768m -Dfile.encoding=UTF-8
org.gradle.daemon=false
org.gradle.workers.max=1
android.useAndroidX=true
android.aapt2FromMavenOverride=$AAPT
EOF
cat > build.gradle <<'EOF'
buildscript {
    repositories { google(); mavenCentral() }
    dependencies { classpath 'com.android.tools.build:gradle:8.7.3' }
}
apply plugin: 'com.android.application'
repositories {
    google { content { includeGroupByRegex('androidx[.].*'); includeGroupByRegex('com[.]android[.].*'); includeGroup('com.android') } }
    mavenCentral { content { excludeGroupByRegex('androidx[.].*'); excludeGroupByRegex('com[.]android[.].*'); excludeGroup('com.android') } }
}
android {
    namespace 'com.gpos.networklab'
    compileSdk 35
    defaultConfig {
        applicationId 'com.gpos.networklab.gradle02'
        minSdk 29
        targetSdk 35
        versionCode 1
        versionName '0.1'
    }
    compileOptions {
        sourceCompatibility JavaVersion.VERSION_1_8
        targetCompatibility JavaVersion.VERSION_1_8
    }
    buildTypes { release { minifyEnabled false; signingConfig null } }
}
dependencies {
    implementation 'com.squareup.okhttp3:okhttp:4.12.0'
    implementation 'com.squareup.retrofit2:retrofit:2.11.0'
}
EOF
cat > src/main/AndroidManifest.xml <<'EOF'
<manifest xmlns:android="http://schemas.android.com/apk/res/android">
 <application android:label="GPOS Network Lab">
  <activity android:name="com.gpos.networklab.MainActivity" android:exported="true">
   <intent-filter><action android:name="android.intent.action.MAIN"/><category android:name="android.intent.category.LAUNCHER"/></intent-filter>
  </activity>
 </application>
</manifest>
EOF
J=src/main/java/com/gpos/networklab
cat > "$J/MainActivity.java" <<'EOF'
package com.gpos.networklab;
import android.app.Activity;
import android.os.Bundle;
import android.widget.TextView;
import okhttp3.*;
import retrofit2.Retrofit;
import retrofit2.Call;
import retrofit2.http.GET;
public class MainActivity extends Activity {
    public interface Api { @GET("stock") Call<ResponseBody> stock(); }
    @Override public void onCreate(Bundle state) {
        super.onCreate(state);
        TextView view=new TextView(this);
        setContentView(view);
        new Thread(() -> {
            String result;
            try {
                OkHttpClient client=new OkHttpClient.Builder().addInterceptor(chain -> {
                    if (!chain.request().url().toString().equals("https://example.invalid/stock")) throw new java.io.IOException("Unexpected URL");
                    return new okhttp3.Response.Builder().request(chain.request()).protocol(Protocol.HTTP_1_1).code(200).message("OK").body(ResponseBody.create(MediaType.parse("text/plain"),"stock=12")).build();
                }).build();
                Api api=new Retrofit.Builder().baseUrl("https://example.invalid/").client(client).build().create(Api.class);
                retrofit2.Response<ResponseBody> response=api.stock().execute();
                if (!response.isSuccessful() || response.body()==null) throw new AssertionError("response");
                try(ResponseBody body=response.body()) { if (!"stock=12".equals(body.string())) throw new AssertionError("body"); }
                result="GPOS_NETWORK_MOCK_RUNTIME_PASS";
            } catch(Exception | AssertionError e) { result="NETWORK_RUNTIME_FAIL: "+e; }
            final String message=result;
            runOnUiThread(() -> view.setText(message));
        }).start();
    }
}
EOF
sh "$G" --offline --dependency-verification=strict --no-daemon --max-workers=1 -Dorg.gradle.native=false assembleRelease 2>&1 | tee bake.log
A=(build/outputs/apk/release/*-unsigned.apk)
[ "${#A[@]}" -eq 1 ]
python3 - "${A[0]}" <<'PY'
import sys, zipfile
with zipfile.ZipFile(sys.argv[1]) as z:
    assert z.testzip() is None
    assert 'AndroidManifest.xml' in z.namelist() and 'classes.dex' in z.namelist()
    dex=[z.read(n) for n in z.namelist() if n.startswith('classes') and n.endswith('.dex')]
    for cls in ('Lcom/gpos/networklab/MainActivity;', 'Lokhttp3/OkHttpClient;', 'Lretrofit2/Retrofit;'):
        assert any(cls.encode() in d for d in dex), cls
print('NETWORK_CLASSES_PACKAGED')
PY
"$AAPT" dump badging "${A[0]}" > badging.txt
grep -F "package: name='com.gpos.networklab.gradle02'" badging.txt
grep -F "launchable-activity: name='com.gpos.networklab.MainActivity'" badging.txt
cmp gradle/verification-metadata.xml "$Q/gradle/verification-metadata.xml"
ls -lh "${A[0]}"
sha256sum "${A[0]}"
printf 'GPOS_NETWORK_GRADLE_APK_PASS\nLAB=%s\n' "$D"
