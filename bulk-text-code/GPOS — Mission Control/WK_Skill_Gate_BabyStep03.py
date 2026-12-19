#!/usr/bin/env python3
"""GPOS WünderKinder Baby Step 03: read-only SKILL->SOURCE preflight.

This is an adapter for existing WünderKinder, NOT a replacement renderer,
TOOL006 trigger, autonomous agent, or substitute for the existing code-only runner.
It never edits old lessons or executes them. It refuses to mark a skill ready
unless every dependency exists and has an authenticated SHA-256.
"""
from __future__ import annotations
import argparse, hashlib, json, os
from pathlib import Path

SKILL_TO_MODULE = {
    "flower": "WunderKinder_Lesson_004.py",
    "breeze": "WunderKinder_Lesson_006_ArtSchool_02.py",
    "butterfly": "WunderKinder_Lesson_009_ArtSchool_Butterfly.py",
    "logo-cube": "WunderKinder_Lesson_020B_Three_Face_Cube.py",
}
ORIGINAL_PARENT = "WunderKinder_Lesson_001.py"

class SkillGateError(ValueError):
    pass


def check_skill(skill: str, source_root: Path, inventory: Path) -> dict:
    if skill not in SKILL_TO_MODULE:
        raise SkillGateError("HOLD: unknown skill; no automatic fallback or new drawing code")
    record = json.loads(inventory.read_text(encoding="utf-8"))
    indexed = {m["source"]: m for m in record.get("modules", [])}
    required = []
    visiting = set()
    def visit(name: str):
        if name in required:
            return
        if name in visiting:
            raise SkillGateError("HOLD: cycle detected in source dependencies")
        visiting.add(name)
        if name not in indexed and name != ORIGINAL_PARENT:
            raise SkillGateError("HOLD: dependency absent from recorded inventory: " + name)
        for p in indexed.get(name, {}).get("depends_on", []):
            visit(p)
        visiting.remove(name)
        required.append(name)
    visit(SKILL_TO_MODULE[skill])
    checks = []
    root = source_root.resolve()
    for name in required:
        # No arbitrary file lookup: only exact inventory-selected filenames.
        if Path(name).name != name:
            raise SkillGateError("HOLD: invalid file name in inventory")
        target = root / name
        item = indexed.get(name)
        expected = (item or {}).get("recorded_sha256_from_existing_receipt")
        if target.is_symlink():
            outcome = "HOLD_SYMLINK"
        elif not target.is_file():
            outcome = "HOLD_MISSING_SOURCE"
        elif not expected:
            outcome = "HOLD_NO_AUTHENTICATED_SHA"
        elif len(expected) != 64:
            outcome = "HOLD_INVALID_RECORDED_SHA"
        else:
            actual = hashlib.sha256(target.read_bytes()).hexdigest()
            outcome = "MATCH" if actual == expected else "HOLD_SHA_MISMATCH"
        checks.append({"source":name, "status":outcome,
                       "expected_sha256": expected, "file_exists":target.is_file()})
    ready = all(c["status"] == "MATCH" for c in checks)
    return {
        "step": "WK_BABY_STEP_03_SOURCE_GATE",
        "skill": skill,
        "current_status": "READY_FOR_EXISTING_CODE_ONLY_RUNNER" if ready else "HOLD_SOURCE_PREFLIGHT",
        "required_sources_in_dependency_order": required,
        "checks": checks,
        "blocked_by": [c["source"]+":"+c["status"] for c in checks if c["status"] != "MATCH"],
        "actual_engine_rendered": False,
        "light_preview_produced": False,
        "existing_code_only_runner_invoked": False,
        "tool006_trigger_installed": False,
        "next_when_ready": "Use existing qualified code-only runner; then existing Preview-First adapter; direct image display in chat",
    }


def main():
    p=argparse.ArgumentParser(description="WünderKinder existing-skill source gate")
    p.add_argument("skill", choices=sorted(SKILL_TO_MODULE))
    p.add_argument("--sources",type=Path,default=Path("/mnt/data"))
    p.add_argument("--inventory",type=Path,default=Path(__file__).with_name("WK_BabyStep01_Existing_Skill_Index.json"))
    a=p.parse_args()
    try:
        print(json.dumps(check_skill(a.skill,a.sources,a.inventory),indent=2))
    except (SkillGateError,OSError,ValueError,KeyError) as e:
        raise SystemExit(str(e))
if __name__ == "__main__":
    main()
