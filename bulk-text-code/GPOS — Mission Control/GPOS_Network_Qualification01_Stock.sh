#!/data/data/com.termux/files/usr/bin/bash
set -euo pipefail
L="$HOME/GPOS/LilBaker"
shopt -s nullglob
S=("$L"/DoorbellStock_v01_*)
[ "${#S[@]}" -eq 1 ]
Q=()
for q in "$L"/RoomStock01_*; do
  if [ -s "$q/admitted.sha256" ] && [ -s "$q/stock-offline.log" ] && grep -q '^BUILD SUCCESSFUL' "$q/stock-offline.log" && grep -q '^ROOM_STOCK_RESOLVED_roomRuntimeStock=' "$q/stock-offline.log"; then Q+=("$q"); fi
done
[ "${#Q[@]}" -eq 1 ] || { echo 'HOLD: need unique qualified Room stock'; exit 1; }
(cd "${Q[0]}"; sha256sum -c admitted.sha256)
G="${S[0]}/gradle-8.10.2/bin/gradle"
BASE="${Q[0]}/gradle/verification-metadata.xml"
[ -f "$G" ] && [ -s "$BASE" ]
export GRADLE_USER_HOME="${S[0]}/gradle-home"
D=$(mktemp -d "$L/NetworkStock01_XXXXXX")
cd "$D"
printf 'LAB=%s\n' "$D"
mkdir gradle
cp "$BASE" gradle/verification-metadata.xml
cp "$BASE" baseline.xml
cat > settings.gradle <<'EOF'
rootProject.name = 'GPOSNetworkStock01'
EOF
cat > gradle.properties <<'EOF'
org.gradle.jvmargs=-Xmx768m -Dfile.encoding=UTF-8
org.gradle.daemon=false
org.gradle.workers.max=1
EOF
cat > build.gradle <<'EOF'
import org.gradle.api.attributes.java.TargetJvmVersion
apply plugin: 'java-base'
repositories {
    google { content { includeGroupByRegex('androidx[.].*'); includeGroupByRegex('com[.]android[.].*'); includeGroup('com.android') } }
    mavenCentral { content { excludeGroupByRegex('androidx[.].*'); excludeGroupByRegex('com[.]android[.].*'); excludeGroup('com.android') } }
}
configurations {
    okHttpStock {
        canBeConsumed = false
        canBeResolved = true
        attributes {
            attribute(Usage.USAGE_ATTRIBUTE, objects.named(Usage, Usage.JAVA_RUNTIME))
            attribute(Category.CATEGORY_ATTRIBUTE, objects.named(Category, Category.LIBRARY))
            attribute(Bundling.BUNDLING_ATTRIBUTE, objects.named(Bundling, Bundling.EXTERNAL))
            attribute(TargetJvmVersion.TARGET_JVM_VERSION_ATTRIBUTE, 21)
        }
    }
    retrofitStock {
        canBeConsumed = false
        canBeResolved = true
        attributes {
            attribute(Usage.USAGE_ATTRIBUTE, objects.named(Usage, Usage.JAVA_RUNTIME))
            attribute(Category.CATEGORY_ATTRIBUTE, objects.named(Category, Category.LIBRARY))
            attribute(LibraryElements.LIBRARY_ELEMENTS_ATTRIBUTE, objects.named(LibraryElements, LibraryElements.JAR))
            attribute(Bundling.BUNDLING_ATTRIBUTE, objects.named(Bundling, Bundling.EXTERNAL))
            attribute(TargetJvmVersion.TARGET_JVM_VERSION_ATTRIBUTE, 21)
        }
    }
}
dependencies {
    okHttpStock 'com.squareup.okhttp3:okhttp:4.12.0'
    retrofitStock 'com.squareup.retrofit2:retrofit:2.11.0'
}
tasks.register('stockOnly') {
    doLast {
        [configurations.okHttpStock, configurations.retrofitStock].each { c ->
            def files = c.resolve()
            if (files.empty) throw new GradleException('Empty network stock: '+c.name)
            println("NETWORK_STOCK_RESOLVED_${c.name}=${files.size()}")
        }
    }
}
EOF
# This is a stock-only Gradle project: no external plugin is applied or executed.
# Candidate metadata is NOT a trusted register until compared below.
sh "$G" --no-daemon --max-workers=1 -Dorg.gradle.native=false \
  --write-verification-metadata sha256 stockOnly 2>&1 | tee stock.log
cmp "$BASE" baseline.xml
python3 - <<'PY'
import xml.etree.ElementTree as E
from pathlib import Path
import re, subprocess, hashlib, tempfile
p=Path('gradle/verification-metadata.xml')
def read(path):
    root=E.parse(path).getroot()
    ns=root.tag.rsplit('}',1)[0]+'}'
    def canonical(e):
        return (e.tag,tuple(sorted(e.attrib.items())),(e.text or '').strip(),tuple(canonical(c) for c in e))
    config=canonical(root.find(ns+'configuration'))
    entries={}
    for c in root.find(ns+'components'):
        coord=tuple(c.get(x) for x in ('group','name','version'))
        for a in c:
            key=coord+(a.get('name'),)
            if key in entries: raise SystemExit('HOLD duplicate artifact')
            entries[key]=(canonical(a),a)
    return config,entries
oldc,old=read('baseline.xml'); newc,new=read(p)
assert oldc==newc, 'HOLD security configuration changed'
for k,(v,_) in old.items():
    assert k in new and new[k][0]==v, 'HOLD previous artifact changed: '+str(k)
added=sorted(new.keys()-old.keys())

for group,module,version,name in added:
    assert all(re.fullmatch(r'[A-Za-z0-9_.+-]+',x) and x not in ('.','..') and '..' not in x for x in (group,module,version,name))
    a=new[(group,module,version,name)][1]
    checks=list(a)
    assert len(checks)==1 and checks[0].tag.endswith('}sha256') and not list(checks[0]), 'HOLD ambiguous checksum'
    digest=checks[0].get('value')
    assert re.fullmatch('[0-9a-f]{64}',digest or '')
    base='https://dl.google.com/dl/android/maven2/' if group.startswith(('androidx.','com.android.')) or group=='com.android' else 'https://repo.maven.apache.org/maven2/'
    url=base+group.replace('.','/')+'/'+module+'/'+version+'/'+name
    with tempfile.TemporaryFile() as f:
        subprocess.run(['curl','-fsS','--proto','=https','--max-time','180','--max-filesize','150000000',url],stdout=f,check=True)
        f.seek(0)
        actual=hashlib.file_digest(f,'sha256').hexdigest()
    assert actual==digest, 'HOLD repository mismatch: '+name
    print('VERIFIED',group,module,version,name,flush=True)
Path('admitted.sha256').write_text(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+str(p)+'\n')
print('GPOS_NETWORK_STOCK_PASS',len(added),'NEW_ARTIFACTS')
PY
# Re-run stock-only resolution with strict verification, offline.
sh "$G" --offline --dependency-verification=strict --no-daemon --max-workers=1 -Dorg.gradle.native=false stockOnly 2>&1 | tee stock-offline.log
grep -q '^NETWORK_STOCK_RESOLVED_okHttpStock=' stock-offline.log
grep -q '^NETWORK_STOCK_RESOLVED_retrofitStock=' stock-offline.log
sha256sum -c admitted.sha256
cmp "$BASE" baseline.xml
printf 'GPOS_NETWORK_STOCK_OFFLINE_PASS\nLAB=%s\n' "$D"
