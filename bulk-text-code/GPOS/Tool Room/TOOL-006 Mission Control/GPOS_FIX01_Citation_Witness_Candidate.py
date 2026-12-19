"""Additive FIX01 citation witness candidate. No dispatch, IO, model call or authorization.
Caller must supply trusted FIX01 selected_documents from the existing pinned Librarian.
The model may select exact admitted source references only. Rendering is deterministic.
PASS means citation identity/integrity ONLY, never entailment, currentness or job acceptance.
"""
import hashlib
import json

class Hold(ValueError):
    pass

def sha(value):
    return hashlib.sha256(value.encode('utf-8')).hexdigest()

def binding(mission_id, question, docs):
    return sha(json.dumps({'mission_id': mission_id, 'question': question, 'selected_documents': docs}, sort_keys=True, ensure_ascii=False, separators=(',', ':')))

def verify(mission_id, question, docs, returned):
    if not isinstance(docs, list) or not 1 <= len(docs) <= 3:
        raise Hold('SOURCE_COUNT')
    admitted = {}
    budget = 0
    for d in docs:
        sid = d['source_id']
        if not isinstance(sid, str) or not d.get('verified_snapshot_not_live_current') is True:
            raise Hold('SOURCE_SCOPE')
        lines = d['evidence_lines']
        if not isinstance(lines, list) or not 1 <= len(lines) <= 2:
            raise Hold('LINE_COUNT')
        for e in lines:
            n, q = e['line'], e['quote']
            if type(n) is not int or n < 1 or not isinstance(q, str) or not 1 <= len(q) <= 900 or '\n' in q or '\r' in q or e.get('complete_source_line') is not True:
                raise Hold('LINE_FORMAT')
            h = sha(q)
            if h != e['normalized_quote_sha256']:
                raise Hold('LINE_DIGEST')
            k = (sid, n)
            if k in admitted:
                raise Hold('DUPLICATE_ADMITTED_LINE')
            budget += len(q)
            admitted[k] = {'source_id':sid, 'file':d['file'], 'source_sha256':d['sha256'], 'line':n, 'quote':q, 'quote_sha256':h}
    if budget > 2000:
        raise Hold('SOURCE_BUDGET')
    pin = binding(mission_id, question, docs)
    if not isinstance(returned, dict) or set(returned) != {'mission_id','context_sha256','references'}:
        raise Hold('RETURN_SCHEMA')
    if returned['mission_id'] != mission_id or returned['context_sha256'] != pin:
        raise Hold('WRONG_CONTEXT')
    refs = returned['references']
    if not isinstance(refs, list) or not 1 <= len(refs) <= 4:
        raise Hold('REFERENCE_COUNT')
    seen = set(); rendered = []
    for r in refs:
        if not isinstance(r, dict) or set(r) != {'source_id','line'} or not isinstance(r['source_id'],str) or type(r['line']) is not int:
            raise Hold('REFERENCE_SCHEMA')
        k = (r['source_id'],r['line'])
        if k in seen:
            raise Hold('DUPLICATE_REFERENCE')
        if k not in admitted:
            raise Hold('NOT_ADMITTED_REFERENCE')
        seen.add(k); rendered.append(admitted[k])
    return {'mission_id':mission_id, 'context_sha256':pin, 'citation_integrity':'PASS_EXACT_ADMITTED_LINES_ONLY', 'evidence':rendered, 'semantic_support':'NOT_VERIFIED', 'source_currentness':'PINNED_SNAPSHOT_NOT_LIVE', 'final_decision':'HOLD_UNPROVEN_ACTION', 'authorization':False}
