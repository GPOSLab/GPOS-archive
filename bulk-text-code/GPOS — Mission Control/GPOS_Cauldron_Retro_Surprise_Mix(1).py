"""One surprise experiment; no predetermined invention. Existing FIX03 client, no new dependencies."""
import json,hashlib,time,sys
from pathlib import Path
from types import ModuleType
sha=lambda b:hashlib.sha256(b).hexdigest()
FIX='GPOS_TOOL006_OWNER_QUESTION_DISPOSABLE_FIX03_2026-11-27.py'
PIN='fdde1948da1c4db42c61e29e958b3dd3b58adcbe8161aef501a78bbfa8ea3121'
MODEL='.\\Qwen3-4B-Q4_K_M.gguf'
PACK={'cards': [('Rock n Roll Racing', 'motion and competing feedback'), ('Pajama Sam', 'playful object exploration'), ('Sid and Al Incredible Toons', 'unexpected mechanism combinations'), ('random funny Flash games', 'absurd interactions; titles unrecovered'), ('Creatures', 'adaptation from outcomes'), ('Machinarium', 'environmental mechanical storytelling'), ('Delicious Colours', 'harmonious chromatic shadows'), ('Neverhood', 'material personality'), ('Lemmings', 'foresight'), ('Spectral Materials', 'lighting and colour response'), ('Cosmotris', 'sequence and spatial composition'), ('TMNT', 'movement and team roles'), ('Toy Story', 'perspective and prepared layers'), ('Freddi Fish', 'delicious colours and visual clues'), ('NES / arcade', 'economy and readable feedback'), ('Artificial Ink', 'line hierarchy'), ('Even More Contraptions / Incredible Machines', 'mechanical detail, causal chains, living objects'), ('Humongous Entertainment', 'rich expressive environments'), ('Artificial Pulse', 'independent animation layers'), ('Delicious Materials', 'material texture and detail'), ('Spot Goes to Hollywood', 'spatial presentation'), ('Comix Zone', 'expressive ink and panel transitions'), ('Goblins Quest', 'unexpected puzzle solutions'), ('Sonic 3D Blast', 'bounded streaming and reuse'), ('SimTunes', 'colour, pattern, sound')], 'emphasis': ['Rock n Roll Racing', 'Pajama Sam', 'Sid and Al Incredible Toons', 'random funny Flash games'], 'observations': {'eye_archive': '072383d7191379a5090d89c8358f9af25b80ebd6ab582aa034bb55f2b2fd9824', 'eye_source': '81d3a4f8d6dff71e8aaecc513acff046729a4bab379ff6cc2f36c129cd71e5f6', 'source_local_sha': 'ab6b2515ea21c8d82b69756a4514df339026170ba0254d0c8c76f432f48ef217', 'parent_script_sha': '05be88d12287de44783a80bf5dbf6757b5bc7cac76a39f299afc9d0e794f3f97', 'top_bounds': [[12, 4, 40, 8], [28, 4, 8, 8]], 'A_side': [[4, 6, 8, 8], [4, 20, 8, 8]], 'B_side': [[4, 6, 8, 8], [4, 10, 8, 8]], 'A_overlap': False, 'B_overlap': True, 'hole_refusal': 'Unexpected hole or additional contour'}, 'scope': 'candidate ideas, premeasured synthetic labeled binary masks, no raw RGB or live pixels on Qwen; game cards mix recovered concepts and new inspiration, not game code'}
PACK_PIN='6f67286a3db04f259c22edb977c15f5cdb8a84757a7df6503e24631a8647621b'
SYSTEM='Invent one unexpected but testable GPOS capability using this ingredient pool. Advisory only. JSON exactly idea,test,limit (each a short string, max 220 chars). No actions or claims of executed tests. Example: {"idea":"...","test":"...","limit":"..."}'
def prompt():
    if sha(json.dumps(PACK,sort_keys=True,separators=(',',':')).encode())!=PACK_PIN:raise ValueError('PACK_PIN')
    return ('All cards, in randomly drawn order: '+ '; '.join(n+': '+d for n,d in PACK['cards'])+'. Emphasize these four random cards: '+', '.join(PACK['emphasis'])+'. Mix with Qwen and Artificial Eye. Actual Eye sees labeled binary masks only; Qwen reads text only. Earlier Eye observation: two synthetic boxes share top-view bounds '+str(PACK['observations']['top_bounds'])+'; side-view bounds differ '+str(PACK['observations']['A_side'])+' vs '+str(PACK['observations']['B_side'])+', voxel overlap false vs true. Eye refused a mask with a hole. These are measured examples, not a required invention topic. No direct color, sound, raw-image input or game-code access. You may propose a new adapter, but identify it as missing. Surprise us: one useful or playful cross-domain capability, one tiny falsifiable test, one honest limitation. No fixed answer, no deployment.')
def unique(pairs):
    out={}
    for k,v in pairs:
        if k in out:raise ValueError('DUPLICATE_KEY')
        out[k]=v
    return out
def parse(r):
    if r.get('model_reported')!=MODEL or r.get('finish_reason')!='stop':raise ValueError('MODEL_OR_FINISH')
    x=json.loads(r['answer'],object_pairs_hook=unique)
    if type(x)!=dict or set(x)!={'idea','test','limit'}:raise ValueError('KEYS')
    for k,v in x.items():
        if type(v)!=str or not 1<=len(v.strip())<=220:raise ValueError('TEXT:'+k)
    return x
def load_client(folder):
    p=folder/FIX;b=p.read_bytes()
    if sha(b)!=PIN:raise ValueError('FIX03_PIN')
    m=ModuleType('_fix03');m.__file__=str(p);exec(compile(b,str(p),'exec'),m.__dict__);return m.local_qwen_complete_call
def run(client=None):
    r={'status':'INCOMPLETE_HOLD','authorization':False,'attempts':0,'completed':0,'final_invention':None,'pack_pin':PACK_PIN,'emphasis':PACK['emphasis'],'scope':PACK['scope'],'semantic_support':'NOT_TESTED'}
    try:
        task=prompt();r['prompt_sha256']=sha(task.encode());r['prompt_chars']=len(task)
        if client is None:r['status']='HOST_PREPARED_NO_MODEL';return r
        r['attempts']=1;t=time.monotonic();r['reply']=client(SYSTEM,task);r['seconds']=round(time.monotonic()-t,3)
        r['proposal']=parse(r['reply']);r['completed']=1;r['status']='UNVERIFIED_IDEA_ONLY';r['semantic_support']='PENDING_HUMAN_REVIEW'
    except Exception as e:r['error']=type(e).__name__+': '+str(e)
    return r
if __name__=='__main__':
    if sys.argv[1:] not in (['--host-readonly'],['--interpret-readonly']):print('HOLD: exact read-only mode required');sys.exit(2)
    folder=Path(__file__).resolve().parent
    try:r=run(load_client(folder) if sys.argv[1]=='--interpret-readonly' else None)
    except Exception as e:r={'status':'INCOMPLETE_HOLD','authorization':False,'attempts':0,'completed':0,'error':type(e).__name__+': '+str(e)}
    r['script_sha256']=sha(Path(__file__).read_bytes());out=folder/('GPOS_RetroMix_Field_'+str(time.time_ns())+'.json')
    with out.open('x',encoding='utf-8') as f:json.dump(r,f,indent=2)
    print('MIX='+json.dumps({k:r[k] for k in ('emphasis','seconds','proposal','error') if k in r}),flush=True)
    print('CAULDRON='+json.dumps({'status':r['status'],'attempts':r['attempts'],'completed':r['completed'],'receipt':out.name,'sha256':sha(out.read_bytes()),'authorization':False}),flush=True)
    sys.exit(0 if r['status'] in ('HOST_PREPARED_NO_MODEL','UNVERIFIED_IDEA_ONLY') else 1)
