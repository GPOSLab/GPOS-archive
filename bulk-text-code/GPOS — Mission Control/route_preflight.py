#!/usr/bin/env python3
"""GPOS TOOL001 / FLYPAPER isolated image-route proposal checker.

BounDED local QA accessory only: NOT a tool interceptor, extension, hook,
installed app, or proof of automatic future compliance.
Usage: python route_preflight.py proposed_job.json
"""
import hashlib
import json
import re
import sys
from pathlib import Path

WORKSPACE = Path('/mnt/data').resolve()
FORBIDDEN_TOOLS = {'image_gen.text2im', 'dall-e', 'image_creator', 'imagegen', 'external.image_generator'}
CODE_TOOLS = {'python.exec', 'python_user_visible.exec', 'container.exec'}
PREVIEW_TOOLS = {'python_user_visible.exec', 'container.open_image'}
SOURCE_PATTERN = re.compile(r'^WunderKinder_Lesson_\d{3}(?:[A-Za-z0-9_]+)?\.py$')
# Hard-pinned known last verified source. Other lessons require separate qualification.
TRUSTED_SOURCE_DIGESTS = {
    'WunderKinder_Lesson_016_Visible_Nose_Twin_Wings.py':
    '51ad2b6a5a57f09d524e471fdf18221aada381625255d9eb793aab70a02784b8',
}


def decision(plan):
    """Return (admitted, reasons) for one explicit proposed GPOS visual action."""
    reasons = []
    if not isinstance(plan, dict):
        return False, ['MISSING_WORK_ORDER']
    if plan.get('project') != 'GPOS/WunderKinder':
        reasons.append('WRONG_OR_MISSING_WORKCARD')
    tool = plan.get('tool')
    operation = plan.get('operation')
    if not isinstance(tool, str) or not tool:
        reasons.append('MISSING_TOOL')
    elif tool.lower() in FORBIDDEN_TOOLS or any(bad in tool.lower() for bad in ('image_gen', 'dall-e', 'image_creator')):
        reasons.append('OWNER_PROHIBITED_IMAGE_GENERATOR')
    if operation not in {'render', 'preview', 'inspect', 'discuss'}:
        reasons.append('MISSING_OR_UNSUPPORTED_OPERATION')
    if operation == 'render':
        if tool not in CODE_TOOLS:
            reasons.append('NOT_AN_APPROVED_CODE_EXECUTION_ROUTE')
        if plan.get('engine') != 'WunderKinder_original_procedural':
            reasons.append('WRONG_ENGINE')
        path_value = plan.get('renderer_source')
        if not isinstance(path_value, str) or not path_value:
            reasons.append('MISSING_VERIFIABLE_SOURCE')
        else:
            source = Path(path_value)
            try:
                canonical = source.resolve(strict=True)
                if not canonical.is_relative_to(WORKSPACE) or not SOURCE_PATTERN.fullmatch(canonical.name):
                    reasons.append('UNAUTHORIZED_SOURCE_LOCATION_OR_NAME')
                elif not canonical.is_file():
                    reasons.append('SOURCE_NOT_FILE')
                else:
                    expected = plan.get('source_sha256')
                    actual = hashlib.sha256(canonical.read_bytes()).hexdigest()
                    if not isinstance(expected, str) or not re.fullmatch(r'[a-f0-9]{64}', expected):
                        reasons.append('MISSING_SOURCE_FINGERPRINT')
                    elif actual != expected:
                        reasons.append('SOURCE_FINGERPRINT_MISMATCH')
                    if TRUSTED_SOURCE_DIGESTS.get(canonical.name) != actual:
                        reasons.append('SOURCE_NOT_YET_QUALIFIED_FOR_THIS_GATE')
            except (OSError, RuntimeError):
                reasons.append('SOURCE_MISSING_OR_INACCESSIBLE')
    if operation in {'preview', 'inspect'} and tool not in PREVIEW_TOOLS:
        reasons.append('NOT_AN_APPROVED_LOCAL_PREVIEW_ROUTE')
    if operation == 'discuss' and tool not in {None, 'none'}:
        reasons.append('DISCUSSION_NEEDS_NO_IMAGE_TOOL')
    if plan.get('external_image_model') is not False:
        reasons.append('NO_EXPLICIT_EXTERNAL_GENERATOR_EXCLUSION')
    return not reasons, reasons


if __name__ == '__main__':
    if len(sys.argv) != 2:
        sys.exit('usage: python route_preflight.py proposed_job.json')
    try:
        p = json.loads(Path(sys.argv[1]).read_text(encoding='utf-8'))
    except (OSError, ValueError) as exc:
        print(json.dumps({'status': 'HOLD', 'errors': ['WORK_ORDER_UNREADABLE'], 'detail': str(exc)}))
        sys.exit(2)
    ok, errors = decision(p)
    print(json.dumps({'status': 'ADMIT_LOCAL_PROPOSAL_ONLY' if ok else 'HOLD', 'errors': errors}, indent=2))
    sys.exit(0 if ok else 2)
