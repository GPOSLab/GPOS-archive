#!/data/data/com.termux/files/usr/bin/bash
(
set -euo pipefail
L="$HOME/GPOS/LilBaker"
P="$L/NativeLab01_79SBQN"
SDK="$HOME/GPOS/LilBaker_KeyGen/sdk/platforms/android-35/android.jar"
echo "3e1ddc9a2a9acf1efdb81077797886ef3ccda1e46a97234e2c4d125666212d49  $P/build/libgposnative.so" | sha256sum -c -
echo "4566663c3876e022b4fa4ced8c8697c4ab1688267f090114fd92d027b32e619b  $SDK" | sha256sum -c -
for t in clang clang++ javac java aapt2 d8 zipalign python3; do command -v "$t" >/dev/null || { echo "HOLD missing $t"; exit 1; }; done
R=$(command -v llvm-readelf || command -v readelf)
J=$(dirname "$(dirname "$(realpath "$(command -v javac)")")")
H=$(find "$J/include" -name jni_md.h -print -quit)
[ -n "$H" ] && [ -f "$J/include/jni.h" ]
D=$(mktemp -d "$L/NativeAndroid02_XXXXXX")
cd "$D"
echo "LAB=$D"
mkdir -p classes dex
cat > core.c <<'EOF'
int twice(int n) { return n * 2; }
EOF
cat > engine.cpp <<'EOF'
#include <array>
#include <jni.h>
extern "C" int twice(int);
extern "C" JNIEXPORT jint JNICALL Java_com_gpos_native02_NativeBridge_calculate(JNIEnv*, jclass, jint n) {
    const std::array<int,2> a{twice(n),1};
    return a[0]+a[1];
}
EOF
clang --target=aarch64-linux-android29 -fPIC -O2 -c core.c -o core.o
clang++ --target=aarch64-linux-android29 -fno-termux-rpath -nostdlib++ \
  -std=c++17 -fno-exceptions -fno-rtti -fPIC -O2 -shared \
  -I"$J/include" -I"$(dirname "$H")" \
  -Wl,--no-undefined,-soname,libgposnative02.so \
  engine.cpp core.o -o libgposnative02.so
"$R" -d libgposnative02.so > dynamic.txt
python3 - <<'PY'
import re,struct
from pathlib import Path
b=Path('libgposnative02.so').read_bytes()
assert b[:6]==b'\x7fELF\x02\x01' and struct.unpack_from('<HH',b,16)==(3,183)
s=Path('dynamic.txt').read_text()
needed=re.findall(r'\(NEEDED\).*?\[([^\]]+)\]',s)
assert 'libc.so' in needed and set(needed)<={'libc.so','libm.so','libdl.so'}, needed
assert not re.search(r'\((?:RPATH|RUNPATH)\)',s), 'HOLD search path embedded'
print('GPOS_NATIVE_LINK_PORTABLE_CANDIDATE',','.join(needed))
PY
"$R" -Ws libgposnative02.so | grep 'Java_com_gpos_native02_NativeBridge_calculate'
cat > NativeBridge.java <<'EOF'
package com.gpos.native02;
public final class NativeBridge {
    public static native int calculate(int n);
}
EOF
cat > Check.java <<'EOF'
import com.gpos.native02.NativeBridge;
public class Check {
    public static void main(String[] args) {
        System.load(args[0]);
        if (NativeBridge.calculate(0)!=1 || NativeBridge.calculate(20)!=41 || NativeBridge.calculate(-3)!=-5) throw new AssertionError();
        System.out.println("GPOS_NATIVE02_JVM_PASS 3/3");
    }
}
EOF
javac --release 8 -d classes NativeBridge.java
javac --release 8 -cp classes -d . Check.java
java -cp classes:. Check "$D/libgposnative02.so"
cat > MainActivity.java <<'EOF'
package com.gpos.native02;
import android.app.Activity;
import android.os.Bundle;
import android.widget.TextView;
public class MainActivity extends Activity {
    @Override public void onCreate(Bundle state) {
        super.onCreate(state);
        TextView t=new TextView(this);
        System.loadLibrary("gposnative02");
        boolean ok=NativeBridge.calculate(0)==1 && NativeBridge.calculate(20)==41 && NativeBridge.calculate(-3)==-5;
        t.setText(ok ? "GPOS JNI Android PASS 3/3" : "GPOS JNI Android FAIL");
        setContentView(t);
    }
}
EOF
javac --release 8 -cp "$SDK:classes" -d classes MainActivity.java
cat > AndroidManifest.xml <<'EOF'
<manifest xmlns:android="http://schemas.android.com/apk/res/android" package="com.gpos.native02">
 <uses-sdk android:minSdkVersion="29" android:targetSdkVersion="35"/>
 <application android:label="GPOS Native Lab" android:extractNativeLibs="true">
  <activity android:name=".MainActivity" android:exported="true">
   <intent-filter><action android:name="android.intent.action.MAIN"/><category android:name="android.intent.category.LAUNCHER"/></intent-filter>
  </activity>
 </application>
</manifest>
EOF
aapt2 link -I "$SDK" --manifest AndroidManifest.xml -o raw.apk
d8 --release --min-api 29 --lib "$SDK" --output dex classes/com/gpos/native02/*.class
python3 - <<'PY'
import zipfile
from pathlib import Path
with zipfile.ZipFile('raw.apk','a',compression=zipfile.ZIP_DEFLATED) as z:
    for p in sorted(Path('dex').glob('classes*.dex')): z.write(p,p.name)
    z.write('libgposnative02.so','lib/arm64-v8a/libgposnative02.so')
PY
zipalign -f 4 raw.apk specimen-unsigned.apk
zipalign -c 4 specimen-unsigned.apk
python3 - <<'PY'
import zipfile, hashlib
from pathlib import Path
with zipfile.ZipFile('specimen-unsigned.apk') as z:
    assert z.testzip() is None
    assert {'AndroidManifest.xml','classes.dex','lib/arm64-v8a/libgposnative02.so'}<=set(z.namelist())
    assert z.read('lib/arm64-v8a/libgposnative02.so')==Path('libgposnative02.so').read_bytes()
print('GPOS_NATIVE02_APK_LIBRARY_MATCH')
PY
aapt2 dump badging specimen-unsigned.apk > badging.txt
grep -E '^package:|^launchable-activity:|^native-code:' badging.txt
grep -Fq "package: name='com.gpos.native02'" badging.txt
grep -Fq "launchable-activity: name='com.gpos.native02.MainActivity'" badging.txt
sha256sum libgposnative02.so specimen-unsigned.apk
echo 'GPOS_NATIVE_ANDROID_APK_PASS'
echo "LAB=$D"
)
