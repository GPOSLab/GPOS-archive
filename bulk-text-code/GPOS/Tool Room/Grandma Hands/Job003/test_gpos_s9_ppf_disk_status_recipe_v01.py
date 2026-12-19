#!/usr/bin/env python3
"""Bounded source-only QA of one fixed read-only recipe for original PPF v0.1.
No S9 execution, cloud calls, Core patch, actor ingress, or installer.
"""
import hashlib
import json
import pathlib
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent
ORIGINAL = ROOT/'originals'/'ppf.py'
RECIPE = ROOT/'gpos_s9_ppf_disk_status_recipe_v01.json'
ORIGINAL_SHA = 'e9a97912598cd8727cc0f9e6153856f4c564502aebdef04d0b5fb0dff333791b'
EXPECTED = {'schema':1,'name':'GPOS S9 PPF Disk Status / read-only candidate / no live admission',
            'actions':{'inspect':{'command':['df','-k','.'],'working_dir':'.','timeout_seconds':10,'artifacts':[]}}}

class CandidateQA(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.original = ORIGINAL.read_bytes()
        cls.recipe = RECIPE.read_bytes()

    def test_01_original_source_pinned(self):
        self.assertEqual(hashlib.sha256(self.original).hexdigest(), ORIGINAL_SHA)
        self.assertEqual(len(self.original),3780)

    def test_02_recipe_exact(self):
        self.assertEqual(json.loads(self.recipe),EXPECTED)

    def test_03_recipe_no_shell(self):
        self.assertIsInstance(EXPECTED['actions']['inspect']['command'],list)
        self.assertEqual(EXPECTED['actions']['inspect']['command'],['df','-k','.'])
        self.assertNotIn('sh',EXPECTED['actions']['inspect']['command'])

    def test_04_no_other_action(self):
        self.assertEqual(list(EXPECTED['actions']),['inspect'])

    def test_05_readonly_scope(self):
        self.assertEqual(EXPECTED['actions']['inspect']['artifacts'],[])
        self.assertEqual(EXPECTED['actions']['inspect']['working_dir'],'.')
        self.assertLessEqual(EXPECTED['actions']['inspect']['timeout_seconds'],10)

    def test_06_original_ppf_is_shell_false(self):
        self.assertIn(b'shell=False',self.original)

    def test_07_actual_ppf_subprocess(self):
        with tempfile.TemporaryDirectory(prefix='gpos-ppf-disk-readonly-') as td:
            path=pathlib.Path(td)
            (path/'recipe.json').write_bytes(self.recipe)
            cmd=[sys.executable,str(ORIGINAL),'--project',str(path),'--action','inspect','--manifest','recipe.json','--receipt','receipt.json']
            p=subprocess.run(cmd,stdout=subprocess.PIPE,stderr=subprocess.PIPE,timeout=15,text=True)
            self.assertEqual(p.returncode,0,p.stderr)
            self.assertIn('PPF_EXIT 0',p.stdout)
            obj=json.loads((path/'receipt.json').read_text())
            self.assertEqual(obj['ppf_version'],'0.1.0')
            self.assertEqual(obj['action'],'inspect')
            self.assertEqual(obj['exit_code'],0)
            self.assertEqual(obj['artifacts'],[])
            self.assertRegex(obj['stdout_tail'],r'(1K-blocks|1024-blocks)')
            self.assertEqual(obj['stderr_tail'],'')
            self.assertFalse(any(path.iterdir() and a.name.endswith('.apk') for a in path.iterdir()))

    def test_08_no_broad_actions(self):
        self.assertTrue(set(EXPECTED['actions']).isdisjoint({'build','test','package'}))

    def test_09_reject_unknown_action(self):
        with tempfile.TemporaryDirectory(prefix='gpos-ppf-unknown-') as td:
            path=pathlib.Path(td)
            (path/'recipe.json').write_bytes(self.recipe)
            p=subprocess.run([sys.executable,str(ORIGINAL),'--project',str(path),'--action','build','--manifest','recipe.json','--receipt','receipt.json'],capture_output=True,text=True,timeout=15)
            self.assertNotEqual(p.returncode,0)
            self.assertFalse((path/'receipt.json').exists())

    def test_10_recipe_tamper_is_detectable(self):
        self.assertNotEqual(hashlib.sha256(self.recipe+b'\n').hexdigest(),hashlib.sha256(self.recipe).hexdigest())

if __name__=='__main__':
    unittest.main(verbosity=2)
