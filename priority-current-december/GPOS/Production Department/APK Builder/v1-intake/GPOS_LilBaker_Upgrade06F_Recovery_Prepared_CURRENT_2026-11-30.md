# Lil Baker — 06F read-only recovery prepared — CURRENT 2026-11-30
Owner GO after 06E bounded static closeout and KeyGen discussion. Scope read-only source/stock recovery; no production or test key access, creation, export, signing, install, migration or release. Parent GPOS_LilBaker_Upgrade06E_Static_Closeout_06F_GATE_CURRENT_2026-11-30.md retrieved, 06A–E preserved; 05E and standard NDK parked.
Reopened exact Library source gpos_keydrainer_termux_GPOSKEY1_FIX03_ADMITTED_LOCAL_ONLY.py and GposKeygenEncryptedSignerPort_PrivatePaths_FIX03_2026-10-28.java (known pins da4fb81610a4df684c460845fed39662c755d506db7c7c7ceebf089fe652ac30 and b4552c2372d61b599ee95086da3bb9563c665222c90d1f0619e70e0c76e19b24 from GPOS_KeyGen_FIX03_Protected_Source_Admission_2026-10-28.md). Read historical synthetic JDK 9/9 bridge record and TOOL005 device precedence record; S8 v2.3 observed update is not S9 installation evidence. Actual source restricts GPOSKEY1 new package to com.gpos.keymakerlab.* excluding protected IDs, requires two distinct offphone restored backups and Owner attestation for permanent enrollment, private staging and consent; parser uses old classic signer label and API28 v2. Main initializes vault even on inspect, so do not execute adapter for read-only inventory. General application signing route and modern verifier integration not proven. Preserve restrictions; later propose synthetic isolated bridge test separately approved, not bypassing custody with fabricated attestation. GPOS/DM agree proceed recovery only. Next Owner runs compact read-only inventory below (exact source fingerprints, known source names only, bounded roots, skips signing/vault/secret and caches, no key/backup content read or printed, reports default vault directory presence only, not custody). Syntax checked locally only; not a field run. Missing results scoped. S9 KeyGen app presence remains unknown, ask Owner to check launcher if needed. No autonomous role executions, new Bone or XP. Candidate: existing source guard and signer scope must be propagated rather than silently broadened.

```python
from pathlib import Path
import os,hashlib,shutil
H=Path.home()
pins={
'adapter':'da4fb81610a4df684c460845fed39662c755d506db7c7c7ceebf089fe652ac30',
'port':'b4552c2372d61b599ee95086da3bb9563c665222c90d1f0619e70e0c76e19b24',
'creator':'57ffe870900005d4e63dd65ab7571296b99f667298dcd6a655460c7afbc7a1dd',
'backup':'349d877be738aa8a7796a38317ae5884682d3fc8b07fd5cad2f7894685eb7edc',
'bcprov':'caaf68a5fdf4a8e039b7e2623aa8370038614b14fbcd20ab4835db2f1c7e823d',
'bcpkix':'c4cc7873eda3b123859fc8c6aaa4c0afbb25131e2f796dcfc51beadb54d84993',
'bcutil':'278f097ff10af9b8f0ae317750fcd831f9a0122f5f1be844d2fd9de972d05c94'}
found={k:0 for k in pins}; reverse={v:k for k,v in pins.items()}; errors=[]
roots=[H/'GPOS/LilBaker_KeyGen',H/'GPOS/LilBaker',H/'GPOS/KeyGen']
for root in roots:
    if not root.is_dir() or root.is_symlink(): continue
    for d,dirs,files in os.walk(root,followlinks=False,onerror=lambda e:errors.append(1)):
        dirs[:]=[n for n in dirs if not n.startswith('.') and not any(x in n.lower() for x in ('signer','vault','secret','packaging06esigned')) and n not in ('gradle-home','build')]
        for n in files:
            low=n.lower()
            if not ((low.endswith('.py') and 'keydrainer' in low) or (low.endswith('.java') and any(x in low for x in ('keycreator','donkeyencryptedbackup','gposkeygenencryp')) ) or (low.endswith('.jar') and low.startswith(('bcprov','bcpkix','bcutil')))): continue
            p=Path(d)/n
            try:
                if p.is_symlink() or not p.is_file(): continue
                with p.open('rb') as f: h=hashlib.file_digest(f,'sha256').hexdigest()
                if h in reverse: found[reverse[h]]+=1
            except OSError: errors.append(1)
print('=== 06F SOURCE STOCK ===')
for k,v in found.items(): print(k, 'MATCH '+str(v) if v else 'NOT LOCATED')
print('TOOLS:', ' '.join(n+('=Y' if shutil.which(n) else '=N') for n in ('java','javac','keytool','aapt2','apksigner','zipalign')))
print('DEFAULT VAULT DIR:', 'PRESENT' if (H/'.gpos-keydrainer').is_dir() else 'NOT LOCATED')
print('SCAN ERRORS:',len(errors))
print('GPOS_06F_CELLAR_DONE — NO KEY ACCESS')

```
