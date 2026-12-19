#!/data/data/com.termux/files/usr/bin/bash
set -euo pipefail
shopt -s nullglob
L="$HOME/GPOS/LilBaker"
S=("$L"/DoorbellStock_v01_*)
[ "${#S[@]}" -eq 1 ]
Q="$L/RoomStock01_xnNc5c"
K="$L/KotlinGradle03_9ofPEG"
[ -s "$Q/admitted.sha256" ]
grep -q '^BUILD SUCCESSFUL' "$Q/stock-offline.log"
grep -q '^ROOM_STOCK_RESOLVED_roomRuntimeStock=13$' "$Q/stock-offline.log"
grep -q '^ROOM_STOCK_RESOLVED_roomCompilerStock=28$' "$Q/stock-offline.log"
(cd "$Q"; sha256sum -c admitted.sha256)
(cd "$K"; sha256sum -c admitted.sha256)
cmp "$Q/baseline.xml" "$K/gradle/verification-metadata.xml"
G="${S[0]}/gradle-8.10.2/bin/gradle"
SDK="$L/DoorbellSDK_FIX03_r65g5u84/sdk"
[ -f "$G" ] && [ -f "$SDK/platforms/android-35/android.jar" ]
AAPT=$(command -v aapt2)
export GRADLE_USER_HOME="${S[0]}/gradle-home"
export ANDROID_HOME="$SDK" ANDROID_SDK_ROOT="$SDK"
D=$(mktemp -d "$L/RoomGradle02_XXXXXX")
cd "$D"
printf 'LAB=%s\n' "$D"
mkdir -p gradle src/main/java/com/gpos/roomlab
cp "$Q/gradle/verification-metadata.xml" gradle/
cat > settings.gradle <<'EOF'
rootProject.name = 'GPOSRoomGradle02'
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
    namespace 'com.gpos.roomlab'
    compileSdk 35
    defaultConfig {
        applicationId 'com.gpos.roomlab.gradle02'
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
    implementation 'androidx.room:room-runtime:2.6.1'
    annotationProcessor 'androidx.room:room-compiler:2.6.1'
}
EOF
cat > src/main/AndroidManifest.xml <<'EOF'
<manifest xmlns:android="http://schemas.android.com/apk/res/android">
 <application android:label="GPOS Room Lab">
  <activity android:name="com.gpos.roomlab.MainActivity" android:exported="true">
   <intent-filter><action android:name="android.intent.action.MAIN"/><category android:name="android.intent.category.LAUNCHER"/></intent-filter>
  </activity>
 </application>
</manifest>
EOF
J=src/main/java/com/gpos/roomlab
cat > "$J/StockItem.java" <<'EOF'
package com.gpos.roomlab;
import androidx.room.Entity;
import androidx.room.PrimaryKey;
@Entity(tableName="stock")
public class StockItem {
    @PrimaryKey public int id;
    public int quantity;
    public StockItem(int id, int quantity) { this.id=id; this.quantity=quantity; }
}
EOF
cat > "$J/StockDao.java" <<'EOF'
package com.gpos.roomlab;
import androidx.room.*;
@Dao public interface StockDao {
    @Insert void insert(StockItem item);
    @Query("SELECT quantity FROM stock WHERE id = :id") int quantity(int id);
    @Update int update(StockItem item);
    @Delete int delete(StockItem item);
    @Query("SELECT COUNT(*) FROM stock") int count();
}
EOF
cat > "$J/StockDb.java" <<'EOF'
package com.gpos.roomlab;
import androidx.room.*;
@Database(entities={StockItem.class}, version=1, exportSchema=false)
public abstract class StockDb extends RoomDatabase {
    public abstract StockDao stock();
}
EOF
cat > "$J/MainActivity.java" <<'EOF'
package com.gpos.roomlab;
import android.app.Activity;
import android.os.Bundle;
import android.widget.TextView;
import androidx.room.Room;
public class MainActivity extends Activity {
    @Override public void onCreate(Bundle state) {
        super.onCreate(state);
        TextView view=new TextView(this);
        view.setText("ROOM runtime specimen: testing...");
        setContentView(view);
        new Thread(() -> {
            String result;
            StockDb db=null;
            try {
                db=Room.inMemoryDatabaseBuilder(getApplicationContext(),StockDb.class).build();
                StockDao dao=db.stock();
                StockItem item=new StockItem(1,12);
                dao.insert(item);
                if (dao.quantity(1)!=12) throw new AssertionError("insert/read");
                item.quantity=24;
                if (dao.update(item)!=1 || dao.quantity(1)!=24) throw new AssertionError("update");
                if (dao.delete(item)!=1 || dao.count()!=0) throw new AssertionError("delete");
                result="GPOS_ROOM_CRUD_RUNTIME_PASS 3/3";
            } catch (Exception | AssertionError e) { result="ROOM_RUNTIME_FAIL: "+e; }
            finally { if(db!=null) db.close(); }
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
from pathlib import Path
for cls in ('StockDb_Impl.java','StockDao_Impl.java'):
    assert len(list(Path('build/generated').rglob(cls)))==1, cls
with zipfile.ZipFile(sys.argv[1]) as z:
    assert z.testzip() is None
    assert 'AndroidManifest.xml' in z.namelist() and 'classes.dex' in z.namelist()
    dex=[z.read(n) for n in z.namelist() if n.startswith('classes') and n.endswith('.dex')]
    for cls in ('StockDb_Impl','StockDao_Impl','MainActivity'):
        assert any(('Lcom/gpos/roomlab/'+cls+';').encode() in d for d in dex), cls
print('ROOM_GENERATED_IMPLEMENTATIONS_PACKAGED')
PY
"$AAPT" dump badging "${A[0]}" > badging.txt
grep -F "package: name='com.gpos.roomlab.gradle02'" badging.txt
grep -F "launchable-activity: name='com.gpos.roomlab.MainActivity'" badging.txt
cmp gradle/verification-metadata.xml "$Q/gradle/verification-metadata.xml"
ls -lh "${A[0]}"
sha256sum "${A[0]}"
printf 'GPOS_ROOM_GRADLE_APK_PASS\nLAB=%s\n' "$D"
