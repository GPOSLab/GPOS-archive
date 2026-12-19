"""Controlled local test with actual recovered JOIN03 snapshot bytes and FIX01 receipt line pins.
Usage: python this_file.py <original JOIN03 zip>. No Qwen/Ant Farm/BENDER calls.
"""
import copy, hashlib, importlib, json, pathlib, sys, tempfile, zipfile
from GPOS_FIX01_Citation_Witness_Candidate import verify, binding, Hold
archive = pathlib.Path(sys.argv[1]); raw = archive.read_bytes()
assert hashlib.sha256(raw).hexdigest() == '0f5baed734cdd9cdbde4a640fa65c465b17b2944250663e21bf19fc96cbf612f'
# Exact historical field receipt selected-document IDs, line numbers and quote hashes.
# Transcribed from readable receipt, not claimed raw-byte receipt recovery.
fields = [('chessboard',211,'fcbea0c9a3575dfbc6bc99555cfc7f7c47da1ffbffb3325b5b56e257d90bd01b'),('crew',17,'64cf08081167adf3bc146923bda5c4f9bdf90bb3aed5f3f4f25716e0c8d00e56'),('crew',11,'ac1d4ec93ca9e93e5b3c9e1f83800ef219d14ee2a921f94c41d3da3942a9b23a'),('frontdoor',15,'1ae2d268a26345db093ba59feded9442d21566e8af6c5ea330a984c1b805e6e3')]
mission='GPOS-OWNER-21d3662efe014108a763493d9a97db77'; question='What proof is needed before GPOS says a specialist method fired?'
with tempfile.TemporaryDirectory() as td:
    with zipfile.ZipFile(archive) as z:
        assert z.testzip() is None
        for info in z.infolist():
            p=pathlib.PurePosixPath(info.filename); assert not p.is_absolute() and '..' not in p.parts
        z.extractall(td)
    root=pathlib.Path(td)/'GPOS_ONE_TEAM_LIBRARIAN_JOIN03'
    sys.dont_write_bytecode=True
    sys.path.insert(0,str(root))
    lib=importlib.import_module('gpos_tool006_librarian_join03')
    assert hashlib.sha256(pathlib.Path(lib.__file__).read_bytes()).hexdigest()=='a18eafe0c77006e9da4b0bcfc2b4838d2d8333077166d56032f7fff412346892'
    cfg=lib.catalog(); docs=[]
    for sid,n,h in fields:
        e=cfg['sources'][sid]; q=lib.read_snapshot(e).splitlines()[n-1].strip()
        assert hashlib.sha256(q.encode()).hexdigest()==h, (sid,n)
        if not docs or docs[-1]['source_id']!=sid:
            docs.append({'source_id':sid,'file':pathlib.Path(e['path']).name,'sha256':e['sha256'],'provenance':e['provenance'],'verified_snapshot_not_live_current':True,'evidence_lines':[]})
        docs[-1]['evidence_lines'].append({'line':n,'quote':q,'normalized_quote_sha256':h,'complete_source_line':True})
    assert 'proportionate postcondition' not in docs[0]['evidence_lines'][0]['quote']
    assert 'proportionate postcondition' in docs[2]['evidence_lines'][0]['quote']
    base={'mission_id':mission,'context_sha256':binding(mission,question,docs),'references':[{'source_id':'chessboard','line':211},{'source_id':'frontdoor','line':15}]}
    results=[]
    def check(name, expected, mutate=lambda d,r:None):
        d,r=copy.deepcopy(docs),copy.deepcopy(base); mutate(d,r)
        try:
            out=verify(mission,question,d,r); got=out['citation_integrity']
            assert out['semantic_support']=='NOT_VERIFIED' and out['final_decision']=='HOLD_UNPROVEN_ACTION' and not out['authorization']
            assert [v['quote_sha256'] for v in out['evidence']]==[fields[0][2],fields[3][2]]
        except Hold as exc: got=str(exc)
        assert got==expected,(name,expected,got); results.append({'case':name,'expected':expected,'actual':got})
    check('both actual lines', 'PASS_EXACT_ADMITTED_LINES_ONLY')
    check('old prose answer is not a verified citation return','RETURN_SCHEMA',lambda d,r:r.update(FACT='FIRED requires verified effect and proportionate postcondition, per Chessboard line 211.'))
    check('wrong mission','WRONG_CONTEXT',lambda d,r:r.update(mission_id='wrong'))
    check('wrong context','WRONG_CONTEXT',lambda d,r:r.update(context_sha256='0'*64))
    check('wrong document','NOT_ADMITTED_REFERENCE',lambda d,r:r['references'][0].update(source_id='unknown'))
    check('wrong line','NOT_ADMITTED_REFERENCE',lambda d,r:r['references'][0].update(line=15))
    check('duplicate ref','DUPLICATE_REFERENCE',lambda d,r:r['references'].__setitem__(1,r['references'][0]))
    check('extra claim','REFERENCE_SCHEMA',lambda d,r:r['references'][0].update(claim='all work verified'))
    check('bool line','REFERENCE_SCHEMA',lambda d,r:r['references'][0].update(line=True))
    check('empty refs','REFERENCE_COUNT',lambda d,r:r.update(references=[]))
    check('quote tamper','LINE_DIGEST',lambda d,r:d[0]['evidence_lines'][0].update(quote='fake'))
    check('false currentness','SOURCE_SCOPE',lambda d,r:d[0].update(verified_snapshot_not_live_current=False))
    check('truncated line flag','LINE_FORMAT',lambda d,r:d[0]['evidence_lines'][0].update(complete_source_line=False))
    print(json.dumps({'scope':'isolated local receipt-derived test; actual original Librarian read_snapshot and catalog executed','source_archive_sha256':hashlib.sha256(raw).hexdigest(),'field_receipt_id':mission,'field_receipt_raw_bytes_available':False,'field_quote_hashes_matched':4,'known_mismatch':'Chessboard 211 lacks proportionate postcondition; Front Door 15 contains it','results':results,'semantic_support':'NOT_VERIFIED','native_integration':'NOT_RUN','owner_gate':'HOLD_UNPROVEN_ACTION'},indent=2))
