# GPOS — Mindustry CURRENT v21 WRITE and writer-boundary receiving receipt — 2026-12-14
Owner explicit ONE GO, Owner-only Share evidence (screenshot file_00000000b56481f598e43f9fbfdd6eb0; Only those invited, owner alone). This receipt supersedes historical pending WRITE status only for the named TOOL006 parent. No new authority. No shared permission changes, guessed version token or canonical-route retry.

## Actual WRITE / READBACK
Target: `/GPOS/Tool Room/TOOL-006 Mission Control/GPOS_Mindustry_Archaeology_Whole_System_Return_2026-12-13.md`, stable libfile_4c02f85b3c0c8191973eb56a409e2cf3. Before file_000000001a1081f59e4940583d0ef414, catalog v20, 96496 B SHA256 a0e9ca972a94cee3221bc136809009b7d5d64bd841f7ddc23318b8f054c44b9e. Separate LKG file_00000000f8fc81f5bd278df981980bfa, libfile_6a781d5288688191ab35c40bf111d244, same hash/bytes, actual readback verified BEFORE overwrite. Candidate 127761 B SHA256 5635d3074d18d57110a147f279836c81e46ccb369b432aa280652cc55f67dafe retained byte-for-byte, both recovery delta and Honeywell return each once; appended 1164 B pre-write authorization and LKG overlay, no claim of success inside pre-write text. Single ordinary path overwrite returned File overwritten, success, same Library ID. New backing file_000000009a7881f5adcb93a99d952962; fresh catalog v21 and materialize v21; 128925 B SHA256 f58d85d59b2252e1ea75db6cf6833430bfaad6ac6aaffd4638dd0c7014a7e54d. Local byte equality verified against exact write payload and original prefix. MIME changed from text/markdown to text/plain in tool metadata, original .md name/path retained; rendering and indexed retrieval not newly tested. No concurrent writer guarantee. The older candidate and deltas are retained historical supporting evidence, not alternative active CURRENT. Ordinary WRITE GREEN for this exact target. Shared canonical WRITE metadata defect remains ORANGE; root cause of historical interruption unproven. R014F remains OPEN. No other current files modified.

## A09 archaeology continuation / actual writer boundary
Prior pinned Mindustry donor commit 17012d61d9e4c3cbd9820d87e81c24495486ac53. Existing Memory Lifecycle receiving work; no new donor Java inspection or GPL code import in this turn. Recovered archive file_000000004b9c81f5a13fcc4eea8cc3bc SHA256 d90851b02d861ea5e829eb0344e11948327ad305ad0ede9298fae7f942587a24. 23 manifest entries verified. Actual FIX01 baseline and FIX02 adapter run in isolated Linux temporary directory. Assistant-selected test of POSIX UID/file mode boundary: DB+directory owned by non-root uid 1000, directory mode 0755, DB 0644. uid 65534 can read but actual FIX01 insert rejected by SQLite readonly error; bytes unchanged. FIX02 under uid 1000 succeeds and replays same ID; negative control actual FIX01 under uid 1000 succeeds, creates duplicate logical observation. 18/18 expected checks (includes reproduction, not 18 repairs). No promoted lessons, no production DB, no new account/system permission changes, no Android/Windows equivalence, no independent STOP-I, no independent QA, no concurrency/WAL/crash proof. GREEN bounded OS identity isolation, YELLOW binding exact writer identity to privileged route and lifecycle qualification, ORANGE mixed same-UID writers. Next: inspect existing worker execution identity boundary and immutable source admission in existing equipment; then remaining Mindustry content/mod lifecycle. No production changes or new machinery, no Bones/XP. R4 not installed, LAB19 RED, Owner HOLDs PURPLE; A11 partial overall, A09 returned and advanced. GPOS/DM agree. Receipt itself must be read back before claiming durable completion.

## Reproduction
Run embedded Python in a disposable Linux test environment with root/runuser and existing oai/nobody accounts, passing exact archive path. It creates and cleans a scratch directory. Do not run against a live database.
Script SHA256 bff633a1fdba0449e9f1276b292ca278bc5cfca9406c94d49036edc6be711590; results SHA256 54a09b4910b5b5d452d02a4596cbcbbef5d0f0f17d0000d2524d3eb0b48c04d9.

```python
"""Disposable Linux UID boundary test using the pinned actual FIX01/FIX02 adapters. Requires root, runuser, oai/nobody. Never point at live DB."""
import hashlib,json,os,pwd,sqlite3,subprocess,sys,tempfile,zipfile
from pathlib import Path
from contextlib import closing
H=lambda b:hashlib.sha256(b).hexdigest()
archive=Path(sys.argv[1]); checks=[]; events=[]
def check(name,actual,expected):
    checks.append(dict(name=name,actual=actual,expected=expected,passed=actual==expected))
    assert actual==expected,name
check('archive pin',H(archive.read_bytes()),'d90851b02d861ea5e829eb0344e11948327ad305ad0ede9298fae7f942587a24')
worker='''import importlib.util,json,os,sqlite3,sys
from pathlib import Path
from gpos_learning import db,adapter
p=Path(sys.argv[1]); action=sys.argv[2]; print(json.dumps({'uid':os.getuid(),'action':action}))
if action=='init':db.initialize(p)
if action=='read':
    with sqlite3.connect(p.as_uri()+'?mode=ro',uri=True) as c: print(json.dumps({'rows':c.execute('SELECT count(*) FROM observations').fetchone()[0]}))
if action in ('old','new'):
    m=adapter
    if action=='old':
        s=importlib.util.spec_from_file_location('gpos_learning.baseline_adapter',Path(__file__).parent/'baseline_adapter.py');m=importlib.util.module_from_spec(s);sys.modules[s.name]=m;s.loader.exec_module(m)
    o=m.Observation(actor='EXTERNAL',text='disposable writer boundary test',source='lab',source_kind='chat',mission_key='ABC',project_name='P')
    try: print(json.dumps(m.ObservationAdapter(p).capture(o)))
    except sqlite3.OperationalError as e:
        print(json.dumps({'sqlite_error':str(e)}));sys.exit(17)
'''
with tempfile.TemporaryDirectory(prefix='gpos_writer_') as td:
    d=Path(td);d.chmod(0o755)
    with zipfile.ZipFile(archive) as z:
        rows=z.read('SHA256SUMS').decode().splitlines()
        for line in rows:
            digest,name=line.split(None,1);name=name.strip();assert H(z.read(name))==digest;assert not Path(name).is_absolute() and '..' not in Path(name).parts
        check('manifest verified',len(rows),23);z.extractall(d)
    root=d/'original/fixtures/GPOS_Teen_LAB09_FIX02'; check('old adapter pin',H((d/'baseline_adapter.py').read_bytes()),'262f83104f51bb136a1a72387c003f9c4bbf6a6a28f1900d26c57b5d58f0be46');check('new adapter pin',H((root/'gpos_learning/adapter.py').read_bytes()),'8e688bb11345334a2965a9e2b8ee570cb7d2ced05c8b46a208197ece71ddc47c')
    (d/'worker.py').write_text(worker)
    owner=pwd.getpwnam('oai');other=pwd.getpwnam('nobody'); check('distinct execution identities',owner.pw_uid!=other.pw_uid,True)
    data=d/'data';data.mkdir();os.chown(data,owner.pw_uid,owner.pw_gid);data.chmod(0o755);p=data/'scratch.sqlite'
    def run(user,action):
        r=subprocess.run(['runuser','-u',user,'--','env','PYTHONDONTWRITEBYTECODE=1',f'PYTHONPATH={root}',sys.executable,str(d/'worker.py'),str(p),action],capture_output=True,text=True,timeout=10)
        events.append(dict(user=user,action=action,code=r.returncode,stdout=r.stdout,stderr=r.stderr));return r
    check('authorized init',run('oai','init').returncode,0);p.chmod(0o644)
    check('actual new writer succeeds',run('oai','new').returncode,0)
    before=p.read_bytes();r=run('nobody','read');check('other uid read allowed',r.returncode,0);check('other uid reads one observation',json.loads(r.stdout.splitlines()[-1])['rows'],1)
    r=run('nobody','old');check('legacy writer distinct uid rejected',r.returncode,17);check('actual SQLite denied write','readonly' in r.stdout.lower(),True);check('denied attempt leaves bytes unchanged',H(p.read_bytes()),H(before))
    r=run('oai','new');check('authorized replay succeeds',r.returncode,0);check('authorized replay reuses ID',json.loads(r.stdout.splitlines()[-1])['observation_id'],1)
    # Negative control: same privileged identity can execute old code; UID protection is not a source-pin binding.
    r=run('oai','old');check('same authorized uid old code still executes',r.returncode,0)
    with closing(sqlite3.connect(p)) as c:check('same uid mixed-writer duplicate remains',c.execute('SELECT count(*) FROM observations').fetchone()[0],2);check('integrity',c.execute('PRAGMA integrity_check').fetchone()[0],'ok')
    check('no lessons promoted',sqlite3.connect(p).execute('SELECT count(*) FROM lessons').fetchone()[0],0)
print(json.dumps(dict(checks=checks,events=events,scope='Linux sandbox UID boundary only; same UID old writer bypass remains; no deployment, Windows/Android equivalence, live database or independent QA'),indent=2))
```

```json
{
  "checks": [
    {
      "name": "archive pin",
      "actual": "d90851b02d861ea5e829eb0344e11948327ad305ad0ede9298fae7f942587a24",
      "expected": "d90851b02d861ea5e829eb0344e11948327ad305ad0ede9298fae7f942587a24",
      "passed": true
    },
    {
      "name": "manifest verified",
      "actual": 23,
      "expected": 23,
      "passed": true
    },
    {
      "name": "old adapter pin",
      "actual": "262f83104f51bb136a1a72387c003f9c4bbf6a6a28f1900d26c57b5d58f0be46",
      "expected": "262f83104f51bb136a1a72387c003f9c4bbf6a6a28f1900d26c57b5d58f0be46",
      "passed": true
    },
    {
      "name": "new adapter pin",
      "actual": "8e688bb11345334a2965a9e2b8ee570cb7d2ced05c8b46a208197ece71ddc47c",
      "expected": "8e688bb11345334a2965a9e2b8ee570cb7d2ced05c8b46a208197ece71ddc47c",
      "passed": true
    },
    {
      "name": "distinct execution identities",
      "actual": true,
      "expected": true,
      "passed": true
    },
    {
      "name": "authorized init",
      "actual": 0,
      "expected": 0,
      "passed": true
    },
    {
      "name": "actual new writer succeeds",
      "actual": 0,
      "expected": 0,
      "passed": true
    },
    {
      "name": "other uid read allowed",
      "actual": 0,
      "expected": 0,
      "passed": true
    },
    {
      "name": "other uid reads one observation",
      "actual": 1,
      "expected": 1,
      "passed": true
    },
    {
      "name": "legacy writer distinct uid rejected",
      "actual": 17,
      "expected": 17,
      "passed": true
    },
    {
      "name": "actual SQLite denied write",
      "actual": true,
      "expected": true,
      "passed": true
    },
    {
      "name": "denied attempt leaves bytes unchanged",
      "actual": "ed23b699775e5bc93d6f69c1d956d2697734250e7f9883822e9765961e01c65f",
      "expected": "ed23b699775e5bc93d6f69c1d956d2697734250e7f9883822e9765961e01c65f",
      "passed": true
    },
    {
      "name": "authorized replay succeeds",
      "actual": 0,
      "expected": 0,
      "passed": true
    },
    {
      "name": "authorized replay reuses ID",
      "actual": 1,
      "expected": 1,
      "passed": true
    },
    {
      "name": "same authorized uid old code still executes",
      "actual": 0,
      "expected": 0,
      "passed": true
    },
    {
      "name": "same uid mixed-writer duplicate remains",
      "actual": 2,
      "expected": 2,
      "passed": true
    },
    {
      "name": "integrity",
      "actual": "ok",
      "expected": "ok",
      "passed": true
    },
    {
      "name": "no lessons promoted",
      "actual": 0,
      "expected": 0,
      "passed": true
    }
  ],
  "events": [
    {
      "user": "oai",
      "action": "init",
      "code": 0,
      "stdout": "{\"uid\": 1000, \"action\": \"init\"}\n",
      "stderr": ""
    },
    {
      "user": "oai",
      "action": "new",
      "code": 0,
      "stdout": "{\"uid\": 1000, \"action\": \"new\"}\n{\"observation_id\": 1, \"duplicate\": false, \"signals\": []}\n",
      "stderr": ""
    },
    {
      "user": "nobody",
      "action": "read",
      "code": 0,
      "stdout": "{\"uid\": 65534, \"action\": \"read\"}\n{\"rows\": 1}\n",
      "stderr": ""
    },
    {
      "user": "nobody",
      "action": "old",
      "code": 17,
      "stdout": "{\"uid\": 65534, \"action\": \"old\"}\n{\"sqlite_error\": \"attempt to write a readonly database\"}\n",
      "stderr": ""
    },
    {
      "user": "oai",
      "action": "new",
      "code": 0,
      "stdout": "{\"uid\": 1000, \"action\": \"new\"}\n{\"observation_id\": 1, \"duplicate\": true, \"signals\": []}\n",
      "stderr": ""
    },
    {
      "user": "oai",
      "action": "old",
      "code": 0,
      "stdout": "{\"uid\": 1000, \"action\": \"old\"}\n{\"observation_id\": 2, \"duplicate\": false, \"signals\": []}\n",
      "stderr": ""
    }
  ],
  "scope": "Linux sandbox UID boundary only; same UID old writer bypass remains; no deployment, Windows/Android equivalence, live database or independent QA"
}
```
