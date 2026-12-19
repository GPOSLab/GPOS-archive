#!/data/data/com.termux/files/usr/bin/bash
set -euo pipefail
shopt -s nullglob
L="$HOME/GPOS/LilBaker"
S=("$L"/DoorbellStock_v01_*)
[ "${#S[@]}" -eq 1 ]
M="$L/MaterialStock01_ErQfv2"
Q=()
for q in "$L"/ComposeStock01_*; do
    if [ -s "$q/admitted.sha256" ] && [ -s "$q/stock-offline.log" ] && cmp -s "$M/gradle/verification-metadata.xml" "$q/baseline.xml" && grep -q '^BUILD SUCCESSFUL' "$q/stock-offline.log" && grep -q '^COMPOSE_STOCK_RESOLVED_composeStock=56$' "$q/stock-offline.log" && grep -q '^COMPOSE_STOCK_RESOLVED_compilerStock=23$' "$q/stock-offline.log"; then Q+=("$q"); fi
done
[ "${#Q[@]}" -eq 1 ] || { echo 'HOLD: need unique qualified Compose stock'; exit 1; }
Q="${Q[0]}"
(cd "$M"; sha256sum -c admitted.sha256)
(cd "$Q"; sha256sum -c admitted.sha256)
G="${S[0]}/gradle-8.10.2/bin/gradle"
SDK="$L/DoorbellSDK_FIX03_r65g5u84/sdk"
[ -f "$G" ] && [ -f "$SDK/platforms/android-35/android.jar" ]
AAPT=$(command -v aapt2)
export GRADLE_USER_HOME="${S[0]}/gradle-home"
export ANDROID_HOME="$SDK" ANDROID_SDK_ROOT="$SDK"
D=$(mktemp -d "$L/ComposeGradle02_XXXXXX")
cd "$D"
printf 'LAB=%s\n' "$D"
mkdir -p gradle src/main/java/com/gpos/composelab
cp "$Q/gradle/verification-metadata.xml" gradle/
cat > settings.gradle <<'EOF'
rootProject.name = 'GPOSComposeGradle02'
EOF
cat > gradle.properties <<EOF
org.gradle.jvmargs=-Xmx768m -Dfile.encoding=UTF-8
org.gradle.daemon=false
org.gradle.workers.max=1
kotlin.compiler.execution.strategy=in-process
android.useAndroidX=true
android.aapt2FromMavenOverride=$AAPT
EOF
cat > build.gradle <<'EOF'
buildscript {
    repositories { google(); mavenCentral() }
    dependencies {
        classpath 'com.android.tools.build:gradle:8.7.3'
        classpath 'org.jetbrains.kotlin:kotlin-gradle-plugin:2.1.21'
        classpath 'org.jetbrains.kotlin:compose-compiler-gradle-plugin:2.1.21'
    }
}
apply plugin: 'com.android.application'
apply plugin: 'org.jetbrains.kotlin.android'
apply plugin: 'org.jetbrains.kotlin.plugin.compose'
repositories {
    google { content { includeGroupByRegex('androidx[.].*'); includeGroupByRegex('com[.]android[.].*'); includeGroup('com.android'); includeGroup('com.google.android.material') } }
    mavenCentral { content { excludeGroupByRegex('androidx[.].*'); excludeGroupByRegex('com[.]android[.].*'); excludeGroup('com.android'); excludeGroup('com.google.android.material') } }
}
android {
    namespace 'com.gpos.composelab'
    compileSdk 35
    defaultConfig {
        applicationId 'com.gpos.composelab.gradle02'
        minSdk 29
        targetSdk 35
        versionCode 1
        versionName '0.1'
    }
    buildFeatures { compose true }
    compileOptions {
        sourceCompatibility JavaVersion.VERSION_1_8
        targetCompatibility JavaVersion.VERSION_1_8
    }
    kotlinOptions { jvmTarget = '1.8' }
    buildTypes { release { minifyEnabled false; signingConfig null } }
}
dependencies {
    implementation 'androidx.compose.ui:ui-android:1.7.8'
    implementation 'androidx.compose.foundation:foundation-android:1.7.8'
    implementation 'androidx.compose.material3:material3-android:1.3.2'
    implementation 'androidx.activity:activity-compose:1.9.3'
}
tasks.register('inspectAndroidVariants') {
    doLast {
        def bad = []
        ['releaseCompileClasspath','releaseRuntimeClasspath'].each { n ->
            def cfg = configurations.getByName(n)
            cfg.resolve()
            cfg.incoming.resolutionResult.allComponents.each { c ->
                def id = c.moduleVersion
                if (id != null) {
                    println("ANDROID_GRAPH ${n} ${id}")
                    if (id.group.startsWith('androidx.compose.') && (id.name.endsWith('-desktop') || id.name.endsWith('-jvmstubs'))) bad.add("${n}: ${id}")
                }
            }
        }
        if (!bad.empty) throw new GradleException('HOLD non-Android Compose variants: '+bad.join(', '))
        println('GPOS_COMPOSE_ANDROID_GRAPH_PASS')
    }
}
preBuild.dependsOn tasks.named('inspectAndroidVariants')
EOF
cat > src/main/AndroidManifest.xml <<'EOF'
<manifest xmlns:android="http://schemas.android.com/apk/res/android">
 <application android:label="GPOS Compose Lab" android:theme="@android:style/Theme.Material.Light.NoActionBar">
  <activity android:name="com.gpos.composelab.MainActivity" android:exported="true">
   <intent-filter><action android:name="android.intent.action.MAIN"/><category android:name="android.intent.category.LAUNCHER"/></intent-filter>
  </activity>
 </application>
</manifest>
EOF
cat > src/main/java/com/gpos/composelab/MainActivity.kt <<'EOF'
package com.gpos.composelab

import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.padding
import androidx.compose.material3.Button
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.ui.Modifier
import androidx.compose.ui.unit.dp

class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContent { MaterialTheme { StockCounter() } }
    }
}

@Composable
private fun StockCounter() {
    val stock = remember { mutableStateOf(0) }
    Column(Modifier.padding(24.dp)) {
        Text("GPOS Compose Lab")
        Text("Stock: ${stock.value}")
        Button(onClick = { stock.value += 1 }) { Text("Add one") }
    }
}
EOF
# Strict offline build: no automatic admission, no signing, no installation.
sh "$G" --offline --dependency-verification=strict --no-daemon --max-workers=1 -Dorg.gradle.native=false assembleRelease 2>&1 | tee bake.log
A=(build/outputs/apk/release/*-unsigned.apk)
[ "${#A[@]}" -eq 1 ]
python3 - "${A[0]}" <<'PY'
import sys, zipfile, struct, re
# Read actual DEX class definitions, rather than just matching string references.
def definitions(b):
    assert b[:4] == b'dex\n', 'unexpected DEX format'
    u=lambda p: struct.unpack_from('<I',b,p)[0]
    s_count,s_off,t_count,t_off=struct.unpack_from('<4I',b,56)
    c_count,c_off=struct.unpack_from('<2I',b,96)
    for i in range(c_count):
        type_index=u(c_off+32*i)
        assert type_index<t_count
        string_index=u(t_off+4*type_index)
        assert string_index<s_count
        p=u(s_off+4*string_index)
        while b[p]&128: p+=1
        p+=1
        yield b[p:b.index(b'\0',p)].decode('ascii',errors='replace')
with zipfile.ZipFile(sys.argv[1]) as z:
    assert z.testzip() is None
    assert 'AndroidManifest.xml' in z.namelist() and 'classes.dex' in z.namelist()
    classes=set()
    for n in z.namelist():
        if re.fullmatch(r'classes(?:[0-9]+)?\.dex',n): classes.update(definitions(z.read(n)))
    for c in ('Lcom/gpos/composelab/MainActivity;', 'Landroidx/compose/runtime/Composer;', 'Landroidx/compose/ui/platform/AndroidComposeView;', 'Landroidx/compose/material3/MaterialThemeKt;'):
        assert c in classes, 'HOLD missing defined class: '+c
print('COMPOSE_ANDROID_CLASSES_DEFINED')
PY
"$AAPT" dump badging "${A[0]}" > badging.txt
grep -F "package: name='com.gpos.composelab.gradle02'" badging.txt
grep -F "launchable-activity: name='com.gpos.composelab.MainActivity'" badging.txt
grep -q '^GPOS_COMPOSE_ANDROID_GRAPH_PASS$' bake.log
grep -E '^> Task :compileReleaseKotlin$' bake.log
cmp gradle/verification-metadata.xml "$Q/gradle/verification-metadata.xml"
ls -lh "${A[0]}"
sha256sum "${A[0]}"
printf 'GPOS_COMPOSE_GRADLE_APK_PASS\nLAB=%s\n' "$D"
