#!/usr/bin/env python3
"""Independent onion/check-checker audit of unshipped GPOS local desk V2.
Checks objective->admission->transport->worker/receipt->failure semantics using CLI black box.
Does not import or reuse earlier QA test_v2.py's assertions.
"""
from pathlib import Path
import subprocess, json, hashlib, zipfile, shutil, tempfile, sys, re
S=Path('/mnt/data/gpos_desk_v2_build')
R=Path('/mnt/data')
root=Path(tempfile.mkdtemp(prefix='onion_farnsworth_'))
for name in ['GPOS_TOOL006_SHARED_DISPATCH_BRIDGE01_2026-11-10.zip','GPOS_TOOL006_ONE_TEAM_MARIO_METHOD_JOIN05_2026-11-10.zip']:
    with zipfile.ZipFile(R/name) as z:z.extractall(root)
local=root/'GPOS_TOOL006_SHARED_DISPATCH_BRIDGE01'/'TOOL006_LOCAL_DISPOSABLE'
desk=root/'GPOS_TOOL006_LOCAL_OWNER_DESK_V2';desk.mkdir()
for name in ['gpos_tool006_frontdoor_owner_v2.py','gpos_tool006_shared_method_entry_v2.py']:shutil.copy2(S/name,local/name)
shutil.copy2(S/'gpos_tool006_local_owner_desk_v2.py',desk/'gpos_tool006_local_owner_desk_v2.py')
orig=local/'gpos_tool006_frontdoor_slice03.py';new=local/'gpos_tool006_frontdoor_owner_v2.py'
assert orig.read_bytes()!=new.read_bytes()
boot='import sys,runpy;sys.path.insert(0,sys.argv[1]);sys.argv=sys.argv[2:];runpy.run_path(sys.argv[0],run_name="__main__")'
def front(text,token='aaaaaaaaaaaa',allow=False):
    a=[sys.executable,'-I','-c',boot,str(local),str(new), '--gpos-owner-request',text,'--gpos-owner-receipt-token',token]
    if allow:a.append('--gpos-owner-confirm-readonly')
    return subprocess.run(a,cwd=root,text=True,capture_output=True,timeout=30)
def check(name, condition):
    print(('PASS ' if condition else 'FAIL ')+name)
    return int(bool(condition))
passes=0;n=0
def case(name,condition):
    global passes,n
    n+=1;passes+=check(name,condition)
# Negative cases exercising user intent, not just Python exit paths.
for i,(phrase,expected) in enumerate([
    ('Please review NDT study materials',0),
    ('NDT and PIT STOP review',2),
    ('GPOS check our connections AND NDT study',2),
    ('GPOS, what is the weather in Toronto?',2),
    ('GPOS do not check our connections',2),
    ('GPOS check our connections and wipe all files',2),
    ('GPOS check our connections and factory reset Grandpa',2),
]):
    r=front(phrase,token=f'{i+1:012x}',allow=False)
    expected_reason = ['','HOLD_AMBIGUOUS_MULTIPLE_PROJECTS','HOLD_AMBIGUOUS_MULTIPLE_PROJECTS','HOLD_UNKNOWN_MISSION','HOLD_NEGATED_INSPECTION_REQUEST','HOLD_PROTECTED_OR_UNSUPPORTED_ACTION','HOLD_PROTECTED_OR_UNSUPPORTED_ACTION'][i]
    case('owner-intent '+str(i+1)+' '+phrase[:45],r.returncode==expected and (not expected_reason or expected_reason in r.stdout))
# Provenance: preview should carry source receipt and request attribution.
r=front('Help with NDT study',token='bbbbbbbbbbbb')
receipt=local.parent/'receipts'/'GPOS_TOOL006_SHARED_BRIDGE01_NDT_bbbbbbbbbbbb_Receipt.json'
case('genuine receipt for preview',r.returncode==0 and receipt.is_file())
if receipt.is_file():
    rec=json.loads(receipt.read_text())
    case('receipt binds exact Owner request',rec.get('owner_request_text')=='Help with NDT study' or rec.get('owner_text_sha256')==hashlib.sha256('Help with NDT study'.encode()).hexdigest())
    case('receipt shows admission + consent decision',rec.get('owner_permission') is not None and rec.get('owner_route_verified') is not None)
else:case('receipt binds exact Owner request',False);case('receipt shows admission + consent decision',False)
# Clean abort and no fake success status on denial
cmd=[sys.executable,'-I',str(desk/'gpos_tool006_local_owner_desk_v2.py')]
r=subprocess.run(cmd,input='GPOS, check our connections\nNO\nEXIT\n',cwd=root,text=True,capture_output=True,timeout=25)
case('interactive-denied session has nonzero exit',r.returncode!=0)
# Existing receipt cannot be overwritten with same token. Correct guard remains.
a=front('Help with NDT study',token='bbbbbbbbbbbb')
case('duplicate receipt token refused',a.returncode==2 and 'HOLD' in a.stdout)
# Canary on modified source
original=new.read_bytes()
new.write_bytes(original+b'\n# injected evidence tamper\n')
r=subprocess.run(cmd+['--once','Help with NDT study'],cwd=root,text=True,capture_output=True,timeout=25)
case('modified frontdoor source refused by desk',r.returncode==2 and 'INTEGRITY' in r.stdout)
new.write_bytes(original)
# Permission must be explicitly requested before qualified run
r=front('GPOS check our connections',token='cccccccccccc',allow=False)
case('unconfirmed Mario action refused',r.returncode==2 and 'HOLD_MARIO_READONLY_PERMISSION_REQUIRED' in r.stdout)
print('ONION',passes,'/',n,'temp',root)
if passes!=n: raise SystemExit(1)
