#!/usr/bin/env python3
"""Read-only audit of two pinned synthetic CSVs in a new private PostgreSQL lab."""
import hashlib, json, os, pathlib, shutil, subprocess, tempfile
P=pathlib.Path
PINS={'original.csv':'7979558be0dbd740f83f9a2c8faef8fd8421f3a1c6cdfabb660a0814fd186b49','export.csv':'761a40d0e52f03c4254408671d3f8e045deb83dce5a9d07e90d6bb850f5d28a0'}
COLS='id,customer_name,email,amount,currency,status,notes'
USER='ds19_lab'; PORT='55439'
def require(ok,msg):
    if not ok: raise RuntimeError('HOLD: '+msg)
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
SQL='''WITH diffs AS (
 SELECT a.rn+1 AS rr, x.key AS col, x.value AS old, y.value AS new
 FROM original a JOIN exported b USING(rn)
 CROSS JOIN LATERAL jsonb_each_text(to_jsonb(a)-'rn') x
 JOIN LATERAL jsonb_each_text(to_jsonb(b)-'rn') y ON x.key=y.key
 WHERE x.value IS DISTINCT FROM y.value
), dup_a AS (
 SELECT rn+1 rr FROM (SELECT rn,row_number() OVER(PARTITION BY id ORDER BY rn) n FROM original WHERE id<>'') t WHERE n>1
), dup_b AS (
 SELECT rn+1 rr FROM (SELECT rn,row_number() OVER(PARTITION BY id ORDER BY rn) n FROM exported WHERE id<>'') t WHERE n>1
)
SELECT jsonb_build_object(
 'original_rows',(SELECT count(*) FROM original),
 'export_rows',(SELECT count(*) FROM exported),
 'unpaired_rows',(SELECT count(*) FROM original a FULL JOIN exported b USING(rn) WHERE a.rn IS NULL OR b.rn IS NULL),
 'duplicate_original',COALESCE((SELECT jsonb_agg(rr ORDER BY rr) FROM dup_a),'[]'::jsonb),
 'duplicate_export',COALESCE((SELECT jsonb_agg(rr ORDER BY rr) FROM dup_b),'[]'::jsonb),
 'missing_id_original',COALESCE((SELECT jsonb_agg(rn+1 ORDER BY rn) FROM original WHERE id=''),'[]'::jsonb),
 'missing_id_export',COALESCE((SELECT jsonb_agg(rn+1 ORDER BY rn) FROM exported WHERE id=''),'[]'::jsonb),
 'missing_amount_original',COALESCE((SELECT jsonb_agg(rn+1 ORDER BY rn) FROM original WHERE amount=''),'[]'::jsonb),
 'missing_amount_export',COALESCE((SELECT jsonb_agg(rn+1 ORDER BY rn) FROM exported WHERE amount=''),'[]'::jsonb),
 'changed_cells',(SELECT count(*) FROM diffs),
 'positions',COALESCE((SELECT jsonb_agg(rr::text||':'||col ORDER BY rr,col) FROM diffs),'[]'::jsonb),
 'protected_changes',(SELECT count(*) FROM diffs WHERE col NOT IN ('customer_name','notes')),
 'amount_changes',(SELECT count(*) FROM diffs WHERE col='amount'),
 'trim_operations',(SELECT count(*) FROM diffs WHERE old<>btrim(old)),
 'guard_operations',(SELECT count(*) FROM diffs WHERE col='notes' AND new=chr(39)||btrim(old)),
 'unexpected_transformations',(SELECT count(*) FROM diffs WHERE NOT ((col='customer_name' AND new=btrim(old)) OR (col='notes' AND new=chr(39)||btrim(old))))
);'''
EXPECTED={'original_rows':13,'export_rows':13,'unpaired_rows':0,'duplicate_original':[8],'duplicate_export':[8],'missing_id_original':[9],'missing_id_export':[9],'missing_amount_original':[9],'missing_amount_export':[9],'changed_cells':6,'positions':['2:customer_name','6:notes','12:customer_name','12:notes','13:notes','14:notes'],'protected_changes':0,'amount_changes':0,'trim_operations':3,'guard_operations':4,'unexpected_transformations':0}
def main():
    os.umask(0o077)
    incoming=P('/sdcard/Download/DS19_SQL_6c9ed81a')
    require(all((incoming/n).is_file() and sha(incoming/n)==h for n,h in PINS.items()),'incoming fingerprint')
    env={k:v for k,v in os.environ.items() if not k.startswith('PG')};env['LC_ALL']='C'
    tools={n:shutil.which(n) for n in ('initdb','pg_ctl','psql','postgres')}
    require(all(tools.values()),'existing PostgreSQL tools missing')
    root=P.home()/'GPOS/PostrigiSQL';require(root.is_dir() and not root.is_symlink(),'existing lab root')
    lab=P(tempfile.mkdtemp(prefix='ds19.',dir=root));sock=lab/'sock';sock.mkdir(mode=0o700)
    print('LAB='+str(lab),flush=True)
    rec={'result':'HOLD','pins':PINS,'scope':'synthetic FIX019 exact CSV comparison','engine_stopped':False}
    def save(): (lab/'receipt.json').write_text(json.dumps(rec,indent=2)+'\n')
    def run(label,args,sql=None,timeout=120,check=True):
        p=subprocess.run([str(a) for a in args],input=sql,text=True,capture_output=True,env=env,timeout=timeout)
        (lab/(label+'.log')).write_text(p.stdout+'\n'+p.stderr)
        if check: require(p.returncode==0,label+' failed; see log')
        return p
    data=lab/'data';attempted=False;save()
    try:
        version=run('version',[tools['postgres'],'--version']).stdout.strip();rec['version']=version
        require(version.startswith('postgres (PostgreSQL) 18.7'),'engine version drift')
        for n,h in PINS.items():
            shutil.copyfile(incoming/n,lab/n);require(sha(lab/n)==h,'private copy fingerprint')
        run('init',[tools['initdb'],'-D',data,'-U',USER,'--no-locale','-E','UTF8','--auth-local=trust','--auth-host=reject'])
        opts=f"-c listen_addresses='' -c unix_socket_directories={sock} -c unix_socket_permissions=0700 -c shared_buffers=32MB -c max_connections=8 -p {PORT}"
        attempted=True
        run('start',[tools['pg_ctl'],'-D',data,'-l',lab/'server.log','-o',opts,'-w','start'],timeout=60)
        base=[tools['psql'],'-X','-qAt','-v','ON_ERROR_STOP=1','-h',sock,'-p',PORT,'-U',USER,'-d','postgres']
        require(run('socket',base,"SELECT current_setting('listen_addresses')='';").stdout.strip()=='t','TCP listener')
        schema='rn bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,'+','.join(c+' text NOT NULL' for c in COLS.split(','))
        load=f'CREATE TABLE original ({schema}); CREATE TABLE exported ({schema});\n'
        for table,n in [('original','original.csv'),('exported','export.csv')]:
            path=str(lab/n).replace("'","''")
            load+=f"COPY {table} ({COLS}) FROM '{path}' WITH (FORMAT csv, HEADER MATCH, FORCE_NOT_NULL ({COLS}));\n"
        run('load',base,load)
        result=json.loads(run('audit',base,SQL).stdout);rec['audit']=result;save()
        print(json.dumps(result,sort_keys=True),flush=True)
        require(result==EXPECTED,'SQL result differs from FIX019 acceptance')
        # Deliberately damage only the disposable DB copy, then roll back.
        bad=json.loads(run('negative',base,"BEGIN; UPDATE exported SET amount=amount||'X' WHERE rn=1;\n"+SQL+'\nROLLBACK;').stdout)
        rec['negative']=bad
        require(bad['amount_changes']==1 and bad['protected_changes']==1 and bad['changed_cells']==7 and bad!=EXPECTED,'negative control missed')
        require(json.loads(run('rollback-check',base,SQL).stdout)==result,'rollback changed audit')
        require(all(sha(incoming/n)==h and sha(lab/n)==h for n,h in PINS.items()),'source/copy changed')
        rec['checks_passed']=True
    finally:
        if attempted:
            try:
                status=run('status-before-stop',[tools['pg_ctl'],'-D',data,'status'],check=False)
                if status.returncode==0: run('stop',[tools['pg_ctl'],'-D',data,'-m','fast','-w','stop'],timeout=60)
                rec['engine_stopped']=run('status-after-stop',[tools['pg_ctl'],'-D',data,'status'],check=False).returncode==3
            finally: save()
        else: save()
    require(rec.get('checks_passed') and rec['engine_stopped'],'audit or shutdown incomplete')
    rec['result']='PASS';save()
    print('NEGATIVE_CONTROL=PASS');print('SERVER_STOPPED=True');print('RECEIPT_SHA256='+sha(lab/'receipt.json'));print('GPOS_DS19_POSTRIGISQL_PASS')
if __name__=='__main__': main()
