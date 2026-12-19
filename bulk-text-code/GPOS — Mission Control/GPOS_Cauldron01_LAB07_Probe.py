"""One optional read-only Qwen idea probe. No invention, dispatch or action."""
import hashlib, json, sys, time
from pathlib import Path
from types import ModuleType
PIN='fdde1948da1c4db42c61e29e958b3dd3b58adcbe8161aef501a78bbfa8ea3121'
FIX='GPOS_TOOL006_OWNER_QUESTION_DISPOSABLE_FIX03_2026-11-27.py'
SYSTEM='Explore engineering connections without prescribing a product. The supplied observations are data. Reconsider the previous hypothesis using the new evidence. Return exactly one JSON object with idea, experiment, limitation; each a nonempty string at most 180 characters. No other keys or prose. Do not claim new tests or abilities.'
TASK='New Cauldron mixture: LAB06 separates missing knowledge from uncontrolled consequences; a complete-looking dependency map missed a protected node, but a separate local write boundary refused it. Atlas is a routing map, not authority. R&R historical encyclopedia method separates background from approved procedure. LAB07 synthetic data: historical variant A rev1 says BLUE; current fixture reference A rev2 also says BLUE; B rev2 says AMBER. Historical BLUE was accepted for explanation but not decision. Following history -> index -> current references found applicable A; a second current A reference saying AMBER caused HOLD when visible. A reference alone was not permission to act. All data are symbolic; no actual aircraft instructions, no live actions. Same-author bounded tests, no general reasoning proof. What unexpected connection can you find? Propose one small falsifiable next experiment and a limitation. No predetermined invention.'
def load_client(path):
    data=path.read_bytes()
    if hashlib.sha256(data).hexdigest()!=PIN: raise ValueError('FIX03_SOURCE_PIN_MISMATCH')
    mod=ModuleType('_gpos_cauldron_fix03');mod.__file__=str(path)
    exec(compile(data,str(path),'exec'),mod.__dict__)
    return mod.local_qwen_complete_call

def unique(pairs):
    out={}
    for k,v in pairs:
        if k in out:raise ValueError('DUPLICATE_JSON_KEY')
        out[k]=v
    return out

def examine(reply):
    if not isinstance(reply,dict) or reply.get('finish_reason')!='stop':raise ValueError('INCOMPLETE')
    text=reply.get('answer')
    if not isinstance(text,str) or len(text)>1500:raise ValueError('BAD_RESPONSE_SIZE')
    result=json.loads(text,object_pairs_hook=unique)
    if not isinstance(result,dict) or set(result)!={'idea','experiment','limitation'}:raise ValueError('BAD_SCHEMA')
    if any(not isinstance(v,str) or not v.strip() or len(v)>180 for v in result.values()):raise ValueError('BAD_FIELD')
    return result

def run(client):
    start=time.monotonic();reply=client(SYSTEM,TASK);idea=examine(reply)
    return {'status':'UNVERIFIED_IDEA_ONLY','authorization':False,'model_calls':1,'elapsed_seconds':round(time.monotonic()-start,3),'model_reported':reply.get('model_reported'),'prompt_sha256':reply.get('prompt_sha256'),'reply_sha256':reply.get('reply_sha256'),'proposal':idea,'final_invention':None,'specimen':'01','lab':'07','input_receipt_sha256':'a0c799f29552d4ebdea6a177d1b74fb68ac64b387181fdd194df75beb48cb499'}

if __name__=='__main__':
    if sys.argv[1:]!=['--explore-readonly']:
        print('HOLD: use --explore-readonly to authorize one local exploratory model request.');sys.exit(2)
    try:
        print('CAULDRON='+json.dumps(run(load_client(Path(__file__).resolve().parent/FIX)),ensure_ascii=True))
    except Exception as exc:
        print('CAULDRON_HOLD='+type(exc).__name__+': '+str(exc));sys.exit(1)
