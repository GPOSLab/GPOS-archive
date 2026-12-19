#!/usr/bin/env python3
"""GPOS Universal APK Builder RC7: optional, read-only *existing* v0.5 Mission Brief handoff.

Not a Learning Runtime, not an auto-ChatGPT trigger, not an approval channel.
Runs only on an explicit, already-authorized QA request. Requires pinned
original Runtime engine bytes and an independently-pinned existing evidence DB.
If either is missing or unrelated: HOLD, no invented lesson and no build GO.
The source DB is never opened for writing; the real original Runtime runs on
an isolated temporary copy, and no original project is altered.
"""
from __future__ import annotations
import argparse,hashlib,json,shutil,sys,tempfile
from pathlib import Path
from datetime import datetime,timezone
ENGINE_SHA='b269ec04c58cacd0e0a3077e3442d51af0ae00e23ed127feadf273a606a739ca'

def sha256(path):
    h=hashlib.sha256()
    with Path(path).open('rb') as f:
        for chunk in iter(lambda:f.read(1<<16),b''):
            h.update(chunk)
    return h.hexdigest()

def run(runtime_root,source_db,source_db_sha,project,query,required_points=(5,6)):
    started=datetime.now(timezone.utc).isoformat(timespec='microseconds')
    root=Path(runtime_root).resolve(strict=True)
    db=Path(source_db).resolve(strict=True)
    if not root.is_dir() or not db.is_file():raise ValueError('RUNTIME_OR_DB_MISSING')
    if sha256(root/'gpos_learning'/'engine.py')!=ENGINE_SHA:raise ValueError('RUNTIME_ENGINE_PIN_MISMATCH')
    actual=sha256(db)
    if actual!=source_db_sha.lower():raise ValueError('SOURCE_DB_PIN_MISMATCH')
    if not project.strip() or not query.strip():raise ValueError('PROJECT_QUERY_REQUIRED')
    if not set(required_points)<=set(range(1,8)):raise ValueError('BAD_REQUIRED_POINTS')
    sys.path.insert(0,str(root))
    try:
        from gpos_learning.engine import LearningRuntime
        with tempfile.TemporaryDirectory(prefix='gpos-real-v05-preflight-') as tmp:
            copy=Path(tmp)/'readback.db'
            shutil.copyfile(db,copy)
            runtime=LearningRuntime(copy)  # ORIGINAL v0.5, on a disposable COPY only
            brief=runtime.mission_brief(query,project_name=project)
            import sqlite3
            with sqlite3.connect(copy) as con:
                counters={k:con.execute('SELECT COUNT(*) FROM '+k).fetchone()[0] for k in ('observations','experiences','lessons','pattern_trials')}
                pending=con.execute("SELECT COUNT(*) FROM lessons WHERE owner_state='PENDING'").fetchone()[0]
                approvals=con.execute("SELECT COUNT(*) FROM lessons WHERE owner_state='APPROVED'").fetchone()[0]
            matches=[]
            for row in brief['similar_experiences']:
                matches.append({'title':row['title'],'similarity':row['similarity'],'source_refs':row['source_refs'],'candidate_not_approved':True})
            found={n for n in required_points if any('Point '+str(n)+':' in x['title'] and x['similarity'] >= 0.10 for x in matches[:4])}  # avoid false-positive low-ranked/broad query
            status='RETRIEVED_ADVISORY_ONLY' if found==set(required_points) else 'HOLD_RELEVANT_LESSON_NOT_RETRIEVED'
            if approvals!=0 or brief['approved_lessons']:
                # If a future database contains approved knowledge, do not promote or conceal it.
                status='HOLD_OWNER_AUTHORITY_REVIEW_REQUIRED'
    finally:
        sys.path.remove(str(root))
    if sha256(db)!=actual:raise AssertionError('SOURCE_DB_MUTATED')
    return {'schema':'gpos.apkbuilder.existing-v05-advisory/1','start_utc':started,'end_utc':datetime.now(timezone.utc).isoformat(timespec='microseconds'),
        'status':status,'project':project,'query':query,'runtime':'ORIGINAL_v0.5_LearningRuntime.mission_brief',
        'runtime_engine_sha256':ENGINE_SHA,'source_db_sha256':actual,'similar_experiences':matches,
        'required_points':list(required_points),'minimum_similarity':0.10,'top_rank_window':4,'retrieved_points':sorted(found),'approved_lessons':len(brief['approved_lessons']),
        'owner_approvals_recorded':approvals,'pending_lessons':pending,'counters':counters,
        'not_an_execution_or_build_approval':True,'automatic_chat_trigger_proven':False,'legacy_grandpa_database_used':False,
        'no_pattern_trial_staged':True}

def main(argv=None):
    p=argparse.ArgumentParser(description='Manual read-only adapter to actual GPOS Learning Runtime v0.5')
    p.add_argument('--runtime-root',required=True);p.add_argument('--source-db',required=True)
    p.add_argument('--source-db-sha256',required=True);p.add_argument('--project',required=True)
    p.add_argument('--query',required=True);p.add_argument('--required-points',default='5,6')
    p.add_argument('--output',required=True)
    a=p.parse_args(argv)
    try:
        pts=tuple(int(x) for x in a.required_points.split(','))
        out=run(a.runtime_root,a.source_db,a.source_db_sha256,a.project,a.query,pts)
        status_code=0 if out['status']=='RETRIEVED_ADVISORY_ONLY' else 2
    except (OSError,ValueError,ImportError,AssertionError) as e:
        out={'schema':'gpos.apkbuilder.existing-v05-advisory/1','status':'HOLD_RUNTIME_PREFLIGHT','error':str(e),'not_an_execution_or_build_approval':True,'automatic_chat_trigger_proven':False}
        status_code=2
    target=Path(a.output)
    if target.exists():raise SystemExit('Refuse overwrite existing evidence')
    target.parent.mkdir(parents=True,exist_ok=True)
    target.write_text(json.dumps(out,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
    print(json.dumps({'status':out['status'],'approved':out.get('approved_lessons'),'retrieved_points':out.get('retrieved_points')},ensure_ascii=False))
    return status_code
if __name__=='__main__':raise SystemExit(main())
