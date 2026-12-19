#!/data/data/com.termux/files/usr/bin/bash
set -euo pipefail
L="$HOME/GPOS/LilBaker"
P=("$L"/KotlinLab01_*)
[ "${#P[@]}" -eq 1 ]
K="${P[0]}/kotlinc"
SDK="$HOME/GPOS/LilBaker_KeyGen/sdk/platforms/android-35/android.jar"
echo "4566663c3876e022b4fa4ced8c8697c4ab1688267f090114fd92d027b32e619b  $SDK" | sha256sum -c -
[ -f "$K/lib/kotlin-stdlib.jar" ]
D=$(mktemp -d "$L/KotlinAndroid02_XXXXXX")
cd "$D"
mkdir classes dex
cat > JavaBase.java <<'EOF'
package com.gpos.kotlinlab;
public class JavaBase {
    public static int doubleIt(int n) { return n * 2; }
}
EOF
cat > MainActivity.kt <<'EOF'
package com.gpos.kotlinlab
import android.app.Activity
import android.os.Bundle
import android.widget.TextView
class MainActivity : Activity() {
    override fun onCreate(state: Bundle?) {
        super.onCreate(state)
        val result = JavaBase.doubleIt(20) + 1
        setContentView(TextView(this).apply { text = "GPOS Kotlin + Java: $result"; textSize = 24f })
    }
}
EOF
cat > AndroidManifest.xml <<'EOF'
<manifest xmlns:android="http://schemas.android.com/apk/res/android" package="com.gpos.kotlinlab" android:versionCode="1" android:versionName="0.1">
 <uses-sdk android:minSdkVersion="29" android:targetSdkVersion="35"/>
 <application android:label="GPOS Kotlin Lab">
  <activity android:name=".MainActivity" android:exported="true">
   <intent-filter><action android:name="android.intent.action.MAIN"/><category android:name="android.intent.category.LAUNCHER"/></intent-filter>
  </activity>
 </application>
</manifest>
EOF
javac --release 8 -d classes JavaBase.java
java -Xmx512m -cp "$K/lib/*" org.jetbrains.kotlin.cli.jvm.K2JVMCompiler -kotlin-home "$K" -jvm-target 1.8 -classpath "$SDK:classes" -d classes MainActivity.kt
jar cf specimen-code.jar -C classes .
aapt2 link -I "$SDK" --manifest AndroidManifest.xml -o specimen-unsigned.apk
d8 --release --min-api 29 --lib "$SDK" --output dex specimen-code.jar "$K/lib/kotlin-stdlib.jar"
python3 - <<'PY'
import zipfile
from pathlib import Path
files = sorted(Path('dex').glob('classes*.dex'))
assert files and Path('dex/classes.dex').is_file()
assert any(b'Lcom/gpos/kotlinlab/MainActivity;' in p.read_bytes() for p in files)
with zipfile.ZipFile('specimen-unsigned.apk','a') as z:
    for p in files: z.write(p,p.name)
with zipfile.ZipFile('specimen-unsigned.apk') as z:
    assert z.testzip() is None
    assert 'AndroidManifest.xml' in z.namelist() and 'classes.dex' in z.namelist()
PY
aapt2 dump badging specimen-unsigned.apk > badging.txt
grep -F "package: name='com.gpos.kotlinlab'" badging.txt
grep -F "launchable-activity: name='com.gpos.kotlinlab.MainActivity'" badging.txt
ls -lh specimen-unsigned.apk
sha256sum specimen-unsigned.apk
printf 'APK=%s/specimen-unsigned.apk\n' "$D"
echo GPOS_KOTLIN_ANDROID_APK_PASS
