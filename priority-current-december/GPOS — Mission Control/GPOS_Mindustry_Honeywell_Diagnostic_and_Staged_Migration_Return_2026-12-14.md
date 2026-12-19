# GPOS — Honeywell diagnostic principle / Mindustry staged migration return — 2026-12-14
Owner: «Поглощаем и продолжаем». Existing TOOL006 parent mission; no replacement CURRENT or new machinery. DAD001, Diagnostic Basket, POIROT, Gadget, TOOL005, Marusya, GENESIS/DFR. Existing R4 candidate not installed. Parent v20 file_000000001a1081f59e4940583d0ef414, 96496 B SHA256 a0e9ca972a94cee3221bc136809009b7d5d64bd841f7ddc23318b8f054c44b9e; recovery delta file_00000000bdf481f585638adef6355de3 SHA256 6ae4b54c745c591259a86f919cd8a133b2114791d6754328dff26783da10a7b4; PhaseII TOOL005 receipt file_00000000a69881f5afd4a1369e08bd41, SHA256 a825e1f0d4aa289e6492062f55f7db60436e087fa8275888af386135fcf8fb00. No repeat of prior qualification counters.

## Donor reception
Owner image file_00000000322081f58e46bbf3ed242988, Honeywell CMM 107492, reverse flow shutoff subtask 36-13-95-810-007-A01, NOTE refers to 3 VDC continuity light setup Fig 1003 for switch assembly (60 IPL Fig4) actuation points without energizing the 28 V solenoid. Only note inspected, not complete approved revision or Fig1003; no aircraft maintenance advice, no electrical safety generalization. Principle: observe diagnostic response without intended actuator activation. Distinguish read-only state, actual execution, and independent inhibition. Absorb as supporting example of existing Diagnostic Basket / smallest discriminating observation, TOOL005 exact currentness, POIROT/Pumpkin, DFR source custody, not new Bone, tool or permission. Existing R4 candidate lines 11,137,161; Gadget Dec3 Owner Delta; TOOL005 13 accessories; GENESIS IPL F02 existing bounded readonly evidence. No analogy substitutes for actual permission isolation.

## Real READ-only WRITE preflight
Actual files.list in TOOL006 shows parent canonical ID libfile_4c02f85b3c0c8191973eb56a409e2cf3, Editor, version_id string 20, current_version_number absent/null, is_shared absent/null, size 96496; recovery delta and memory archive present. Actual files.manage_library tool contract: expected_current_version requires observed current_version_number for canonical ID upload. Prior failed requests substituted version_id 20; unsupported inference, an actual preflight defect, NOT demonstrated causal explanation of server interruption. No server dry-run endpoint in exposed contract. Do not infer metadata, do not repeat overwrite, do not claim WRITE repaired. Use current_version_number only when actually returned, correct shared vs personal route confirmed, exact export, and subsequent fresh readback. Existing non-destructive additive record verified separately from canonical promotion. READ probe is real, not actuation. No protected state mutation.

## Mindustry A09 / existing FIX02 receiver
Original donor pin 17012d61d9e4c3cbd9820d87e81c24495486ac53; earlier SaveIO / SaveVersion and World load lifecycle inspection in parent and delta; no new donor code copied/executed. Use recovered actual original FIX02 and prior guard from archive file_000000004b9c81f5a13fcc4eea8cc3bc, SHA256 d90851b02d861ea5e829eb0344e11948327ad305ad0ede9298fae7f942587a24. Earlier 22 expected observations not rerun. Local single-process new synthetic source v1, read-only SQLite URI mode=ro, backup to separate scratch specimen, actual copied db_candidate.initialize. Injected RuntimeError after first _add_column on separate scratch copy, not real process crash; source byte identity retained. Actual staged version 5, historic ID/title/outcome retained, outcome_status RESOLVED, integrity_check ok. Exact source pin distinguishes legacy FIX01 (refused by lab admission) vs FIX02 (admitted). Actual FIX02 capture on staged copy with case-distinct mission scopes ABC/abc/ABC gives IDs 1/2/1. 18/18 expected checks, includes read-only negative test and injected interruption. No general writer fence: other process/direct invocation can bypass preflight; earlier mixed writer defect remains ORANGE. No automatic publishing, source migration or native DB change, concurrent/WAL/crash/power-loss proof, independent QA, live installation, new lessons, Bones or XP. Test-owned bounded stage and admission predicate, not standalone production equipment. GREEN reuse existing diagnostic isolation and source-preserving staged local procedure within tested scope, YELLOW broader migration and actual enforced writer policy, ORANGE canonical WRITE/R014F and mixed writers; independent STOP-I unqualified; LAB19 RED; all previous Owner HOLDs PURPLE. GPOS/DM agree. Next: actual writer access boundary qualification and remaining content/mod lifecycle, no blind legacy replay. A09 same archaeology parent; A11 partial; Marusya exact new receipt readback must be verified separately.

## Reproducible local lab
Run embedded script as qualify.py with prior pinned archive as sole argument. Script SHA256 1d0b37e20ed4552baad73426cbdfb69fa5f21a9db0fb984d628ba50e98b3d62d. Results SHA256 41766fb01da3af5b08039d63f8350ec5a3de3f2689bf1f2094b00a25e3867d2f (UTF-8 bytes as saved).

```python
"""Local receiving test, prior pinned archive supplied as argv[1]. No production DB."""
import hashlib, importlib.util, json, sqlite3, sys, tempfile, zipfile
from pathlib import Path
from contextlib import closing
from unittest.mock import patch
sha=lambda b: hashlib.sha256(b).hexdigest()
H=lambda p:sha(p.read_bytes())
archive=Path(sys.argv[1]); expected='d90851b02d861ea5e829eb0344e11948327ad305ad0ede9298fae7f942587a24'
checks=[]
def check(name, got, wanted):
    checks.append({'name':name,'actual':got,'expected':wanted,'pass':got==wanted})
    if got!=wanted: raise AssertionError(name)
def ro(p): return sqlite3.connect(p.resolve().as_uri()+'?mode=ro',uri=True)
def inspect(p):
    with closing(ro(p)) as c:
        return {'version':c.execute("SELECT value FROM meta WHERE key='schema_version'").fetchone()[0], 'integrity':c.execute('PRAGMA integrity_check').fetchone()[0], 'rows':c.execute('SELECT id,title,outcome_score FROM experiences ORDER BY id').fetchall()}
def stage(src,dst):
    with closing(ro(src)) as source, closing(sqlite3.connect(dst)) as dest: source.backup(dest)
def module(name,p):
    s=importlib.util.spec_from_file_location(name,p); m=importlib.util.module_from_spec(s); sys.modules[name]=m;s.loader.exec_module(m);return m
check('prior archive exact outer pin',H(archive),expected)
with tempfile.TemporaryDirectory() as td:
    d=Path(td)
    with zipfile.ZipFile(archive) as z:
        for row in z.read('SHA256SUMS').decode().splitlines():
            digest,name=row.split(None,1); name=name.strip(); assert sha(z.read(name))==digest
        z.extractall(d)
    root=d/'original/fixtures/GPOS_Teen_LAB09_FIX02'; sys.path.insert(0,str(root))
    from gpos_learning import db, adapter
    candidate=module('gpos_learning.db_candidate',d/'db_candidate.py')
    writer_pin='8e688bb11345334a2965a9e2b8ee570cb7d2ced05c8b46a208197ece71ddc47c'
    def admits(path): return H(path)==writer_pin
    src=d/'source_v1.sqlite'
    with closing(sqlite3.connect(src)) as c:
        c.executescript(db.BASE_SCHEMA); c.execute("INSERT INTO meta VALUES ('schema_version','1')"); c.execute("INSERT INTO experiences(created_at,mission_type,title,outcome_score) VALUES ('2026-12-14','review','retained historical fixture',1)");c.commit()
    base=H(src); snapshot=inspect(src)
    check('diagnostic reads version 1 without initialization',snapshot['version'],'1')
    check('diagnostic positive integrity',snapshot['integrity'],'ok')
    with closing(ro(src)) as c:
        try: c.execute("UPDATE meta SET value='5'"); denied=False
        except sqlite3.OperationalError as e: denied='readonly' in str(e).lower()
    check('read-only connection rejects write on disposable specimen',denied,True)
    check('diagnostic leaves specimen bytes exact',H(src),base)
    dst=d/'stage.sqlite';stage(src,dst);candidate.initialize(dst)
    migrated=inspect(dst)
    check('staged existing initializer upgrades copy',migrated['version'],'5')
    check('staged historical identity retained',migrated['rows'],snapshot['rows'])
    check('staged integrity',migrated['integrity'],'ok')
    with closing(ro(dst)) as c: state=c.execute('SELECT outcome_status FROM experiences').fetchone()[0]
    check('actual migration postcondition',state,'RESOLVED')
    check('source remains exact after staged migration',H(src),base)
    broken=d/'interrupted.sqlite';stage(src,broken)
    real=candidate._add_column; calls=[]
    def fail_after_column(con,table,definition):
        real(con,table,definition); calls.append(definition);raise RuntimeError('injected interruption')
    try:
        with patch.object(candidate,'_add_column',fail_after_column): candidate.initialize(broken)
    except RuntimeError as e: interrupted=str(e)=='injected interruption'
    else: interrupted=False
    check('injected interruption reached first migration column',interrupted and len(calls)==1,True)
    check('source preserved after failed stage',H(src),base)
    check('failed stage not at target version',inspect(broken)['version'],'1')
    check('same-schema old writer refused by exact source-pin admission',admits(d/'baseline_adapter.py'),False)
    check('actual FIX02 writer eligible by exact source pin',admits(root/'gpos_learning/adapter.py'),True)
    # Only authorized local staged path, no interception of direct writers.
    a=adapter.ObservationAdapter(dst); kw=dict(actor='EXTERNAL',text='test evidence',source='lab',project_name='P',source_refs='test://new-stage',mission_type='review')
    r1=a.capture(adapter.Observation(mission_key='ABC',**kw));r2=a.capture(adapter.Observation(mission_key='abc',**kw));r3=a.capture(adapter.Observation(mission_key='ABC',**kw))
    check('actual admitted writer preserves exact scope and replay',[r1['observation_id'],r2['observation_id'],r3['observation_id']],[1,2,1])
    check('source remains exact after staged captures',H(src),base)
    check('prior archive unchanged',H(archive),expected)
print(json.dumps({'checks':checks,'scope':'single-process synthetic closed SQLite files; admission only, not an enforced writer fence; no publish or crash/power-loss or native runtime proof'},indent=2,ensure_ascii=False))
```

```json
{
  "checks": [
    {
      "name": "prior archive exact outer pin",
      "actual": "d90851b02d861ea5e829eb0344e11948327ad305ad0ede9298fae7f942587a24",
      "expected": "d90851b02d861ea5e829eb0344e11948327ad305ad0ede9298fae7f942587a24",
      "pass": true
    },
    {
      "name": "diagnostic reads version 1 without initialization",
      "actual": "1",
      "expected": "1",
      "pass": true
    },
    {
      "name": "diagnostic positive integrity",
      "actual": "ok",
      "expected": "ok",
      "pass": true
    },
    {
      "name": "read-only connection rejects write on disposable specimen",
      "actual": true,
      "expected": true,
      "pass": true
    },
    {
      "name": "diagnostic leaves specimen bytes exact",
      "actual": "56c2b691d5586f4c3882f42a21d0ed40ca8c3285a86dd055199b5beae62d8c6a",
      "expected": "56c2b691d5586f4c3882f42a21d0ed40ca8c3285a86dd055199b5beae62d8c6a",
      "pass": true
    },
    {
      "name": "staged existing initializer upgrades copy",
      "actual": "5",
      "expected": "5",
      "pass": true
    },
    {
      "name": "staged historical identity retained",
      "actual": [
        [
          1,
          "retained historical fixture",
          1
        ]
      ],
      "expected": [
        [
          1,
          "retained historical fixture",
          1
        ]
      ],
      "pass": true
    },
    {
      "name": "staged integrity",
      "actual": "ok",
      "expected": "ok",
      "pass": true
    },
    {
      "name": "actual migration postcondition",
      "actual": "RESOLVED",
      "expected": "RESOLVED",
      "pass": true
    },
    {
      "name": "source remains exact after staged migration",
      "actual": "56c2b691d5586f4c3882f42a21d0ed40ca8c3285a86dd055199b5beae62d8c6a",
      "expected": "56c2b691d5586f4c3882f42a21d0ed40ca8c3285a86dd055199b5beae62d8c6a",
      "pass": true
    },
    {
      "name": "injected interruption reached first migration column",
      "actual": true,
      "expected": true,
      "pass": true
    },
    {
      "name": "source preserved after failed stage",
      "actual": "56c2b691d5586f4c3882f42a21d0ed40ca8c3285a86dd055199b5beae62d8c6a",
      "expected": "56c2b691d5586f4c3882f42a21d0ed40ca8c3285a86dd055199b5beae62d8c6a",
      "pass": true
    },
    {
      "name": "failed stage not at target version",
      "actual": "1",
      "expected": "1",
      "pass": true
    },
    {
      "name": "same-schema old writer refused by exact source-pin admission",
      "actual": false,
      "expected": false,
      "pass": true
    },
    {
      "name": "actual FIX02 writer eligible by exact source pin",
      "actual": true,
      "expected": true,
      "pass": true
    },
    {
      "name": "actual admitted writer preserves exact scope and replay",
      "actual": [
        1,
        2,
        1
      ],
      "expected": [
        1,
        2,
        1
      ],
      "pass": true
    },
    {
      "name": "source remains exact after staged captures",
      "actual": "56c2b691d5586f4c3882f42a21d0ed40ca8c3285a86dd055199b5beae62d8c6a",
      "expected": "56c2b691d5586f4c3882f42a21d0ed40ca8c3285a86dd055199b5beae62d8c6a",
      "pass": true
    },
    {
      "name": "prior archive unchanged",
      "actual": "d90851b02d861ea5e829eb0344e11948327ad305ad0ede9298fae7f942587a24",
      "expected": "d90851b02d861ea5e829eb0344e11948327ad305ad0ede9298fae7f942587a24",
      "pass": true
    }
  ],
  "scope": "single-process synthetic closed SQLite files; admission only, not an enforced writer fence; no publish or crash/power-loss or native runtime proof"
}
```
