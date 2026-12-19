import sys, json, datetime as dt, uuid, pathlib, subprocess, tempfile
sys.path.insert(0,str(pathlib.Path(__file__).parent))
import gpos_tool006_owner_intent_guard as a
NOW=dt.datetime(2026,11,11,11,15,0,tzinfo=dt.timezone.utc)
BASE={"schema":a.SCHEMA,"request_id":str(uuid.UUID('d2ab3fd0-224e-4e53-bc4c-d41e9d18eed1')),
      "issued_at_utc":"2026-11-11T11:14:00Z","operation":a.OPERATION,"mission":"universe","owner_gate":"HOLD"}
cases=0
def encode(x):return json.dumps(x).encode('utf8')
def ok(name, inp=None, expect=None, seen=None):
 global cases
 try:
  got=a.inspect(encode(BASE if inp is None else inp),now=NOW,seen=seen)
  assert expect is None and got['decision']=='HOLD_UNAUTHENTICATED_ORIGIN' and not got['authenticated_chat_origin_proven'] and not got['qualified_method_executed']
 except a.Hold as e:
  assert expect==str(e),(name,str(e),expect)
 cases+=1
ok('valid but unauthenticated')
for m in ['universe','pitstop','ndt','fairy']:
 x=dict(BASE,mission=m);ok(m,x)
for c,x,err in [
 ('new command',dict(BASE,operation='RUN_COMMAND'),'HOLD_UNQUALIFIED_INTENT'),
 ('shell injection',dict(BASE,mission='universe;del C:\\*'),'HOLD_UNQUALIFIED_INTENT'),
 ('fabricate approval',dict(BASE,owner_gate='GO'),'HOLD_CANNOT_CLAIM_OWNER_APPROVAL'),
 ('claimed origin flag',dict(BASE,authenticated_chat_origin_proven=True),'HOLD_UNKNOWN_OR_MISSING_FIELDS'),
 ('missing key',{k:v for k,v in BASE.items() if k!='mission'},'HOLD_UNKNOWN_OR_MISSING_FIELDS'),
 ('invalid request id',dict(BASE,request_id='not-a-uuid'),'HOLD_INVALID_REQUEST_ID'),
 ('stale',dict(BASE,issued_at_utc='2026-11-11T11:00:00Z'),'HOLD_STALE_OR_FUTURE_PACKET'),
 ('future',dict(BASE,issued_at_utc='2026-11-11T11:16:00Z'),'HOLD_STALE_OR_FUTURE_PACKET'),
 ('unsupported type',dict(BASE,mission=['ndt']),'HOLD_WRONG_FIELD_TYPE'),
 ('wrong schema',dict(BASE,schema='gpos/fake/2'),'HOLD_WRONG_SCHEMA'),
 ]:ok(c,x,err)
shared=set();ok('first session proposal',seen=shared);ok('session replay',expect='HOLD_SESSION_DUPLICATE_REQUEST',seen=shared)
for name,raw,err in [
 ('repeated JSON key',b'{"schema":"x","schema":"y"}','HOLD_DUPLICATE_FIELD'),
 ('oversize',b'x'*2100,'HOLD_PACKET_SIZE'),
 ('nested JSON',b'{"x":["y"]}','HOLD_UNKNOWN_OR_MISSING_FIELDS'),
 ('invalid utf8',b'\xff\x00','HOLD_INVALID_JSON'),
 ]:
 try:a.inspect(raw,now=NOW);raise AssertionError(name)
 except a.Hold as e:assert str(e)==err,(name,str(e),err)
 cases+=1
# CLI: a well-formed input never exits 0; ensures no bogus success/execute.
with tempfile.TemporaryDirectory() as d:
 p=pathlib.Path(d)/'proposal.json';p.write_bytes(encode(BASE))
 r=subprocess.run([sys.executable,str(pathlib.Path(a.__file__)), '--packet',str(p)],capture_output=True,text=True)
 assert r.returncode==2 and 'HOLD_UNAUTHENTICATED_ORIGIN' in r.stdout
 cases+=1
print('GPOS_OWNER_INGRESS_ADMISSION_TESTS_PASS',cases)
