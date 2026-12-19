#!/usr/bin/env python3
"""Fail-closed gate: require original GPOS Source Ferry before integration QA."""
import os
from pathlib import Path
import subprocess
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from source_ferry_handoff import _original_ferry, HandoffError


def main():
    path = os.environ.get('GPOS_SOURCE_FERRY_ORIGINAL', '')
    if not path:
        print('SOURCE_FERRY_HOLD: GPOS_SOURCE_FERRY_ORIGINAL not set; no integration suite claimed',file=sys.stderr)
        return 2
    try:
        _original_ferry(Path(path))
    except (HandoffError, OSError) as exc:
        print('SOURCE_FERRY_HOLD: '+str(exc),file=sys.stderr)
        return 2
    root=Path(__file__).resolve().parents[1]
    return subprocess.run([sys.executable,'-m','unittest','discover','-s','tests','-v'],cwd=root,check=False).returncode

if __name__=='__main__':sys.exit(main())
