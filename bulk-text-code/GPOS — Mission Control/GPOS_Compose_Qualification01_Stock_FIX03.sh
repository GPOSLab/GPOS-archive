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
# Reuse a previously resolved but NOT admitted candidate. Do not rerun collection.
C=()
for q in "$L"/ComposeStock01_*; do
    if [ -s "$q/gradle/verification-metadata.xml" ] && [ -s "$q/baseline.xml" ] && [ -s "$q/stock.log" ] && [ ! -e "$q/admitted.sha256" ] && cmp -s "$BASE" "$q/baseline.xml" && grep -q '^BUILD SUCCESSFUL' "$q/stock.log" && grep -q '^COMPOSE_STOCK_RESOLVED_composeStock=' "$q/stock.log" && grep -q '^COMPOSE_STOCK_RESOLVED_compilerStock=' "$q/stock.log"; then C+=("$q"); fi
done
[ "${#C[@]}" -gt 0 ] || { echo 'HOLD no resolved Compose candidate'; exit 1; }
# Choose the most recent candidate with a complete resolution receipt; independently reverify all additions.
P="${C[0]}"
for q in "${C[@]}"; do if [ "$q/stock.log" -nt "$P/stock.log" ]; then P="$q"; fi; done
D=$(mktemp -d "$L/ComposeStock01_XXXXXX")
cd "$D"
printf 'LAB=%s\nRESUMED_FROM=%s\n' "$D" "$P"
mkdir gradle
cp "$BASE" baseline.xml
cp "$P/gradle/verification-metadata.xml" gradle/
cp "$P/settings.gradle" "$P/build.gradle" "$P/gradle.properties" "$P/stock.log" .
printf '%s  %s\n' 2ac3f8b3e50fa673ff4d333dbba21496d7f7e91e879d4490e222f51b6960c55f settings.gradle | sha256sum -c -
printf '%s  %s\n' f8a40915306a68fb094ac48359e84460aa289b785599bd4ac8ab2a6c216080a7 gradle.properties | sha256sum -c -
printf '%s  %s\n' 04215531fa3649102893d3ce4bd9814e6a6af3249518f155b59b417a136284a8 build.gradle | sha256sum -c -
cmp "$BASE" baseline.xml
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
# Re-run stock-only resolution with strict verification, offline.
sh "$G" --offline --dependency-verification=strict --no-daemon --max-workers=1 -Dorg.gradle.native=false stockOnly 2>&1 | tee stock-offline.log
grep -q '^COMPOSE_STOCK_RESOLVED_composeStock=' stock-offline.log
grep -q '^COMPOSE_STOCK_RESOLVED_compilerStock=' stock-offline.log
sha256sum -c verified-candidate.sha256
cmp "$BASE" baseline.xml
cp verified-candidate.sha256 admitted.sha256
printf 'GPOS_COMPOSE_STOCK_OFFLINE_PASS\nLAB=%s\n' "$D"
