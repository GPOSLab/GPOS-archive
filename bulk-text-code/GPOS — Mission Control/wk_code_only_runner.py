#!/usr/bin/env python3
"""GPOS WünderKinder / TOOL001 + FLYPAPER: *executing* code-only path v0.1.

Purpose: A narrowly pinned actual render-execution boundary for WK016, not a
ChatGPT tool intercept, native cross-chat bridge, or hardened OS sandbox.
No image-model integrations are used. Original WK scripts are never edited.

Usage: python wk_code_only_runner.py --job authorized_wk016_replay.json
Only explicit, pinned legacy WK016 replay is admitted. Next lesson requires
separately reviewed source/permission; this wrapper cannot generate it.
"""
from __future__ import annotations

import argparse
import ast
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
INCIDENT = HERE.parent
ROOT = Path('/mnt/data').resolve()
sys.path.insert(0, str(INCIDENT))
from route_preflight import decision  # Existing tested GPOS TOOL001/FLYPAPER preflight

ENTRY = 'WunderKinder_Lesson_016_Visible_Nose_Twin_Wings.py'
EXPECTED_JOB = 'GPOS-WK016-VALIDATION-REPLAY'
EXPECTED_SEED = 20261116
# Exact dependencies in original WK016's established lineage; no open-ended scans.
MANIFEST = {
    'WunderKinder_Lesson_001.py': 'f694135596719da5940847ac0bad9b04b7152fb865a5e77fd09527d96817ac16',
    'WunderKinder_Lesson_002.py': '9fdf60bd8096e218c894ea4c1e988956e1073a2eeb54187ccd42a8819cbc8ce5',
    'WunderKinder_Lesson_004.py': '50993e39e981400ea69eddce3858edab93bbddc29d588c3f2127dc27f2237d66',
    'WunderKinder_Lesson_006_ArtSchool_02.py': '385abe6a0b2133b15d29c6e9abccc98c7b0ed16f004e30f818439d31f901e9b5',
    'WunderKinder_Lesson_009_ArtSchool_Butterfly.py': '469e09894a804b7ddc849c6ef4fd660001680acb8e0b54ff8f8d8386b59a8d1e',
    'WunderKinder_Lesson_010_Grandma_Glider_Sky.py': '07eafe3b38412c40faa464189a579e574bcf3e136c6beef978eef403584984bc',
    'WunderKinder_Lessons_011_to_014_Glider_Evolution.py': '6c28b7eb5eaea8c21d38dd9a93fedf8dcd60f7e2769203e48bf0b5d0df42244f',
    'WunderKinder_Lesson_015_Glider_Geometry_Repair.py': 'c538210df11d01271ba639602ef189c8f95954674867c8462011e4fb542ebcc8',
    ENTRY: '51ad2b6a5a57f09d524e471fdf18221aada381625255d9eb793aab70a02784b8',
    '20261102_232758.jpg': 'f488b2d4b249defe3f073320e48d2d0884a1ffc5df5ce22ea5fe964741af8f7f',
    'WK_Glider_Lesson_015_Repair/Lil_Dali_Lesson_015_Connected_Glider.png': '24b3b1dd4647f00cbe1e1ca71334b360df3843f4514adc015542758ee3cefea0',
}
EXPECTED_OUTPUT = {
    'Lil_Dali_Lesson_016_Twin_Wings_Visible_Orange_Nose.png': 'f336d652fb41580c7373621e1731968a014650041233c33d4b122cf700abe48d',
    'Lil_Dali_Lesson_016_Twin_Wings_Visible_Orange_Nose.svg': '324026ba5ffcd60f04ee90d7148837c62b3708b2cf9f2f4f71cba31e0ae59bca',
    'Lil_Dali_015_to_016_Comparison.png': '29858a1bd39f21d3b0d3525c0c9df4878a9a848754852348d83bbe4779bea21d',
}
RECEIPT_NAME = 'Lesson_016_Receipt.json'
BLOCKED_MODULES = {'openai','diffusers','transformers','requests','urllib','socket','http','subprocess'}


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


class Refused(Exception):
    def __init__(self, code: str):
        self.code = code
        super().__init__(code)


def verify_job(plan: object) -> None:
    admitted, reasons = decision(plan)
    if not admitted:
        raise Refused('TOOL001_FLYPAPER_HOLD:' + ','.join(reasons))
    if not isinstance(plan, dict) or plan.get('job_id') != EXPECTED_JOB:
        raise Refused('WRONG_JOB_ID')
    if plan.get('tool') != 'container.exec':
        raise Refused('WRONG_EXECUTOR_FOR_THIS_WRAPPER')
    if plan.get('seed') != EXPECTED_SEED or type(plan.get('seed')) is not int:
        raise Refused('SEED_NOT_APPROVED_FOR_REPLAY')
    if set(plan) != {'job_id','project','operation','engine','tool','renderer_source','source_sha256','external_image_model','seed'}:
        raise Refused('UNKNOWN_JOB_FIELDS')
    try:
        src = Path(plan['renderer_source']).resolve(strict=True)
    except (OSError, TypeError, ValueError):
        raise Refused('SOURCE_MISSING')
    if src != ROOT / ENTRY:
        raise Refused('SOURCE_NOT_EXACT_PINNED_ENTRYPOINT')


def verified_sources(expected: dict[str,str] | None = None) -> dict[str,bytes]:
    """Read and pin all dependencies BEFORE launch; refuse symlinks and changed bytes."""
    exp = MANIFEST if expected is None else expected
    content = {}
    for name, digest in exp.items():
        p = ROOT / name
        if p.is_symlink() or not p.is_file() or not p.resolve().is_relative_to(ROOT):
            raise Refused('UNSAFE_OR_MISSING_DEPENDENCY:' + name)
        data = p.read_bytes()
        if sha(data) != digest:
            raise Refused('DEPENDENCY_SHA256_MISMATCH:' + name)
        if name.endswith('.py'):
            try:
                tree = ast.parse(data, filename=name)
            except SyntaxError:
                raise Refused('UNPARSABLE_MODULE:' + name)
            for node in ast.walk(tree):
                modules = []
                if isinstance(node, ast.Import):
                    modules = [alias.name.split('.')[0] for alias in node.names]
                elif isinstance(node, ast.ImportFrom) and node.module:
                    modules = [node.module.split('.')[0]]
                if BLOCKED_MODULES.intersection(modules):
                    raise Refused('BANNED_IMAGE_OR_NETWORK_CAPABILITY_IMPORT:' + name)
        content[name] = data
    return content


def copy_staged_sources(stage: Path, source_bytes: dict[str,bytes]):
    for name,data in source_bytes.items():
        path = stage / name
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open('xb') as f:
            f.write(data)
        if sha(path.read_bytes()) != MANIFEST[name]:
            raise Refused('STAGING_INTEGRITY_FAILURE:' + name)


def execute(plan: dict, publish: Path | None = None) -> dict:
    # The *same* work order is checked at the point of executable launch.
    verify_job(plan)
    copied = verified_sources()
    actual_published = HERE / 'verified_replay' if publish is None else publish
    # Caller cannot change destination through work order; publishing remains local.
    if actual_published.exists():
        raise Refused('OUTPUT_ALREADY_EXISTS_NO_OVERWRITE')
    if not actual_published.resolve().is_relative_to(HERE):
        raise Refused('OUTPUT_OUTSIDE_LOCAL_RUNNER')
    # Verified sources and photo never modified: stage is a disposable exact copy.
    with tempfile.TemporaryDirectory(prefix='wk_original_only_') as t:
        stage = Path(t)
        copy_staged_sources(stage, copied)
        output = stage / 'results'
        output.mkdir()
        # Isolated interpreter flags; ONLY pinned WK016 entrypoint with pinned args.
        # Explicit sys.path insertion is needed for original WK local module imports.
        bootstrap = (
            'import runpy,sys; '
            'sys.path.insert(0,sys.argv[1]); '
            'sys.argv=[sys.argv[2],"--seed",sys.argv[3],"--out",sys.argv[4]]; '
            'runpy.run_path(sys.argv[0],run_name="__main__")'
        )
        command = [sys.executable,'-I','-B','-c',bootstrap,
                   str(stage),str(stage/ENTRY),str(EXPECTED_SEED),str(output)]
        env = {k:v for k,v in os.environ.items() if k not in (
            'PYTHONPATH','PYTHONHOME','PYTHONSTARTUP','PYTHONINSPECT','PYTHONWARNINGS')}
        env['PYTHONDONTWRITEBYTECODE'] = '1'
        try:
            process = subprocess.run(command,cwd=stage,env=env,capture_output=True,text=True,timeout=120,check=False)
        except subprocess.TimeoutExpired:
            raise Refused('WK_RENDER_TIMEOUT')
        if process.returncode != 0:
            raise Refused('WK_RENDER_FAILED_RC_'+str(process.returncode)+'_'+process.stderr[-800:])
        actual = {}
        for name, expected_hash in EXPECTED_OUTPUT.items():
            p = output/name
            if not p.is_file():
                raise Refused('RENDER_MISSING_OUTPUT:'+name)
            actual[name]=sha(p.read_bytes())
            if actual[name] != expected_hash:
                raise Refused('OUTPUT_DIFFERS_FROM_WK016_LKG:'+name)
        receipt = json.loads((output/RECEIPT_NAME).read_text(encoding='utf8'))
        if receipt.get('passed') != receipt.get('total') or receipt.get('total') != 19:
            raise Refused('BUILTIN_LESSON_TESTS_FAILED')
        # Cross-check working source still matches at the end.
        verified_sources()
        internal_receipt = {
            'work_order':plan['job_id'],
            'executed_at_utc':datetime.now(timezone.utc).isoformat(),
            'result':'REAL_CODE_ONLY_REPLAY_VERIFIED',
            'renderer': 'Original WünderKinder Python WK016 only',
            'allowed_producer': 'Pinned procedural Python geometry',
            'external_image_generator_called_by_runner':False,
            'external_image_generator_available_as_runner_api':False,
            'scope':'Source and output replay, NOT ChatGPT tool-selection interception or hardened network sandbox',
            'source_sha256':MANIFEST,
            'outputs_sha256':actual,
            'builtin_passed':receipt['passed'],
            'builtin_total':receipt['total'],
            'stdout_tail':process.stdout[-1200:],
        }
        # Refuse publishing an unverified or partial result; copy only after PASS.
        actual_published.mkdir(parents=True,exist_ok=False)
        try:
            for name in EXPECTED_OUTPUT:
                shutil.copyfile(output/name,actual_published/name)
            shutil.copyfile(output/RECEIPT_NAME,actual_published/RECEIPT_NAME)
            (actual_published/'code_only_runner_receipt.json').write_text(
                json.dumps(internal_receipt,indent=2,ensure_ascii=False)+'\n',encoding='utf8')
        except Exception:
            shutil.rmtree(actual_published,ignore_errors=True)
            raise
    return internal_receipt


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--job',type=Path,required=True)
    opts=p.parse_args()
    try:
        plan=json.loads(opts.job.read_text(encoding='utf8'))
        data=execute(plan)
        print(json.dumps({'status':data['result'],'tests':str(data['builtin_passed'])+'/'+str(data['builtin_total']),
                          'output_dir':str(HERE/'verified_replay')},indent=2))
    except (Refused, OSError, ValueError) as error:
        print(json.dumps({'status':'HOLD','reason':str(error)},indent=2))
        sys.exit(2)

if __name__=='__main__':
    main()
