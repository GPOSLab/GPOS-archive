import copy, datetime as dt, json, pathlib, unittest, sys
sys.path.insert(0,str(pathlib.Path(__file__).parent))
import gpos_tool006_s9_stage14_fixed_action_preflight_v01 as p
NOW=dt.datetime(2026,11,18,22,19,0,tzinfo=dt.timezone.utc)
DEVICE=p.DEVICE
S='3b1db3c2-518f-4492-b69b-3d9a5b7c3a53'
BASE={'checked_at_utc':'2026-11-18T22:18:45+00:00',
'device':{'device_id':DEVICE,'enabled':True,'last_seen':'2026-11-18T22:18:40+00:00'},
'lifecycle':[{'session_id':S,'phase':'READY','proof':'LOCK_PID_ALIVE_STOP_ABSENT_SHIFT_STARTED','received_at':'2026-11-18T22:17:00+00:00'}],
'outstanding_jobs':0,'core_version':16}
def raw(x):return json.dumps(x).encode()
class Stage14(unittest.TestCase):
 def test_valid_observation_hold_ingress(self):
  x=p.inspect(raw(BASE),now=NOW)
  self.assertEqual(x['action'],'PPF_DISK_STATUS')
  self.assertFalse(x['job_enqueued']);self.assertFalse(x['chat_origin_authenticated']);self.assertFalse(x['remote_wake_available'])
  self.assertIn('HOLD',x['original_tool006_guard'])
 def test_pinned_guard(self):p.verify_guard()
 def bad(self,fn,why):
  a=copy.deepcopy(BASE);fn(a)
  with self.assertRaises(p.Hold) as ex:p.inspect(raw(a),now=NOW)
  self.assertEqual(str(ex.exception),why)
 def test_wrong_device(self):self.bad(lambda a:a['device'].update(device_id='other'),'HOLD_DEVICE_IDENTITY')
 def test_disabled(self):self.bad(lambda a:a['device'].update(enabled=False),'HOLD_DEVICE_IDENTITY')
 def test_not_boolean_enabled(self):self.bad(lambda a:a['device'].update(enabled=1),'HOLD_DEVICE_IDENTITY')
 def test_stale_heartbeat(self):self.bad(lambda a:a['device'].update(last_seen='2026-11-18T22:15:00+00:00'),'HOLD_HEARTBEAT_STALE')
 def test_future_heartbeat(self):self.bad(lambda a:a['device'].update(last_seen='2026-11-18T22:25:00+00:00'),'HOLD_HEARTBEAT_STALE')
 def test_queued(self):self.bad(lambda a:a.update(outstanding_jobs=1),'HOLD_QUEUE_NOT_EMPTY')
 def test_string_jobs(self):self.bad(lambda a:a.update(outstanding_jobs='0'),'HOLD_QUEUE_NOT_EMPTY')
 def test_boolean_jobs(self):self.bad(lambda a:a.update(outstanding_jobs=False),'HOLD_QUEUE_NOT_EMPTY')
 def test_bad_core(self):self.bad(lambda a:a.update(core_version=15),'HOLD_CORE_VERSION')
 def test_bool_core(self):self.bad(lambda a:a.update(core_version=True),'HOLD_CORE_VERSION')
 def test_lifecycle_empty(self):self.bad(lambda a:a.update(lifecycle=[]),'HOLD_LIFECYCLE_SHAPE')
 def test_no_ready(self):self.bad(lambda a:a['lifecycle'][0].update(phase='STOP_VERIFIED',proof='STOP_0600_LOCK_ABSENT_ENABLE_ABSENT_SHIFT_STOPPED'),'HOLD_RECEIVER_STOPPED')
 def test_stop_present(self):self.bad(lambda a:a['lifecycle'].append({'session_id':S,'phase':'STOP_VERIFIED','proof':'STOP_0600_LOCK_ABSENT_ENABLE_ABSENT_SHIFT_STOPPED','received_at':'2026-11-18T22:18:00+00:00'}),'HOLD_RECEIVER_STOPPED')
 def test_mixed_session(self):self.bad(lambda a:a['lifecycle'].append({'session_id':'eac0b60a-d92b-438a-879a-6f508fdcb5f1','phase':'STOP_VERIFIED','proof':'STOP_0600_LOCK_ABSENT_ENABLE_ABSENT_SHIFT_STOPPED','received_at':'2026-11-18T22:18:00+00:00'}),'HOLD_MIXED_SESSION')
 def test_fake_proof(self):self.bad(lambda a:a['lifecycle'][0].update(proof='OK'),'HOLD_INVALID_LIFECYCLE_PROOF')
 def test_old_ready(self):self.bad(lambda a:a['lifecycle'][0].update(received_at='2026-11-18T22:10:00+00:00'),'HOLD_READY_TOO_OLD')
 def test_future_ready(self):self.bad(lambda a:a['lifecycle'][0].update(received_at='2026-11-18T22:21:00+00:00'),'HOLD_FUTURE_LIFECYCLE')
 def test_extra_job_field(self):self.bad(lambda a:a.update(shell='sh'),'HOLD_FIELDS')
 def test_bad_lifecycle_field(self):self.bad(lambda a:a['lifecycle'][0].update(shell='sh'),'HOLD_LIFECYCLE_FIELDS')
 def test_stale_snapshot(self):self.bad(lambda a:a.update(checked_at_utc='2026-11-18T22:15:00+00:00'),'HOLD_STALE_OBSERVATION')
 def test_unknown_phase(self):self.bad(lambda a:a['lifecycle'][0].update(phase='LAUNCHED'),'HOLD_INVALID_LIFECYCLE_PROOF')
 def test_bad_timestamp(self):self.bad(lambda a:a['device'].update(last_seen='nonsense'),'HOLD_BAD_HEARTBEAT')
 def test_wrong_timestamp_offset(self):self.bad(lambda a:a['device'].update(last_seen='2026-11-18T17:18:40-05:00'),'HOLD_BAD_HEARTBEAT')
 def test_duplicate_json_field(self):
  with self.assertRaises(p.Hold) as ex:p.inspect(b'{"checked_at_utc":1,"checked_at_utc":2}',now=NOW)
  self.assertEqual(str(ex.exception),'HOLD_DUPLICATE_FIELD')
 def test_max_bytes(self):
  with self.assertRaises(p.Hold):p.inspect(b'x'*4097,now=NOW)
 def test_mutated_original_guard(self):
  old=p.ORIGINAL_GUARD_PIN;p.ORIGINAL_GUARD_PIN='0'*64
  try:
   with self.assertRaises(p.Hold):p.verify_guard()
  finally:p.ORIGINAL_GUARD_PIN=old
 def test_bad_now(self):
  with self.assertRaises(p.Hold):p.inspect(raw(BASE),now=dt.datetime.now())
 def test_no_network_sql_or_shell(self):
  src=pathlib.Path(p.__file__).read_text()
  self.assertNotIn('subprocess',src);self.assertNotIn('execute_sql(',src)
  self.assertNotIn('urllib.request',src)
 def test_nobody_can_request_action_by_data(self):
  for field in ('owner_go','authenticated_chat_origin_proven','action','payload'):
   with self.assertRaises(p.Hold):p.inspect(raw(dict(BASE,**{field:'true'})),now=NOW)
if __name__=='__main__':unittest.main(verbosity=2)
