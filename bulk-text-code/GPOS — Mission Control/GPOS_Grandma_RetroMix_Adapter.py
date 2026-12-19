#!/usr/bin/env python3
"""One disposable S9 RetroMix run. Original renderer untouched; no remote execution."""
import hashlib, http.client, json, sys
from pathlib import Path

PIN='3c6c92bca60cfaa8a319e4d477e1cdc498c069158662b699e91ea7763d153267'
NAME='Qwen3-0.6B-Q4_K_M.gguf'
sha=lambda b:hashlib.sha256(b).hexdigest()

def unique(pairs):
    d={}
    for k,v in pairs:
        if k in d: raise ValueError('DUPLICATE_KEY')
        d[k]=v
    return d

def api(method,path,body=None):
    if path not in ('/v1/models','/v1/chat/completions'):
        raise ValueError('BAD_ENDPOINT')
    c=http.client.HTTPConnection('127.0.0.1',18080,timeout=90)
    try:
        c.request(method,path,body,{'Content-Type':'application/json'})
        r=c.getresponse(); raw=r.read(65537)
        if r.status!=200 or len(raw)>65536: raise ValueError('HTTP_HOLD')
        return json.loads(raw,object_pairs_hook=unique),raw
    finally: c.close()

def model_ok(name):
    return isinstance(name,str) and name.replace('\\','/').split('/')[-1]==NAME

def main():
    if len(sys.argv)!=2: raise ValueError('provide original RetroMix .py path')
    src=Path(sys.argv[1]).expanduser()
    if src.is_symlink() or not src.is_file(): raise ValueError('SOURCE_MISSING_OR_LINK')
    data=src.read_bytes()
    if sha(data)!=PIN: raise ValueError('ORIGINAL_RETROMIX_PIN_MISMATCH')
    print('ORIGINAL_RETROMIX_PIN_PASS',flush=True)
    models,_=api('GET','/v1/models')
    ids=[x['id'] for x in models['data'] if model_ok(x.get('id'))]
    if len(ids)!=1: raise ValueError('EXPECTED_GRANDMA_MODEL_NOT_FOUND')
    mid=ids[0]
    def call(system,task):
        payload={'model':mid,'messages':[{'role':'system','content':system+'\n/no_think'},{'role':'user','content':task+'\n/no_think'}],'temperature':0.0,'max_tokens':256,'stream':False,'response_format':{'type':'json_object'}}
        body=json.dumps(payload,ensure_ascii=False).encode()
        obj,raw=api('POST','/v1/chat/completions',body)
        ch=obj['choices'][0]
        if ch.get('finish_reason')!='stop' or obj.get('model')!=mid: raise ValueError('MODEL_OR_FINISH')
        ans=ch['message']['content']
        if not isinstance(ans,str) or not ans.strip(): raise ValueError('EMPTY_REPLY')
        return {'answer':ans,'model_reported':mid,'finish_reason':'stop','prompt_sha256':sha(body),'reply_sha256':sha(raw),'raw_http_response':raw.decode('utf-8')}
    # Execute only exact, pinned original teacher source, not model output.
    ns={'__name__':'_gpos_original_retromix','__file__':str(src.resolve())}
    exec(compile(data,str(src),'exec'),ns)
    ns['MODEL']=mid
    root=Path.home()/'GPOS/Qwen'
    if root.is_symlink() or not root.is_dir(): raise ValueError('QWEN_WORKSPACE_MISSING')
    receipt,out=ns['run'](root,'--interpret-readonly',call=call)
    print('GRANDMA_RETROMIX_STATUS='+receipt['status'])
    print('EVIDENCE='+str(out))
    return 0 if receipt['status']=='MODEL_RECIPE_RENDERED_REVIEW_PENDING' else 1

if __name__=='__main__':
    try: sys.exit(main())
    except Exception as e:
        print('GRANDMA_RETROMIX_HOLD='+str(e));sys.exit(1)
