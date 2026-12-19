import hashlib, pathlib, sys
p = pathlib.Path('GPOS_TOOL006_OWNER_QUESTION_DISPOSABLE_FIX02_2026-11-27.py').resolve()
raw = p.read_bytes()
if hashlib.sha256(raw).hexdigest() != 'c4a6ed6e6540ab7e8ebdc1672350ab48d1ec4bd93ae7a54a7d7b26bf05ae411f':
    raise SystemExit('HOLD: FIX02 hash mismatch')
src = raw.decode('utf-8')
a = "        answer=choice['message']['content']"
b = '''        answer=choice['message']['content']
        c=json.loads(task)
        print('QWEN_TRACE='+json.dumps({'stage':'REVIEW' if 'first_references' in c else 'PROPOSER','finish':finish,'type':type(answer).__name__,'chars':len(answer) if isinstance(answer,str) else None,'content':answer[:1000] if isinstance(answer,str) else None,'mission':c['mission_id'],'context_sha256':c['context_sha256'],'admitted_refs':[[d['source_id'],h['line']] for d in c['sources'] for h in d['evidence_lines']],'reply_sha256':digest(raw)}),flush=True)'''
if src.count(a) != 1:
    raise SystemExit('HOLD: anchor mismatch')
sys.argv = [str(p),'--mission','universe','--approve-readonly','--no-receipt','--question','What proof is needed before GPOS says a specialist method fired?']
exec(compile(src.replace(a,b),str(p),'exec'),{'__name__':'__main__','__file__':str(p)})
