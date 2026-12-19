import hashlib, pathlib, sys
p = pathlib.Path('GPOS_TOOL006_OWNER_QUESTION_DISPOSABLE_FIX02_2026-11-27.py').resolve()
raw = p.read_bytes()
if hashlib.sha256(raw).hexdigest() != 'c4a6ed6e6540ab7e8ebdc1672350ab48d1ec4bd93ae7a54a7d7b26bf05ae411f':
    raise SystemExit('HOLD: FIX02 hash mismatch')
src = raw.decode('utf-8')
anchor = "        answer=choice['message']['content']"
probe = '''        msg=choice['message']
        content=msg.get('content')
        def textlen(v): return len(v) if isinstance(v,str) else None
        print('QWEN_DIAG='+json.dumps({'finish_reason':finish,'message_keys':sorted(msg),'content_type':type(content).__name__,'content_chars':textlen(content),'nonblank_chars':textlen(content.strip()) if isinstance(content,str) else None,'reasoning_chars':textlen(msg.get('reasoning_content')),'alternate_reasoning_chars':textlen(msg.get('reasoning')),'usage':{k:obj.get('usage',{}).get(k) for k in ('prompt_tokens','completion_tokens','total_tokens')}}),flush=True)
        raise Hold('DIAGNOSTIC_CAPTURE_COMPLETE_NO_RESULT_ACCEPTED')'''
if src.count(anchor) != 1:
    raise SystemExit('HOLD: diagnostic anchor mismatch')
sys.argv = [str(p),'--mission','universe','--approve-readonly','--no-receipt','--question','What proof is needed before GPOS says a specialist method fired?']
exec(compile(src.replace(anchor,probe),str(p),'exec'),{'__name__':'__main__','__file__':str(p)})
