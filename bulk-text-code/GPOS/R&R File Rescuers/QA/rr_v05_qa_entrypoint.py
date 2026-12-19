#!/usr/bin/env python3
"""R&R-only QA hook: original v0.5 Mission Brief BEFORE original artifact inspection.
NOT automatic ChatGPT cross-chat connection; no build, installation, CI or approval.
Cannot run without exact original learning Runtime, existing seven-expedition DB, inputs.
"""
import argparse,hashlib,importlib.util,json,shutil,sqlite3,sys,tempfile,zipfile
from pathlib import Path
from datetime import datetime,timezone
ENGINE_PIN='b269ec04c58cacd0e0a3077e3442d51af0ae00e23ed127feadf273a606a739ca'
DB_PIN='435276dc5a28f59d366bed41fd60281453d046ad90cbde95f0f49a8da04a1b8d'
PROJECT='R&R File Rescuers — NOT Universal APK Builder'
QUERY='R&R File Rescuers archived sacrificial APK integrity source revision modular handoff known good recovery, Android runtime versus scanner capability and Owner install gate'
class Stop(Exception): pass
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def execute(runtime_root,existing_lab_db,gh_artifact,apk,source,receipt,output_dir):
    """No side effects except new QA output directory on successful completion."""
    rtroot=Path(runtime_root).resolve(strict=True);db=Path(existing_lab_db).resolve(strict=True)
    engine=rtroot/'gpos_learning'/'engine.py'
    if sha(engine)!=ENGINE_PIN or sha(db)!=DB_PIN:raise Stop('ORIGINAL_V05_RUNTIME_OR_LAB_DB_PIN_HOLD')
    out=Path(output_dir)
    if out.exists() or out.is_symlink():raise Stop('OUTPUT_DESTINATION_ALREADY_EXISTS')
    spec=importlib.util.spec_from_file_location('existing_rr_qa_verifier',Path(__file__).parent/'rr_readonly_lkg_gate.py')
    if spec is None or spec.loader is None:raise Stop('EXISTING_RR_QA_SCRIPT_MISSING')
    ver=importlib.util.module_from_spec(spec);spec.loader.exec_module(ver)
    with tempfile.TemporaryDirectory(prefix='gpos-rr-v05-lab-') as t:
        copied=Path(t)/'gpos_learning.db';shutil.copy2(db,copied)
        sys.path.insert(0,str(rtroot))
        try:
            from gpos_learning.engine import LearningRuntime
            started=datetime.now(timezone.utc)
            brief=LearningRuntime(copied).mission_brief(QUERY,project_name='R&R File Rescuers')
        finally:
            sys.path.remove(str(rtroot))
        with sqlite3.connect(copied) as dbcopy:
            counts={table:dbcopy.execute('select count(*) from '+table).fetchone()[0] for table in ['observations','experiences','lessons','pattern_trials']}
            states={state:dbcopy.execute('select count(*) from lessons where owner_state=?',(state,)).fetchone()[0] for state in ('PENDING','APPROVED')}
            integrity=dbcopy.execute('pragma integrity_check').fetchone()[0]
        captured={'schema':'gpos.rr-original-v05-before-action/1','project':PROJECT,'phase':'BEFORE_NEW_WORK_STEP',
            'start_utc':started.isoformat(),'end_utc':datetime.now(timezone.utc).isoformat(),
            'runtime':'Original v0.5 LearningRuntime.mission_brief','runtime_engine_sha256':ENGINE_PIN,'imported_existing_lab_db_sha256':DB_PIN,
            'query':QUERY,'retrieved':[{'title':r['title'],'similarity':r['similarity'],'source_refs':r['source_refs'],'candidate_not_approved':True} for r in brief['similar_experiences']],
            'lesson_counts':states,'sqlite_counters':counts,'integrity_check':integrity,'approved_lessons_from_brief':len(brief['approved_lessons']),
            'auto_chat_connector_used':False,'legacy_grandpa_database_used':False,'build_or_install_permission':False}
        if integrity!='ok' or states!={'PENDING':7,'APPROVED':0} or counts.get('pattern_trials')!=0:raise Stop('LAB_STATE_NOT_TRUSTED')
        p=Path(t)/'read_only_before_action.json';p.write_text(json.dumps(captured,indent=2)+'\n')
        # Cannot inspect the real APK until the actual original learning call has completed.
        result=ver.verify(p,gh_artifact,apk,source,receipt)
    if sha(db)!=DB_PIN:raise Stop('ORIGINAL_LEARNING_DB_MODIFIED')
    data={'schema':'gpos.rr-existing-v05-in-qa-entrypoint/1','timestamp_utc':datetime.now(timezone.utc).isoformat(),
          'project':'R&R File Rescuers','phase':'ORIGINAL_V05_RETRIEVED_BEFORE_RR_QA','learning_advisory_only':True,
          'qa_outcome':result['outcome'],'automatic_cross_chat_trigger_proven':False,
          'no_build_install_ci_signing':True,'no_approved_learning_promotion':True}
    out.mkdir(parents=True)
    (out/'01_BEFORE_ACTION_ORIGINAL_V05_MISSION_BRIEF.json').write_text(json.dumps(captured,indent=2)+'\n')
    (out/'02_RR_READONLY_LKG_VERDICT.json').write_text(json.dumps(result,indent=2)+'\n')
    (out/'03_SHAUN_ROUTING_AND_AUTHORITY_HOLD.json').write_text(json.dumps(data,indent=2)+'\n')
    return data
if __name__=='__main__':
    p=argparse.ArgumentParser(description='Original v0.5 -> R&R Donkey QA. No build or install.')
    for name in ('runtime-root','existing-lab-db','gh-artifact','apk','source','receipt','output-dir'):
        p.add_argument('--'+name,required=(name!='receipt'))
    a=p.parse_args()
    try:
        print(json.dumps(execute(a.runtime_root,a.existing_lab_db,a.gh_artifact,a.apk,a.source,a.receipt,a.output_dir),indent=2))
    except (Stop,FileNotFoundError,ValueError,KeyError,zipfile.BadZipFile) as e:
        print('HOLD:',repr(e));sys.exit(2)
