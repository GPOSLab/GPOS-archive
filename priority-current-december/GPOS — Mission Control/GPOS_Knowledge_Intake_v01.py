"""Bounded Marusya intake planner. No database, shell or network access in this module.
Accept only an operator-reviewed manifest and its exact source bytes; not an auth mechanism.
"""
import copy, datetime, hashlib, json, re
KEYS={'asset':('asset_id',),'source_record':('source_id',),'upgrade_event':('event_id',),'evidence_relation':('event_id','prior_event_id'),'latest_selected_checkpoint':('asset_id',)}
S='gpos_knowledge_lab.'
def ck(v,m):
    if not v: raise ValueError(m)
def sha(b): return hashlib.sha256(b).hexdigest()
def canon(v): return json.dumps(v,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode('utf-8')
def txt(v,n): return isinstance(v,str) and 0<len(v)<=n and v.strip()==v and not any(ord(c)<32 for c in v)
def shape(v,fields): ck(isinstance(v,dict) and set(v)==set(fields.split()),'HOLD_SHAPE')
def ordered(rows,t): return sorted(rows,key=lambda r:tuple(r[k] for k in KEYS[t]))
def plan(base,parcel,source_bytes):
    shape(parcel,'asset source event prior_event_id')
    a,s,e=(parcel[k] for k in ('asset','source','event'))
    shape(a,'asset_id name');shape(s,'source_id filename sha256 bytes_count');shape(e,'event_id asset_id sequence_no event_date evidence_scope release_gate finding limitations next_action source_id')
    ck(bool(re.fullmatch(r'[a-z][a-z0-9_-]{0,47}',a['asset_id'])) and txt(a['name'],120),'HOLD_ASSET')
    ck(bool(re.fullmatch(r'file_[0-9a-f]{32}',s['source_id'])) and bool(re.fullmatch(r'GPOS_[A-Za-z0-9_.-]{1,190}\.md',s['filename'])) and '..' not in s['filename'],'HOLD_SOURCE_ID')
    ck(isinstance(source_bytes,bytes) and 0<len(source_bytes)<=65536 and type(s['bytes_count']) is int and len(source_bytes)==s['bytes_count'] and sha(source_bytes)==s['sha256'],'HOLD_SOURCE_PIN')
    ck(bool(re.fullmatch(r'[A-Z0-9][A-Z0-9_-]{0,79}',e['event_id'])) and e['asset_id']==a['asset_id'] and e['source_id']==s['source_id'],'HOLD_EVENT_ID')
    ck(type(e['sequence_no']) is int and 1<=e['sequence_no']<=1000000,'HOLD_SEQUENCE')
    ck(datetime.date.fromisoformat(e['event_date']).isoformat()==e['event_date'],'HOLD_DATE')
    ck(e['evidence_scope'] in ('FIELD_FIXTURE_PASS','FIELD_SYNTHETIC_PASS','LOCAL_CANDIDATE','DECISION_ONLY') and e['release_gate']=='HOLD','HOLD_SCOPE_OR_RELEASE')
    ck(all(txt(e[k],2000) for k in ('finding','limitations','next_action')),'HOLD_TEXT')
    ck(set(base)==set(KEYS),'HOLD_BASE_SHAPE')
    t=copy.deepcopy(base)
    def add(table,row,key):
        matches=[x for x in t[table] if x[key]==row[key]]
        ck(not matches or matches==[row],'HOLD_ID_CONFLICT '+table)
        if not matches:t[table].append(copy.deepcopy(row))
    ck(not any(x['event_id']==e['event_id'] for x in base['upgrade_event']),'HOLD_ALREADY_IN_BASE')
    ck(not any(x['source_id']==s['source_id'] for x in base['source_record']),'HOLD_SOURCE_ALREADY_REGISTERED')
    past=sorted((x for x in base['upgrade_event'] if x['asset_id']==a['asset_id']),key=lambda x:x['sequence_no'])
    prior=past[-1] if past else None
    ck(e['sequence_no']==(prior['sequence_no']+1 if prior else 1) and parcel['prior_event_id']==(prior['event_id'] if prior else None),'HOLD_PREDECESSOR')
    ck(not prior or e['event_date']>=prior['event_date'],'HOLD_DATE_ORDER')
    add('asset',a,'asset_id');add('source_record',s,'source_id');add('upgrade_event',e,'event_id')
    if prior:t['evidence_relation'].append({'event_id':e['event_id'],'prior_event_id':prior['event_id'],'relation':'FOLLOWS'})
    latest={}
    for row in t['upgrade_event']:
        if row['asset_id'] not in latest or row['sequence_no']>latest[row['asset_id']]['sequence_no']:latest[row['asset_id']]=row
    names={x['asset_id']:x['name'] for x in t['asset']}
    t['latest_selected_checkpoint']=[dict(row,name=names[k]) for k,row in latest.items()]
    return {k:ordered(t[k],k) for k in KEYS}
def lit(v): return "convert_from(decode('"+canon(v).hex()+"','hex'),'UTF8')::jsonb"
def match(snap):
    return ' AND '.join(f"(SELECT coalesce(jsonb_agg(to_jsonb(x) ORDER BY {','.join(k)}),'[]'::jsonb) FROM {S}{t} x) = {lit(snap[t])}" for t,k in KEYS.items())
def sql(base,parcel,source_bytes):
    target=plan(base,parcel,source_bytes)
    changes=[]
    for t in ('asset','source_record','upgrade_event','evidence_relation'):
        for r in target[t]:
            if r not in base[t]:changes.append(f'INSERT INTO {S}{t} SELECT * FROM jsonb_populate_record(NULL::{S}{t},{lit(r)});')
    return target, f"""BEGIN;
LOCK TABLE {S}asset, {S}source_record, {S}upgrade_event, {S}evidence_relation IN SHARE ROW EXCLUSIVE MODE;
DO $intake$ BEGIN
IF {match(target)} THEN RAISE NOTICE 'EXACT_REPLAY';
ELSIF {match(base)} THEN
{chr(10).join(changes)}
IF NOT ({match(target)}) THEN RAISE EXCEPTION 'HOLD_POSTCONDITION'; END IF;
RAISE NOTICE 'COMMITTED_CANDIDATE';
ELSE RAISE EXCEPTION 'HOLD_CONFLICT_OR_BASE_DRIFT'; END IF;
END $intake$;
COMMIT;"""
