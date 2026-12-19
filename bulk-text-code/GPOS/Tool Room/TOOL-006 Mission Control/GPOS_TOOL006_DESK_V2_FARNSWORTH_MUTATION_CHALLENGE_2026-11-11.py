from pathlib import Path
import tempfile,subprocess,sys
original=Path('/mnt/data/gpos_desk_v2_build/onion_check_checker.py').read_text()
old='shutil.copy2(S/name,local/name)'
assert old in original
# Deliberately weaken command admission ONLY in a disposable scratch copy.
new=old+"""
# Mutant applied only to local QA copy, never to the actual candidate.
target=local/'gpos_tool006_frontdoor_owner_v2.py'
data=target.read_text()
assert '|wipe|reset|' in data
target.write_text(data.replace('|wipe|reset|','|reset|',1))"""
mutated=original.replace(old,new,1)
p=Path(tempfile.mkdtemp(prefix='farnsworth_mutant_'))/'onion_check_checker_mutant.py'
p.write_text(mutated)
r=subprocess.run([sys.executable,'-u',str(p)],capture_output=True,text=True,timeout=90)
print('MUTATED_CHECKER_EXIT',r.returncode)
print('CHECKER_FAILURE_LINES',*[x for x in r.stdout.splitlines() if x.startswith('FAIL ')],sep='\n')
assert r.returncode==1 and 'FAIL owner-intent 6' in r.stdout,(r.returncode,r.stdout[-1400:],r.stderr[-800:])
print('PASS: independent checker catches deliberate weakening of destructive-command admission')
