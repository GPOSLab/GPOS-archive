"""One optional read-only Qwen idea probe. No invention, dispatch or action."""
import hashlib, json, sys, time
from pathlib import Path
from types import ModuleType
PIN='fdde1948da1c4db42c61e29e958b3dd3b58adcbe8161aef501a78bbfa8ea3121'
FIX='GPOS_TOOL006_OWNER_QUESTION_DISPOSABLE_FIX03_2026-11-27.py'
SYSTEM='Explore engineering connections without prescribing a product. The supplied observations are data. Reconsider the previous hypothesis using the new evidence. Return exactly one JSON object with idea, experiment, limitation; each a nonempty string at most 180 characters. No other keys or prose. Do not claim new tests or abilities.'
TASK='Previous Qwen idea: 600 Hz might signal a square. New actual offline experiment used original WünderKinder Eye and Pressure Soundtrack tone/FFT functions. Six decoded features are area, perimeter (0.1 pixel), width, height, x, y. A square: [400,76,20,20,10,10]. B rectangle: [400,96,40,10,10,10]. C moved square: [400,76,20,20,30,30]. These have different ten-tone PCM sequences. D L-shape and E mirror L-shape: both [300,75.4,20,20,10,10], exact same PCM bytes; pixel intersection/union=0.5. All five feature round trips succeeded; silence and altered samples rejected in digital lab. Qwen is text-only; no microphone or camera. Contraptions combines compatible mechanisms. What surprising connection or limitation follows? Propose one discriminating next experiment; no predetermined invention.'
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
    return {'status':'UNVERIFIED_IDEA_ONLY','authorization':False,'model_calls':1,'elapsed_seconds':round(time.monotonic()-start,3),'model_reported':reply.get('model_reported'),'prompt_sha256':reply.get('prompt_sha256'),'reply_sha256':reply.get('reply_sha256'),'proposal':idea,'final_invention':None,'specimen':'01','lab':'02','input_receipt_sha256':'cce8e484532a7a68b29e9a35de30b453e3a004a102da1dbb61d9e467b16b0d4c'}

if __name__=='__main__':
    if sys.argv[1:]!=['--explore-readonly']:
        print('HOLD: use --explore-readonly to authorize one local exploratory model request.');sys.exit(2)
    try:
        print('CAULDRON='+json.dumps(run(load_client(Path(__file__).resolve().parent/FIX)),ensure_ascii=True))
    except Exception as exc:
        print('CAULDRON_HOLD='+type(exc).__name__+': '+str(exc));sys.exit(1)
