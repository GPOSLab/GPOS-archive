#!/usr/bin/env python3
import contextlib
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import socketserver
from http.server import BaseHTTPRequestHandler
import subprocess
import sys
import threading
import tempfile
import unittest
from unittest import mock

ROOT=Path(__file__).resolve().parent/'old'
DESK=ROOT/'GPOS_TOOL006_LOCAL_OWNER_DESK'
BRIDGE=ROOT/'GPOS_TOOL006_SHARED_DISPATCH_BRIDGE01'
sys.path.insert(0,str(DESK))
import gpos_tool006_local_owner_desk as m

class Model(BaseHTTPRequestHandler):
    prompts=[]
    def do_POST(self):
        if self.path!='/v1/chat/completions': self.send_error(404);return
        content_length = int(self.headers.get('Content-Length','0'))
        payload=json.loads(self.rfile.read(content_length))
        Model.prompts.append(payload)
        response={'model':'MOCK_QWEN_FOR_LOCAL_QA','choices':[{'message':{'content':'PURPOSE: Bounded check. FOUND: Source-backed route. WHO: Mario method is separate from other proposals. LIMIT: Full currentness not proven. NEXT: Keep Owner HOLD.'}}]}
        raw=json.dumps(response).encode('utf8')
        self.send_response(200);self.send_header('Content-Type','application/json');self.send_header('Content-Length',str(len(raw)));self.end_headers();self.wfile.write(raw)
    def log_message(self,*a):pass

class Server(socketserver.ThreadingTCPServer):
    allow_reuse_address=True

class Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.srv=Server(('127.0.0.1',8091),Model)
        cls.thread=threading.Thread(target=cls.srv.serve_forever,daemon=True);cls.thread.start()
        cls.entry,cls.dispatcher,cls.pins=m.load_existing()
    @classmethod
    def tearDownClass(cls):cls.srv.shutdown();cls.srv.server_close();cls.thread.join()
    def test_01_all_four_languages(self):
        cases=[('GPOS, show me our team',('universe',False)),('GPOS, check our connections',('universe',True)),('Review PIT STOP',('pitstop',False)),('Help with NDT study',('ndt',False)),('Check our Fairies',('fairy',False))]
        for s,e in cases:
            with self.subTest(s=s):self.assertEqual(m.classify(s),e)
    def test_02_unknown(self):
        with self.assertRaisesRegex(m.Hold,'UNKNOWN_MISSION'):m.classify('Please check the printer')
    def test_03_protected_action(self):
        for s in ['GPOS install a new program','GPOS delete this','GPOS release app','NDT deploy','GPOS run shell commands']:
            with self.subTest(s=s),self.assertRaises(m.Hold):m.classify(s)
    def test_04_project_mixup(self):
        with self.assertRaisesRegex(m.Hold,'MORE_THAN_ONE'):m.classify('Review NDT and PIT STOP together')
    def test_05_wrong_froggy_scope(self):
        with self.assertRaisesRegex(m.Hold,'UNSUPPORTED_PROJECT'):m.classify('GPOS test Froggy')
    def test_06_garbage_and_size(self):
        for s in ['', ' ' * 20, 'x'*221, 'GPOS\nDELETE']:
            with self.subTest(s=repr(s)), self.assertRaises(m.Hold):m.classify(s)
    def test_07_requires_confirm(self):
        with self.assertRaisesRegex(m.Hold,'CONFIRMATION'):m.process('GPOS, check our connections',dispatcher=self.dispatcher,entry=self.entry,pins=self.pins,save=False)
    def test_08_preview_four_domains_real_source(self):
        for msg,key in [('GPOS, show me our team','universe'),('Review PIT STOP','pitstop'),('Help with NDT study','ndt'),('Check our Fairies','fairy')]:
            with self.subTest(key=key):
                r=m.process(msg,dispatcher=self.dispatcher,entry=self.entry,pins=self.pins,save=False)
                self.assertEqual(r['selected_mission'],key)
                self.assertEqual(r['local_qwen_calls'],1)
                self.assertEqual(r['method_executed'],False)
                self.assertEqual(r['native_chat_ingress'],False)
                self.assertEqual(r['permanent_learning_writes'],0)
    def test_09_execute_real_mario_antfarm(self):
        r=m.process('GPOS, check our connections',operator_confirmed=True,dispatcher=self.dispatcher,entry=self.entry,pins=self.pins,save=False)
        self.assertTrue(r['method_executed'])
        self.assertEqual(r['method_result']['verified_chain_files'],6)
        self.assertEqual(r['method_result']['antfarm_messages'],4)
    def test_10_mock_qwen_sees_real_owner_text(self):
        self.assertTrue(any('Review PIT STOP' in str(req) for req in Model.prompts))
    def test_11_source_pin_tamper_rejected(self):
        orig=m.BRIDGE
        with mock.patch.object(m,'BRIDGE',Path('/tmp/no-bridge')):
            with self.assertRaises(m.Hold):m.load_existing()
    def test_12_bad_source_ids_rejected(self):
        class Mismatch:
            def __getattr__(self,k):return getattr(Tests.dispatcher,k)
            def route(self,*a,**kw):
                result=dict(Tests.dispatcher.route(*a,**kw));result['source_ids']=['other'];return result
        with self.assertRaisesRegex(m.Hold,'SOURCE_ROUTE'):
            m.process('Review PIT STOP', dispatcher=Mismatch(),entry=self.entry,pins=self.pins,save=False)
    def test_13_forged_method_evidence_rejected(self):
        class Fake:
            def __getattr__(self,k):return getattr(Tests.dispatcher,k)
            def route(self,*a,**kw):
                result=dict(Tests.dispatcher.route(*a,**kw));result['method_result']={'verified_chain_files':1,'antfarm_messages':999};return result
        with self.assertRaisesRegex(m.Hold,'MARIO_METHOD_RECEIPT_INVALID'):
            m.process('GPOS, check our connections',operator_confirmed=True,dispatcher=Fake(),entry=self.entry,pins=self.pins,save=False)
    def test_14_unique_receipts_no_overwrite(self):
        with tempfile.TemporaryDirectory(dir=DESK) as tmp:
            with mock.patch.object(m,'RECEIPTS',Path(tmp)):
                a=m.save_receipt({'probe':1})
                b=m.save_receipt({'probe':2})
                self.assertNotEqual(a,b)
                self.assertEqual(json.loads(Path(a).read_text())['probe'],1)
    def test_15_symlink_receipt_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            link=Path(tmp)/'receipts'
            link.symlink_to(Path(tmp),target_is_directory=True)
            with mock.patch.object(m,'RECEIPTS',link):
                with self.assertRaisesRegex(m.Hold,'DIRECTORY_UNSAFE'):m.save_receipt({'probe':1})
    def test_16_windows_style_isolated_import_compatibility(self):
        # Same -I -c import mechanism as the Grandpa embedded-Python repair.
        argv=[sys.executable,'-I','-c','import sys,runpy;sys.path.insert(0,sys.argv[1]);sys.path.insert(0,sys.argv[2]);sys.argv=sys.argv[3:];runpy.run_path(sys.argv[0],run_name="__main__")',str(DESK),str(BRIDGE/'TOOL006_LOCAL_DISPOSABLE'),str(DESK/'gpos_tool006_local_owner_desk.py'),'--once','Review PIT STOP']
        run=subprocess.run(argv,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True,timeout=50)
        self.assertEqual(run.returncode,0,run.stdout+'\n'+run.stderr)
        self.assertIn('GPOS MISSION:   PITSTOP',run.stdout)
        self.assertIn('QWEN ADVICE',run.stdout)
    def test_17_human_readable_owner_output(self):
        r=m.process('Help with NDT study',dispatcher=self.dispatcher,entry=self.entry,pins=self.pins,save=False)
        from io import StringIO
        s=StringIO()
        with contextlib.redirect_stdout(s):m.show(r)
        t=s.getvalue()
        for key in ['GPOS MISSION','CURRENT SOURCES','CREW ROUTED','WORKER FIRED','QWEN ADVICE','PERMISSIONS','STATUS']:
            self.assertIn(key,t)
    def test_18_no_existing_source_mutation(self):
        self.assertEqual(hashlib.sha256((BRIDGE/'BASELINE_UNMODIFIED_TOOL006_FRONTDOOR.py').read_bytes()).hexdigest(),'972cefe3709c05282d8f8037922f201fd5f1a1297aec7da579d6422f2568319c')
        self.assertTrue((ROOT/'GPOS_ONE_TEAM_MARIO_JOIN05'/'gpos_tool006_mario_method_join05.py').is_file())

if __name__=='__main__':unittest.main(verbosity=2)
