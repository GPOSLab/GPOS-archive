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
    # RC4 must never silently skip all real-project tests when its input ZIP
    # is missing or substituted. SHA is pinned to the independent RC3 library
    # round-trip, not a user-supplied claim or an unverified filename.
    evidence = os.environ.get('GPOS_APK_BUILDER_RC3_EVIDENCE_ZIP', '')
    from hashlib import sha256
    expected='731882c795fdf529d2ffc1bf207a0c445b56fe1004e96e546c58bbe05af94fa5'
    if not evidence or not Path(evidence).is_file() or sha256(Path(evidence).read_bytes()).hexdigest() != expected:
        print('RC3_EVIDENCE_HOLD: exact pinned real six-file R&R evidence ZIP missing/altered',file=sys.stderr)
        return 2
    root=Path(__file__).resolve().parents[1]
    return subprocess.run([sys.executable,'-m','unittest','discover','-s','tests','-v'],cwd=root,check=False).returncode

if __name__=='__main__':sys.exit(main())
