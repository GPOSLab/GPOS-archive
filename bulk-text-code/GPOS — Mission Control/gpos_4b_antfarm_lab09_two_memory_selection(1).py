#!/usr/bin/env python3
"""GPOS AI Core LAB09: read-only two-memory discrimination check.

Additive to the existing LAB08 memory-selection helper. Does not call Qwen,
change memory, update current GPOS authority, or install anything. The two
pinned observations have distinct mission/provenance claims; no promotion.
"""
from __future__ import annotations

import sqlite3
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from gpos_4b_antfarm_lab08_task_memory import terms

DB = ROOT.parent / 'GPOS_Learning_Runtime_v0.5' / 'data' / 'GPOS_AI_Core_LAB06_TEST.db'
PROJECT = 'GPOS AI Core'
PINNED = {
    1: {
        'mission_key': 'GPOS-AI-CORE-LAB06',
        'source': 'LAB06 receipt review',
        'kind': 'file',
        'source_ref': 'GPOS_LAB06_Character_Lenses_Receipt.json',
    },
    2: {
        'mission_key': 'GPOS-AI-CORE-LAB05-FIX02',
        'source': 'LAB05 FIX02 Owner CMD screenshot',
        'kind': 'screenshot',
        'source_ref': None,
    },
}
TASKS = [
    ('LAB06 character Barrel worker PIDs TOOL006 memory', 1),
    ('LAB05 FIX02 checksum authenticity Android build delivery installation QA wording', 2),
    ('vegetable soup potatoes cooking ingredients', None),
]


def select(rows, task):
    need = terms(task)
    ranking = []
    for row in rows:
        matched = sorted(need & terms(row['content_text']))
        if len(matched) >= 2:
            ranking.append((len(matched), row['id'], matched))
    ranking.sort(key=lambda x: (-x[0], x[1]))
    if len(ranking) >= 2 and ranking[0][0] == ranking[1][0]:
        raise ValueError('AMBIGUOUS_TIE_HOLD')
    return ranking[0] if ranking else None


def check(db_path=DB):
    if not db_path.is_file() or db_path.is_symlink():
        raise ValueError('TEST_DB_MISSING_OR_SYMLINK')
    uri = db_path.resolve().as_uri() + '?mode=ro'
    db = sqlite3.connect(uri, uri=True, timeout=5)
    try:
        db.execute('PRAGMA query_only=ON')
        data = db.execute(
            "SELECT id, mission_key, project_name, source, source_kind, "
            "source_refs, content_text FROM observations WHERE project_name=? ORDER BY id",
            (PROJECT,)).fetchall()
    finally:
        db.close()
    if len(data) != 2:
        raise ValueError('EXPECTED_EXACTLY_TWO_TEST_OBSERVATIONS_FOUND_' + str(len(data)))
    keys = ('id', 'mission_key', 'project_name', 'source', 'source_kind', 'source_refs', 'content_text')
    rows = [dict(zip(keys, row)) for row in data]
    for row in rows:
        spec = PINNED.get(row['id'])
        if not spec:
            raise ValueError('UNKNOWN_OBSERVATION_ID')
        if (row['mission_key'] != spec['mission_key'] or
                row['source'] != spec['source'] or
                row['source_kind'] != spec['kind'] or
                (spec['source_ref'] and spec['source_ref'] not in (row['source_refs'] or ''))):
            raise ValueError('UNEXPECTED_OBSERVATION_PROVENANCE_' + str(row['id']))
        if not isinstance(row['content_text'], str) or not row['content_text'].strip():
            raise ValueError('EMPTY_CONTENT_' + str(row['id']))
    results = []
    for task, expected in TASKS:
        found = select(rows, task)
        actual = found[1] if found else None
        if actual != expected:
            raise ValueError('WRONG_MEMORY_FOR_TASK_' + task + '_GOT_' + str(actual))
        results.append((expected, found[2] if found else []))
    return results


def main():
    try:
        results = check()
    except (ValueError, OSError, sqlite3.Error) as err:
        print('GPOS_LAB09_HOLD=' + str(err))
        return 2
    print('GPOS_LAB09_TWO_MEMORY_SELECTION=PASS')
    print('TASK_CHARACTER_SELECTED_OBSERVATION=' + str(results[0][0]))
    print('TASK_CHECKSUM_SELECTED_OBSERVATION=' + str(results[1][0]))
    print('UNRELATED_TASK=NO_MATCH')
    print('MEMORY_DB_WRITE=NONE')
    print('METHOD=KEYWORD_OVERLAP_NOT_SEMANTIC_SEARCH')
    print('SOURCE_AUTHENTICITY=NOT_INDEPENDENTLY_REVALIDATED')
    print('QWEN_CALLS=0')
    print('NATIVE_TOOL006=NOT_CONNECTED')
    print('DURABLE_LEARNING=NOT_PROVEN')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
