import unittest
from datetime import datetime,timezone,timedelta
from dataclasses import replace
from gpos_tool006_stage14b_transport_gate_v01 import *

NOW=datetime(2026,11,18,23,0,tzinfo=timezone.utc)
RID='3b1db3c2-518f-4492-b69b-3d9a5b7c3a53'
R=Lifecycle(S9,RID,'READY',EXPECTED_PROOF['READY'],NOW-timedelta(minutes=1))
T=Lifecycle(S9,RID,'STOP_VERIFIED',EXPECTED_PROOF['STOP_VERIFIED'],NOW)
BASE=Snapshot(S9,True,NOW-timedelta(seconds=10),NOW,16,0,(R,))

class Gate(unittest.TestCase):
 def assert_v(self,s,code):self.assertEqual(inspect(s,now=NOW).verdict,code)
 def test_live_source_only(self):
  v=inspect(BASE,now=NOW)
  self.assertEqual(v.verdict,'PREFLIGHT_ONLY')
  self.assertFalse(v.may_enqueue or v.may_wake or v.chat_authenticated)
  self.assertEqual(v.action,'PPF_DISK_STATUS');self.assertEqual(v.payload,())
 def test_stop(self):self.assert_v(replace(BASE,lifecycle=(R,T)),'HOLD_STOP_PROVEN')
 def test_stale_heartbeat(self):self.assert_v(replace(BASE,last_seen=NOW-timedelta(seconds=91)),'HOLD_HEARTBEAT_STALE')
 def test_stale_observation(self):self.assert_v(replace(BASE,observed_at=NOW-timedelta(seconds=31)),'HOLD_STALE_SNAPSHOT')
 def test_future_observation(self):self.assert_v(replace(BASE,observed_at=NOW+timedelta(seconds=11)),'HOLD_STALE_SNAPSHOT')
 def test_future_heartbeat(self):self.assert_v(replace(BASE,last_seen=NOW+timedelta(seconds=11)),'HOLD_HEARTBEAT_STALE')
 def test_wrong_device(self):self.assert_v(replace(BASE,device_id='other'),'HOLD_WRONG_DEVICE')
 def test_disabled(self):self.assert_v(replace(BASE,enabled=False),'HOLD_WRONG_DEVICE')
 def test_bool_core(self):self.assert_v(replace(BASE,core_version=True),'HOLD_CORE_DRIFT')
 def test_core_drift(self):self.assert_v(replace(BASE,core_version=17),'HOLD_CORE_DRIFT')
 def test_outstanding(self):self.assert_v(replace(BASE,outstanding=1),'HOLD_OUTSTANDING')
 def test_bool_queue(self):self.assert_v(replace(BASE,outstanding=False),'HOLD_OUTSTANDING')
 def test_empty_lifecycle(self):self.assert_v(replace(BASE,lifecycle=()),'HOLD_LIFECYCLE')
 def test_wrong_proof(self):self.assert_v(replace(BASE,lifecycle=(replace(R,proof='READY'),)),'HOLD_LIFECYCLE')
 def test_wrong_lifecycle_device(self):self.assert_v(replace(BASE,lifecycle=(replace(R,device_id='other'),)),'HOLD_LIFECYCLE')
 def test_duplicate_ready(self):self.assert_v(replace(BASE,lifecycle=(R,R)),'HOLD_LIFECYCLE')
 def test_mixed_session(self):self.assert_v(replace(BASE,lifecycle=(R,replace(T,session_id='other'))),'HOLD_LIFECYCLE')
 def test_bad_phase(self):self.assert_v(replace(BASE,lifecycle=(replace(R,phase='EXEC'),)),'HOLD_LIFECYCLE')
 def test_future_ready(self):self.assert_v(replace(BASE,lifecycle=(replace(R,received_at=NOW+timedelta(seconds=11)),)),'HOLD_LIFECYCLE')
 def test_stale_ready(self):self.assert_v(replace(BASE,lifecycle=(replace(R,received_at=NOW-timedelta(minutes=6)),)),'HOLD_READY_STALE')
 def test_wrong_clock(self):self.assertEqual(inspect(BASE,now=NOW.replace(tzinfo=None)).verdict,'HOLD_BAD_EVIDENCE')
 def test_wrong_snapshot_type(self):self.assertEqual(inspect({},now=NOW).verdict,'HOLD_BAD_EVIDENCE')
 def test_untrusted_flags_all_false(self):
  v=wake_path(boot_proven=True,termux_external_command_authorized=False,android_push_listener_field_proven=False,authenticated_owner_ingress_field_proven=False)
  self.assertEqual(v.verdict,'HOLD_NO_LOCAL_BRIDGE');self.assertFalse(v.may_wake)
 def test_boot_missing(self):self.assertEqual(wake_path(boot_proven=False,termux_external_command_authorized=True,android_push_listener_field_proven=True,authenticated_owner_ingress_field_proven=True).verdict,'HOLD_NO_NATIVE_BOOT')
 def test_push_missing(self):self.assertEqual(wake_path(boot_proven=True,termux_external_command_authorized=True,android_push_listener_field_proven=False,authenticated_owner_ingress_field_proven=True).verdict,'HOLD_NO_REMOTE_DOORBELL')
 def test_owner_missing(self):self.assertEqual(wake_path(boot_proven=True,termux_external_command_authorized=True,android_push_listener_field_proven=True,authenticated_owner_ingress_field_proven=False).verdict,'HOLD_NO_OWNER_INGRESS')
 def test_all_claimed_not_evidence(self):
  v=wake_path(boot_proven=True,termux_external_command_authorized=True,android_push_listener_field_proven=True,authenticated_owner_ingress_field_proven=True)
  self.assertEqual(v.verdict,'DESIGN_READY_NOT_DEPLOYED');self.assertFalse(v.may_wake or v.may_enqueue or v.chat_authenticated)
 def test_no_credentials_in_source(self):
  import inspect as pyinspect,gpos_tool006_stage14b_transport_gate_v01 as module
  src=pyinspect.getsource(module)
  for s in ('service_role_key','gpos_core_jobs\")','curl -','private_key','x-core-signature'):
   self.assertNotIn(s,src)

if __name__=='__main__':unittest.main(verbosity=2)
