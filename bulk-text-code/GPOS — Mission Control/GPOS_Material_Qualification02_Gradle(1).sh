#!/data/data/com.termux/files/usr/bin/bash
set -euo pipefail
shopt -s nullglob
L="$HOME/GPOS/LilBaker"
S=("$L"/DoorbellStock_v01_*)
[ "${#S[@]}" -eq 1 ]
Q="$L/MaterialStock01_ErQfv2"
K="$L/NetworkStock01_XNnQYH"
[ -s "$Q/admitted.sha256" ]
grep -q '^BUILD SUCCESSFUL' "$Q/stock-offline.log"
grep -q '^MATERIAL_STOCK_RESOLVED_materialStock=57$' "$Q/stock-offline.log"
(cd "$Q"; sha256sum -c admitted.sha256)
(cd "$K"; sha256sum -c admitted.sha256)
cmp "$Q/baseline.xml" "$K/gradle/verification-metadata.xml"
G="${S[0]}/gradle-8.10.2/bin/gradle"
SDK="$L/DoorbellSDK_FIX03_r65g5u84/sdk"
[ -f "$G" ] && [ -f "$SDK/platforms/android-35/android.jar" ]
AAPT=$(command -v aapt2)
export GRADLE_USER_HOME="${S[0]}/gradle-home"
export ANDROID_HOME="$SDK" ANDROID_SDK_ROOT="$SDK"
D=$(mktemp -d "$L/MaterialGradle02_XXXXXX")
cd "$D"
printf 'LAB=%s\n' "$D"
mkdir -p gradle src/main/java/com/gpos/materiallab
cp "$Q/gradle/verification-metadata.xml" gradle/
cat > settings.gradle <<'EOF'
rootProject.name = 'GPOSMaterialGradle02'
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
    google { content { includeGroupByRegex('androidx[.].*'); includeGroupByRegex('com[.]android[.].*'); includeGroup('com.android'); includeGroup('com.google.android.material') } }
    mavenCentral { content { excludeGroupByRegex('androidx[.].*'); excludeGroupByRegex('com[.]android[.].*'); excludeGroup('com.android'); excludeGroup('com.google.android.material') } }
}
android {
    namespace 'com.gpos.materiallab'
    compileSdk 35
    defaultConfig {
        applicationId 'com.gpos.materiallab.gradle02'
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
    implementation 'com.google.android.material:material:1.12.0'
}
EOF
cat > src/main/AndroidManifest.xml <<'EOF'
<manifest xmlns:android="http://schemas.android.com/apk/res/android">
 <application android:label="GPOS Material Lab" android:theme="@style/Theme.MaterialComponents.DayNight.NoActionBar">
  <activity android:name="com.gpos.materiallab.MainActivity" android:exported="true">
   <intent-filter><action android:name="android.intent.action.MAIN"/><category android:name="android.intent.category.LAUNCHER"/></intent-filter>
  </activity>
 </application>
</manifest>
EOF
J=src/main/java/com/gpos/materiallab
cat > "$J/MainActivity.java" <<'EOF'
package com.gpos.materiallab;
import androidx.appcompat.app.AppCompatActivity;
import android.os.Bundle;
import android.widget.LinearLayout;
import android.widget.TextView;
import com.google.android.material.button.MaterialButton;
import com.google.android.material.card.MaterialCardView;
import com.google.android.material.dialog.MaterialAlertDialogBuilder;
public class MainActivity extends AppCompatActivity {
    @Override public void onCreate(Bundle state) {
        super.onCreate(state);
        LinearLayout layout=new LinearLayout(this);
        layout.setOrientation(LinearLayout.VERTICAL);
        MaterialCardView card=new MaterialCardView(this);
        TextView label=new TextView(this);
        label.setText("GPOS Material Lab");
        card.addView(label);
        layout.addView(card);
        MaterialButton button=new MaterialButton(this);
        button.setText("Inspect stock");
        layout.addView(button);
        button.setOnClickListener(v -> new MaterialAlertDialogBuilder(this).setTitle("Stock").setMessage("Material UI specimen").setPositiveButton("OK",null).show());
        setContentView(layout);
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
    for cls in ('Lcom/gpos/materiallab/MainActivity;', 'Lcom/google/android/material/button/MaterialButton;', 'Lcom/google/android/material/card/MaterialCardView;', 'Lcom/google/android/material/dialog/MaterialAlertDialogBuilder;'):
        assert any(cls.encode() in d for d in dex), cls
print('MATERIAL_CLASSES_PACKAGED')
PY
"$AAPT" dump badging "${A[0]}" > badging.txt
grep -F "package: name='com.gpos.materiallab.gradle02'" badging.txt
grep -F "launchable-activity: name='com.gpos.materiallab.MainActivity'" badging.txt
cmp gradle/verification-metadata.xml "$Q/gradle/verification-metadata.xml"
ls -lh "${A[0]}"
sha256sum "${A[0]}"
printf 'GPOS_MATERIAL_GRADLE_APK_PASS\nLAB=%s\n' "$D"
