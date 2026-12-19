#!/usr/bin/env python3
"""GPOS Bakery artifact lifecycle guard, v1. Pure local validation, no installs.

Canonical Grandma rules from GPOS_GRANDMA_PHONE_FOLDER_HIERARCHY_CURRENT.md.
This helper enforces TEST-only publication for debug builds. Neither archive nor
release nor cleanup can be authorized by this helper. They require a separate
Owner-authorized authenticated, independently qualified workflow.
"""
from dataclasses import dataclass
from pathlib import Path
import hashlib
import re

POLICY_ID = 'GPOS_GRANDMA_APK_LIFECYCLE_2026-10-25_V1'
FOLDER_MAP = {
    'SOURCE': ('Projects', 'STANDALONE'),
    'TEST': ('APKs', 'TEST'),
    'RELEASED': ('APKs', 'RELEASED'),
    'ARCHIVE': ('APKs', 'ARCHIVE'),
}
PROJECT = re.compile(r'^[A-Za-z][A-Za-z0-9_-]{1,63}$')
HASH = re.compile(r'^[0-9a-f]{64}$')

class PolicyHold(Exception):
    pass


def validate_project(project: str):
    if not isinstance(project, str) or not PROJECT.fullmatch(project):
        raise PolicyHold('PROJECT_NAME_INVALID')
    return project


def folder(shared_root: Path, category: str, project: str) -> Path:
    validate_project(project)
    if category not in FOLDER_MAP:
        raise PolicyHold('UNKNOWN_ARTIFACT_CATEGORY')
    root = Path(shared_root)
    if not root.is_dir() or root.is_symlink() or root.name != 'GPOS':
        raise PolicyHold('CANONICAL_VISIBLE_GPOS_ROOT_UNAVAILABLE')
    dest = root
    for step in (*FOLDER_MAP[category], project):
        dest = dest / step
        if dest.is_symlink():
            raise PolicyHold('SYMLINKED_ARTIFACT_DESTINATION')
    return dest


def admit(build_type: str, target: str):
    """Fail closed: test work cannot promote itself to RELEASED or ARCHIVE."""
    if build_type not in ('debug', 'test', 'recovery', 'candidate'):
        raise PolicyHold('UNQUALIFIED_BUILD_CLASS')
    if target != 'TEST':
        raise PolicyHold('RELEASE_ARCHIVE_REQUIRE_SEPARATE_OWNER_AND_SPIKE_GATE')
    return 'TEST_ONLY_NOT_RELEASED'


def digest_file(path: Path) -> str:
    result = hashlib.sha256()
    with path.open('rb') as infile:
        for chunk in iter(lambda: infile.read(1 << 20), b''):
            result.update(chunk)
    return result.hexdigest()


def inspect_copy(source: Path, published: Path, expected_sha256: str):
    if not isinstance(expected_sha256, str) or not HASH.fullmatch(expected_sha256):
        raise PolicyHold('INVALID_SHA256_PIN')
    if source.is_symlink() or published.is_symlink():
        raise PolicyHold('SYMLINKED_APK_REFUSED')
    if not source.is_file() or not published.is_file():
        raise PolicyHold('APK_FILE_MISSING')
    if digest_file(source) != expected_sha256:
        raise PolicyHold('SOURCE_APK_HASH_MISMATCH')
    if digest_file(published) != expected_sha256:
        raise PolicyHold('PUBLISHED_APK_HASH_MISMATCH')
    return {'policy': POLICY_ID, 'category': 'TEST', 'sha256': expected_sha256,
            'destination': str(published), 'installed': False,
            'release_approved': False, 'archive_approved': False,
            'cleaned': False}


def gate_release_or_archive(action: str):
    """Never silently promote or delete artifacts; dedicated authenticated route only."""
    if action in ('RELEASE', 'ARCHIVE', 'DELETE', 'CLEAN', 'INSTALL'):
        raise PolicyHold('SEPARATE_AUTHENTICATED_OWNER_APPROVAL_REQUIRED')
    raise PolicyHold('UNKNOWN_ACTION')
