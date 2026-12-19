#!/data/data/com.termux/files/usr/bin/bash
set -euo pipefail
shopt -s nullglob
L="$HOME/GPOS/LilBaker"
S=("$L"/DoorbellStock_v01_*)
B=("$L"/ComposeGradle02_*)
[ "${#S[@]}" -eq 1 ] && [ "${#B[@]}" -eq 1 ] || { echo 'HOLD ambiguous original build/stock'; exit 1; }
M="$L/MaterialStock01_ErQfv2"
Q=()
for q in "$L"/ComposeStock01_*; do
  if [ -s "$q/admitted.sha256" ] && [ -s "$q/stock-offline.log" ] && cmp -s "$M/gradle/verification-metadata.xml" "$q/baseline.xml" && grep -q '^BUILD SUCCESSFUL' "$q/stock-offline.log" && grep -q '^COMPOSE_STOCK_RESOLVED_composeStock=56$' "$q/stock-offline.log" && grep -q '^COMPOSE_STOCK_RESOLVED_compilerStock=23$' "$q/stock-offline.log"; then Q+=("$q"); fi
done
[ "${#Q[@]}" -eq 1 ] || { echo 'HOLD need unique admitted Compose stock'; exit 1; }
Q="${Q[0]}"
(cd "$M"; sha256sum -c admitted.sha256)
(cd "$Q"; sha256sum -c admitted.sha256)
cmp "$Q/gradle/verification-metadata.xml" "${B[0]}/gradle/verification-metadata.xml"
G="${S[0]}/gradle-8.10.2/bin/gradle"
SDK="$L/DoorbellSDK_FIX03_r65g5u84/sdk"
[ -f "$G" ] && [ -f "$SDK/platforms/android-35/android.jar" ]
AAPT=$(command -v aapt2)
export GRADLE_USER_HOME="${S[0]}/gradle-home"
export ANDROID_HOME="$SDK" ANDROID_SDK_ROOT="$SDK"
D=$(mktemp -d "$L/ComposeAndroidStock03_XXXXXX")
cd "$D"
printf 'LAB=%s\n' "$D"
mkdir -p gradle src/main/java/com/gpos/composelab
cp "$Q/gradle/verification-metadata.xml" gradle/
cp "$Q/gradle/verification-metadata.xml" baseline.xml
printf '%s  %s\n' 85375e8705c2572d6372abd72c22fdcf32fdb355a981b40d26555eda99f8e5be "${B[0]}/settings.gradle" | sha256sum -c -
cp "${B[0]}/settings.gradle" "settings.gradle"
printf '%s  %s\n' d4e5a638b15607a5cd1bd5e62036bd26e7fbf7297083e4d5b5c72952b37a71c5 "${B[0]}/build.gradle" | sha256sum -c -
cp "${B[0]}/build.gradle" "build.gradle"
printf '%s  %s\n' 7001fc3dab3dbebb33df17daea16b1af17ff5c5aeaa5a88346ac7e066a7e2c3d "${B[0]}/src/main/AndroidManifest.xml" | sha256sum -c -
cp "${B[0]}/src/main/AndroidManifest.xml" "src/main/AndroidManifest.xml"
printf '%s  %s\n' d009031e61135e64849d3ce973c524321b5125b71a5aa91b0d1e64ce2706d172 "${B[0]}/src/main/java/com/gpos/composelab/MainActivity.kt" | sha256sum -c -
cp "${B[0]}/src/main/java/com/gpos/composelab/MainActivity.kt" "src/main/java/com/gpos/composelab/MainActivity.kt"
cat > gradle.properties <<EOF
org.gradle.jvmargs=-Xmx768m -Dfile.encoding=UTF-8
org.gradle.daemon=false
org.gradle.workers.max=1
kotlin.compiler.execution.strategy=in-process
android.useAndroidX=true
android.aapt2FromMavenOverride=$AAPT
EOF
cmp gradle.properties "${B[0]}/gradle.properties"
# All existing project sources and pinned plugin configuration are unchanged.
# Confirm the existing plugin classpath in strict offline mode before candidate generation.
ARGS=(--no-daemon --max-workers=1 -Dorg.gradle.native=false --console=plain)
sh "$G" "${ARGS[@]}" --offline --dependency-verification=strict help 2>&1 | tee preflight.log
cmp gradle/verification-metadata.xml baseline.xml
# Candidate collection ONLY: Gradle's metadata generation is not verification.
# Resolve the actual Android release compile and runtime configurations using
# the already-qualified AGP/Kotlin/Compose plugin versions; do not compile or run apps.
sh "$G" "${ARGS[@]}" --write-verification-metadata sha256 inspectAndroidVariants 2>&1 | tee collect.log
grep -q '^GPOS_COMPOSE_ANDROID_GRAPH_PASS$' collect.log
cmp "$Q/gradle/verification-metadata.xml" baseline.xml
# Reuse exact field-proven FIX03 verification logic on the candidate delta.
python3 - <<'PY'
import xml.etree.ElementTree as E
from pathlib import Path
import re, subprocess, hashlib, tempfile, json
from urllib.parse import urljoin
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

def safe_coord(coord):
    assert len(coord)==3 and all(isinstance(x,str) and re.fullmatch(r'[A-Za-z0-9_.+-]+',x) and x not in ('.','..') and '..' not in x for x in coord), 'HOLD unsafe coordinate: '+repr(coord)
    assert all(part not in ('','.') for part in coord[0].split('.')), 'HOLD invalid group'

def module_url(coord):
    safe_coord(coord)
    g,m,v=coord
    base='https://dl.google.com/dl/android/maven2/' if g.startswith(('androidx.','com.android.')) or g in ('com.android','com.google.android.material') else 'https://repo.maven.apache.org/maven2/'
    return base+g.replace('.','/')+'/'+m+'/'+v+'/'+m+'-'+v+'.module'

modules={}
evidence=Path('metadata-evidence')
evidence.mkdir()
def load_module(coord, *, supplemental=False):
    url=module_url(coord)
    key=coord+(coord[1]+'-'+coord[2]+'.module',)
    if not supplemental:
        assert key in new, 'HOLD missing pinned leaf metadata: '+repr(key)
    if coord in modules: return modules[coord]
    expected=None
    if key in new:
        checks=list(new[key][1])
        assert len(checks)==1 and checks[0].tag.endswith('}sha256') and not list(checks[0]), 'HOLD ambiguous metadata pin: '+repr(key)
        expected=checks[0].get('value')
        assert re.fullmatch('[0-9a-f]{64}',expected or '')
    raw=subprocess.check_output(['curl','-fsS','--proto','=https','--max-time','60','--max-filesize','5000000',url])
    actual=hashlib.sha256(raw).hexdigest()
    if expected is not None:
        assert actual==expected, 'HOLD module metadata mismatch: '+repr(key)
    # Supplemental roots are corroborating evidence only. They do not become
    # verification entries, and can never supply an artifact digest.
    status='PIN_MATCH' if expected is not None else 'SUPPLEMENTAL_OFFICIAL_ROOT'
    (evidence/('__'.join(coord)+'.module')).write_bytes(raw)
    with (evidence/'receipt.jsonl').open('a') as f:
        f.write(json.dumps(dict(coordinate=coord,url=url,sha256=actual,status=status))+'\n')
    print(status,':'.join(coord),actual,flush=True)
    modules[coord]=(json.loads(raw),url)
    return modules[coord]

def identity(doc):
    c=doc['component']
    return tuple(c.get(k) for k in ('group','module','version'))

def relative_matches(origin,relative,expected):
    return isinstance(relative,str) and bool(re.fullmatch(r'[A-Za-z0-9_.+/-]+',relative)) and not relative.startswith('/') and urljoin(origin,relative)==expected

def validate_identity(doc,url,coord):
    parent=identity(doc)
    if parent==coord: return
    safe_coord(parent)
    assert parent[0]==coord[0] and parent[2]==coord[2], 'HOLD parent group/version mismatch: '+repr((coord,parent))
    parent_url=module_url(parent)
    assert relative_matches(url,doc['component'].get('url'),parent_url), 'HOLD invalid parent reference: '+repr((coord,doc['component']))
    root,root_url=load_module(parent, supplemental=True)
    assert identity(root)==parent and not root['component'].get('url'), 'HOLD unexpected root identity: '+repr(parent)
    refs=[v.get('available-at',{}) for v in root['variants']]
    assert any(tuple(r.get(k) for k in ('group','module','version'))==coord and relative_matches(root_url,r.get('url'),url) for r in refs), 'HOLD parent does not reference child: '+repr(coord)
    print('PARENT_LINK_VERIFIED',':'.join(parent),'->',':'.join(coord),flush=True)

def plan_entry(key):
    group,module,version,name=key
    assert all(isinstance(x,str) and re.fullmatch(r'[A-Za-z0-9_.+-]+',x) and x not in ('.','..') and '..' not in x for x in (group,module,version,name)), 'HOLD invalid artifact coordinate/name'
    a=new[(group,module,version,name)][1]
    checks=list(a)
    assert len(checks)==1 and checks[0].tag.endswith('}sha256') and not list(checks[0]), 'HOLD ambiguous checksum'
    digest=checks[0].get('value')
    assert re.fullmatch('[0-9a-f]{64}',digest or ''), 'HOLD malformed artifact digest'
    base='https://dl.google.com/dl/android/maven2/' if group.startswith(('androidx.','com.android.')) or group in ('com.android','com.google.android.material') else 'https://repo.maven.apache.org/maven2/'
    directory=base+group.replace('.','/')+'/'+module+'/'+version+'/'
    filename=name
    # The artifact digest comes only from the candidate and pinned leaf.
    # A supplemental parent can corroborate the coordinate, never set a digest.
    if name.endswith(('.aar','.jar')) and name != module+'-'+version+Path(name).suffix:
        coord=(group,module,version)
        metadata_key=coord+(module+'-'+version+'.module',)
        if metadata_key in new:
            doc,meta_url=load_module(coord)
            matches={f['url'] for variant in doc['variants'] for f in variant.get('files',[]) if f.get('name')==name and f.get('sha256')==digest}
            if matches:
                validate_identity(doc,meta_url,coord)
                assert len(matches)==1, 'HOLD ambiguous artifact URL: '+name
                filename=matches.pop()
                assert re.fullmatch(r'[A-Za-z0-9_.+-]+',filename) and '..' not in filename and filename.endswith(Path(name).suffix), 'HOLD unsafe filename: '+filename
                print('MAPPED',name,'->',filename,flush=True)
            elif name.endswith('.aar'):
                raise SystemExit('HOLD missing matching artifact metadata: '+str(metadata_key)+' '+name)
    return directory+filename,digest

plans={}
errors=[]
for key in added:
    try:
        plans[key]=plan_entry(key)
    except (AssertionError,ValueError,KeyError,TypeError,subprocess.CalledProcessError,SystemExit) as exc:
        reason=str(exc) or type(exc).__name__
        errors.append((key,reason))
        print('MAPPING_HOLD',repr(key),reason,flush=True)
Path('mapping-plan.json').write_text(json.dumps([dict(key=k,url=v[0],sha256=v[1]) for k,v in plans.items()],indent=2))
if errors:
    Path('mapping-errors.json').write_text(json.dumps(errors,indent=2))
    raise SystemExit('HOLD mapping preflight failed for '+str(len(errors))+' entries; see mapping-errors.json')
print('GPOS_COMPOSE_MAPPING_PREFLIGHT_PASS',len(plans),flush=True)
# Only after the whole mapping plan passes, compare official artifact bytes.
failures=[]
for (group,module,version,name),(url,digest) in plans.items():
    key=(group,module,version,name)
    try:
        with tempfile.TemporaryFile() as f:
            subprocess.run(['curl','-fsS','--proto','=https','--max-time','180','--max-filesize','150000000',url],stdout=f,check=True)
            f.seek(0)
            actual=hashlib.file_digest(f,'sha256').hexdigest()
        assert actual==digest, 'HOLD repository mismatch: '+name
        print('VERIFIED',group,module,version,name,flush=True)
    except (AssertionError,subprocess.CalledProcessError) as exc:
        failures.append((key,str(exc)))
        print('ARTIFACT_HOLD',repr(key),str(exc),flush=True)
if failures:
    Path('artifact-errors.json').write_text(json.dumps(failures,indent=2))
    raise SystemExit('HOLD artifact verification failed for '+str(len(failures))+' entries; see artifact-errors.json')
Path('verified-candidate.sha256').write_text(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+str(p)+'\n')
print('GPOS_COMPOSE_STOCK_PASS',len(added),'NEW_ARTIFACTS')
PY
# Final acceptance: both real Android classpaths must resolve strictly offline.
sh "$G" "${ARGS[@]}" --offline --dependency-verification=strict inspectAndroidVariants 2>&1 | tee android-offline.log
grep -q '^GPOS_COMPOSE_ANDROID_GRAPH_PASS$' android-offline.log
sha256sum -c verified-candidate.sha256
cmp "$Q/gradle/verification-metadata.xml" baseline.xml
cmp "$Q/gradle/verification-metadata.xml" "${B[0]}/gradle/verification-metadata.xml"
cp verified-candidate.sha256 admitted.sha256
printf 'GPOS_COMPOSE_ANDROID_STOCK_OFFLINE_PASS\nLAB=%s\n' "$D"
