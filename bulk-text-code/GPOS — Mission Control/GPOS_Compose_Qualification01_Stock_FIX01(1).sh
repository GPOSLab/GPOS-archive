#!/data/data/com.termux/files/usr/bin/bash
set -euo pipefail
L="$HOME/GPOS/LilBaker"
shopt -s nullglob
S=("$L"/DoorbellStock_v01_*)
[ "${#S[@]}" -eq 1 ]
Q=("$L/MaterialStock01_ErQfv2")
[ -s "${Q[0]}/admitted.sha256" ]
grep -q '^BUILD SUCCESSFUL' "${Q[0]}/stock-offline.log"
grep -q '^MATERIAL_STOCK_RESOLVED_materialStock=57$' "${Q[0]}/stock-offline.log"
(cd "${Q[0]}"; sha256sum -c admitted.sha256)
G="${S[0]}/gradle-8.10.2/bin/gradle"
BASE="${Q[0]}/gradle/verification-metadata.xml"
[ -f "$G" ] && [ -s "$BASE" ]
export GRADLE_USER_HOME="${S[0]}/gradle-home"
D=$(mktemp -d "$L/ComposeStock01_XXXXXX")
cd "$D"
printf 'LAB=%s\n' "$D"
mkdir gradle
cp "$BASE" gradle/verification-metadata.xml
cp "$BASE" baseline.xml
cat > settings.gradle <<'EOF'
rootProject.name = 'GPOSComposeStock01'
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
    google { content { includeGroupByRegex('androidx[.].*'); includeGroupByRegex('com[.]android[.].*'); includeGroup('com.android'); includeGroup('com.google.android.material') } }
    mavenCentral { content { excludeGroupByRegex('androidx[.].*'); excludeGroupByRegex('com[.]android[.].*'); excludeGroup('com.android'); excludeGroup('com.google.android.material') } }
}
configurations {
    composeStock {
        canBeConsumed = false
        canBeResolved = true
        attributes {
            attribute(Usage.USAGE_ATTRIBUTE, objects.named(Usage, Usage.JAVA_RUNTIME))
            attribute(Category.CATEGORY_ATTRIBUTE, objects.named(Category, Category.LIBRARY))
            attribute(Bundling.BUNDLING_ATTRIBUTE, objects.named(Bundling, Bundling.EXTERNAL))
            attribute(TargetJvmVersion.TARGET_JVM_VERSION_ATTRIBUTE, 21)
        }
    }
    compilerStock {
        canBeConsumed = false
        canBeResolved = true
        attributes {
            attribute(Usage.USAGE_ATTRIBUTE, objects.named(Usage, Usage.JAVA_RUNTIME))
            attribute(Category.CATEGORY_ATTRIBUTE, objects.named(Category, Category.LIBRARY))
            attribute(Bundling.BUNDLING_ATTRIBUTE, objects.named(Bundling, Bundling.EXTERNAL))
            attribute(TargetJvmVersion.TARGET_JVM_VERSION_ATTRIBUTE, 21)
            attribute(org.gradle.api.attributes.plugin.GradlePluginApiVersion.GRADLE_PLUGIN_API_VERSION_ATTRIBUTE, objects.named(org.gradle.api.attributes.plugin.GradlePluginApiVersion, '8.10.2'))
        }
    }
}
dependencies {
    composeStock 'androidx.compose.ui:ui-android:1.7.8'
    composeStock 'androidx.compose.foundation:foundation-android:1.7.8'
    composeStock 'androidx.compose.material3:material3-android:1.3.2'
    composeStock 'androidx.activity:activity-compose:1.9.3'
    compilerStock 'org.jetbrains.kotlin:compose-compiler-gradle-plugin:2.1.21'
    compilerStock 'org.jetbrains.kotlin:kotlin-compose-compiler-plugin-embeddable:2.1.21'
}
tasks.register('stockOnly') {
    doLast {
        [configurations.composeStock, configurations.compilerStock].each { c ->
            def files = c.resolve()
            if (files.empty) throw new GradleException('Empty Compose stock: '+c.name)
            println("COMPOSE_STOCK_RESOLVED_${c.name}=${files.size()}")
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
import re, subprocess, hashlib, tempfile, json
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
    base='https://dl.google.com/dl/android/maven2/' if group.startswith(('androidx.','com.android.')) or group in ('com.android','com.google.android.material') else 'https://repo.maven.apache.org/maven2/'
    directory=base+group.replace('.','/')+'/'+module+'/'+version+'/'
    filename=name
    # Gradle module metadata may distinguish logical artifact name from repository URL.
    if name.endswith('.aar') and name != module+'-'+version+'.aar':
        metadata_name=module+'-'+version+'.module'
        metadata_key=(group,module,version,metadata_name)
        assert metadata_key in new, 'HOLD missing module metadata'
        metadata_checks=list(new[metadata_key][1])
        assert len(metadata_checks)==1 and metadata_checks[0].tag.endswith('}sha256') and not list(metadata_checks[0])
        raw=subprocess.check_output(['curl','-fsS','--proto','=https','--max-time','60','--max-filesize','5000000',directory+metadata_name])
        assert hashlib.sha256(raw).hexdigest()==metadata_checks[0].get('value'), 'HOLD module metadata mismatch'
        doc=json.loads(raw)
        assert all(doc['component'].get(k)==v for k,v in zip(('group','module','version'),(group,module,version)))
        matches={f['url'] for variant in doc['variants'] for f in variant.get('files',[]) if f.get('name')==name and f.get('sha256')==digest}
        assert len(matches)==1, 'HOLD ambiguous artifact URL: '+name
        filename=matches.pop()
        assert re.fullmatch(r'[A-Za-z0-9_.+-]+',filename) and '..' not in filename and filename.endswith('.aar')
        print('MAPPED',name,'->',filename,flush=True)
    url=directory+filename
    with tempfile.TemporaryFile() as f:
        subprocess.run(['curl','-fsS','--proto','=https','--max-time','180','--max-filesize','150000000',url],stdout=f,check=True)
        f.seek(0)
        actual=hashlib.file_digest(f,'sha256').hexdigest()
    assert actual==digest, 'HOLD repository mismatch: '+name
    print('VERIFIED',group,module,version,name,flush=True)
Path('admitted.sha256').write_text(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+str(p)+'\n')
print('GPOS_COMPOSE_STOCK_PASS',len(added),'NEW_ARTIFACTS')
PY
# Re-run stock-only resolution with strict verification, offline.
sh "$G" --offline --dependency-verification=strict --no-daemon --max-workers=1 -Dorg.gradle.native=false stockOnly 2>&1 | tee stock-offline.log
grep -q '^COMPOSE_STOCK_RESOLVED_composeStock=' stock-offline.log
grep -q '^COMPOSE_STOCK_RESOLVED_compilerStock=' stock-offline.log
sha256sum -c admitted.sha256
cmp "$BASE" baseline.xml
printf 'GPOS_COMPOSE_STOCK_OFFLINE_PASS\nLAB=%s\n' "$D"
