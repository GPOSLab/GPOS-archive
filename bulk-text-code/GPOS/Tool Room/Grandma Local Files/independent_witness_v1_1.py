#!/usr/bin/env python3
import contextlib, io, hashlib, json, tempfile
from pathlib import Path
import importlib.util

p=Path(__file__).with_name('gpos_files_v1_1.py')
s=importlib.util.spec_from_file_location('localtool',p)
t=importlib.util.module_from_spec(s);s.loader.exec_module(t)
def digest(b):return hashlib.sha256(b).hexdigest()
with tempfile.TemporaryDirectory(prefix='gpos-independent-') as d:
    home=Path(d);root=home/'storage'/'shared'/'GPOS';root.mkdir(parents=True)
    tools=home/'GPOS'/'LocalTools';out=io.StringIO()
    with contextlib.redirect_stdout(out):assert t.main(['folders'],root,tools)==0
    (root/'BACKUPS').mkdir()
    (root/'BACKUPS'/'KEEP_ME').write_bytes(b'TO_NOT_TOUCH')
    (root/'APK').mkdir();(root/'APK'/'Projects').mkdir()
    raw=b'GPOS_FAKE_DEBUG_TEST_APK_'+bytes(range(60))
    (root/'Downloads'/'GPOS_FirstBun_DEBUG.apk').write_bytes(raw)
    (root/'Downloads'/'GPOS_KeyGen_TEST.apk').write_bytes(b'PROTECTED_KEYGEN_TEST')
    (root/'Downloads'/'note.txt').write_bytes(b'NOTE_WILL_MOVE')
    with contextlib.redirect_stdout(out):
        assert t.main(['plan'],root,tools)==0
        assert t.main(['copy','Downloads/GPOS_FirstBun_DEBUG.apk','Test/GPOS_FirstBun_DEBUG.apk'],root,tools)==0
        assert t.main(['move','Downloads/note.txt','Applications/note.txt'],root,tools)==0
        assert t.main(['scan'],root,tools)==0
    assert (root/'Downloads'/'GPOS_FirstBun_DEBUG.apk').read_bytes()==raw
    assert (root/'Test'/'GPOS_FirstBun_DEBUG.apk').read_bytes()==raw
    assert not (root/'Downloads'/'note.txt').exists()
    assert (root/'Applications'/'note.txt').read_bytes()==b'NOTE_WILL_MOVE'
    assert (root/'Downloads'/'GPOS_KeyGen_TEST.apk').read_bytes()==b'PROTECTED_KEYGEN_TEST'
    assert (root/'BACKUPS'/'KEEP_ME').read_bytes()==b'TO_NOT_TOUCH'
    assert (root/'APK'/'Projects').is_dir()
    docs=[json.loads(q.read_text()) for q in (tools/'receipts').glob('FILES-*.json')]
    ops={v['operation'] for v in docs}
    assert {'folders','plan','copy_complete','verified_move_predelete','move_complete','scan'}<=ops
    for v in docs:
        if v.get('operation') in ('copy_complete','move_complete'):
            assert digest((root/v['destination']).read_bytes())==v['sha256']
            assert v['bytes']==(root/v['destination']).stat().st_size
    assert any(v['operation']=='plan' and v['candidates']==1 for v in docs)
    print('INDEPENDENT_WITNESS=PASS')
    print('OPERATIONS='+','.join(sorted(ops)))
    print('RECEIPTS='+str(len(docs)))
    print('COPY_HASH='+digest(raw))
    print('PROTECTED_KEYGEN=KEPT')
    print('BACKUPS_AND_LEGACY_APK=KEPT')
    print('NO_PHONE_OR_CLOUD_USED=TRUE')
