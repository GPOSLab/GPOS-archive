#!/usr/bin/env python3
# GPOS — CDU Android FirstBun TEST OVEn, 2026-11-03.
# Single-file, offline, no-ZIP skin + existing Lil Baker native build.
# QA02: preserve Owner-approved GPOS Media Player — CDU Edition identity in heading and launcher label.
# Test branch only: com.gpos.mediaplayer.firstbun / versionCode 1.
# NEVER modifies the phone's protected source, keystores, installed apps or original code16 player.
# NO release/keygen signer used. Existing isolated builder generates TEST signing identity.
import base64, zlib, subprocess, datetime
#!/usr/bin/env python3
"""Isolated, fail-closed CDU skin transplant for the original Android GPOS Media Player.
Does NOT build/install/sign, does not run the original Termux builder and does NOT modify source.
Input: original private project containing AndroidManifest.xml, res/layout/activity_main.xml and Java playback classes.
Output: a sibling copied candidate. No symlinks admitted. Exact package/version/required IDs checked.
"""
from pathlib import Path
import sys, re, shutil, hashlib, json, os, tempfile, xml.etree.ElementTree as ET
A='{http://schemas.android.com/apk/res/android}'
IDS=['prev_button','play_button','pause_button','stop_button','next_button','eq_panel_button',
     'shuffle_button','repeat_button','boost_button','seek_bar','volume_bar','eq_panel']
TEXT_IDS=['status_text','track_text','elapsed_text','duration_text','volume_value_text',
          'eq_status','eq_enable_button','eq_preset_button','eq_flat_button']
SKIP_DIRS={'build','.gradle','.git','out','tmp','cache','bin'}

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()

def check_root(root):
    if not root.is_dir() or root.is_symlink(): raise RuntimeError('INVALID SOURCE ROOT')
    mf=root/'AndroidManifest.xml'; layout=root/'res/layout/activity_main.xml'; js=root/'src/com/gpos/mediaplayer'
    if any(not f.is_file() or f.is_symlink() for f in [mf,layout,js/'MainActivity.java',js/'PlaybackController.java']):
        raise RuntimeError('HOLD: exact original manifest/layout/Java evidence missing')
    rootel=ET.parse(mf).getroot()
    if rootel.attrib.get('package')!='com.gpos.mediaplayer.firstbun' or rootel.attrib.get(A+'versionCode')!='1':
        raise RuntimeError('HOLD: wrong package/version — do not substitute another player')
    xml=ET.parse(layout).getroot()
    ids={e.attrib.get(A+'id','').split('/')[-1] for e in xml.iter()}
    missing=sorted(set(IDS)-ids)
    if missing: raise RuntimeError('HOLD: original UI contract mismatch: '+', '.join(missing))
    return mf,layout

def mutate_layout(s):
    # Apply to existing tags only. No structural moves, no changed view IDs/event wiring.
    def attr(body, key, val):
        pat=r'\\b'+re.escape('android:'+key)+r'="[^"]*"'
        # regex uses single slash boundary in raw string; avoid a global replace of unrelated values.
        pat=r'(?<![\w:])'+re.escape('android:'+key)+r'="[^"]*"'
        rep='android:'+key+'="'+val+'"'
        if re.search(pat,body): return re.sub(pat,lambda _:rep,body,count=1)
        # append before closing bracket
        return body.rstrip()+(' ' if body.rstrip() else '')+rep
    def edit(m):
        whole=m.group(0)
        if whole.startswith('</') or whole.startswith('<?') or whole.startswith('<!--'): return whole
        match=re.match(r'<([\w.:-]+)([\s\S]*?)(/?)>$',whole)
        if not match: return whole
        tag,body,ending=match.groups()
        if tag not in ('TextView','Button','SeekBar','com.gpos.mediaplayer.VerticalSeekBar'):
            return whole
        idmatch=re.search(r'android:id="@\+?id/([^"]+)"',body)
        ident=idmatch.group(1) if idmatch else ''
        if tag in ('TextView','Button'):
            body=attr(body,'textColor','@color/cdu_primary' if ident in ('elapsed_text','track_text') else '@color/cdu_secondary')
            body=attr(body,'fontFamily','sans-serif-condensed-light')
            if ident in ('elapsed_text','track_text','volume_value_text','status_text'):
                body=attr(body,'textColor','@color/cdu_primary')
            if ident=='forge_entry':
                body=attr(body,'text','CDU EDITION')
            if tag=='Button':
                # Blue Dragon: transport pictograms integrated into original 46/58dp buttons,
                # without emoji glyphs, control-ID changes, or any extra tap targets.
                icons = {'prev_button':'previous','play_button':'play',
                         'pause_button':'pause','stop_button':'stop','next_button':'next'}
                if ident in icons:
                    body=attr(body,'background','@drawable/cdu_transport_'+icons[ident])
                    body=attr(body,'text','')
                    body=attr(body,'contentDescription',icons[ident].capitalize())
                else:
                    body=attr(body,'background','@drawable/cdu_key')
                body=attr(body,'textColor','@color/cdu_primary')
        if tag in ('SeekBar','com.gpos.mediaplayer.VerticalSeekBar'):
            body=attr(body,'progressTint','@color/cdu_accent')
            body=attr(body,'progressBackgroundTint','@color/cdu_track')
            body=attr(body,'thumbTint','@color/cdu_primary')
        return '<'+tag+body+ending+'>'
    out=re.sub(r'<(?![!/])[^>]+>',edit,s)
    # Material Factory: replace only the original presentation backgrounds,
    # not the underlying element hierarchy, IDs, Android event handlers or dimensions.
    for older, new in {'@drawable/aero_app_bg':'@drawable/cdu_background',
                       '@drawable/retro_display':'@drawable/cdu_screen',
                       '@drawable/retro_title':'@drawable/cdu_frame',
                       '@drawable/retro_eq_panel':'@drawable/cdu_frame'}.items():
        out=out.replace(older,new)
    # Narrow change to known display frames, preserving existing Android geometry.
    for ident, drawable in [('full_deck_container','cdu_frame'),('eq_panel','cdu_frame')]:
        pattern=r'(<[\w.:-]+\b(?=[^>]*android:id="@\+?id/'+ident+r'")[^>]*android:background=")@drawable/[^\"]+(\")'
        out=re.sub(pattern,r'\g<1>@drawable/'+drawable+r'\g<2>',out)
    # Only static title strings; no Java playback or dynamic status wiring touched.
    out=out.replace('GPOS//PLAYER','GPOS MEDIA PLAYER')
    out=out.replace('AERO DECK • V1.0','CDU EDITION').replace('AERO DECK • v1.0','CDU EDITION')
    return out

def patch_java_presentation(candidate, before, src):
    """Explicit, fail-closed patch of *presentation only* Java.

    Audio playback, service, track ordering, synchronization, DSP, widgets and the
    measured visualizer algorithm are immutable. Do not use as a generic Java patcher.
    """
    java = candidate/'src/com/gpos/mediaplayer'
    # Source identity contract is grounded in the historical GPOS code16 receipt.
    qa = java/'QueueAdapter.java'
    vis = java/'RetroActivityView.java'
    main = java/'MainActivity.java'
    if any(not f.is_file() or f.is_symlink() for f in (qa,vis,main)):
        raise RuntimeError('HOLD: original MainActivity/QueueAdapter/RetroActivityView not present')
    # Actual historical Android onCreate() overwrites the XML subheading.
    # Only this exact Java display literal is authorized to change.
    before_title=main.read_text(encoding='utf-8')
    old_title='forgeEntry.setText("AERO DECK • V1.0");'
    if before_title.count(old_title)!=1:
        raise RuntimeError('HOLD: original MainActivity title setter mismatch')
    new_title=before_title.replace(old_title,'forgeEntry.setText("CDU EDITION");',1)
    main.write_text(new_title,encoding='utf-8')
    old = qa.read_text(encoding='utf-8')
    patterns = [
        ('view.setTextColor(0xffd9ff73);',
         'view.setTextColor(view.getContext().getColor(R.color.cdu_primary));'),
        ('view.setTextColor(0xffedf2e9);',
         'view.setTextColor(view.getContext().getColor(R.color.cdu_bright));'),
        ('view.setTextColor(0xffd2dad3);',
         'view.setTextColor(view.getContext().getColor(R.color.cdu_secondary));'),
        ('view.setBackgroundResource(R.drawable.playlist_current_metal);',
         'view.setBackgroundResource(R.drawable.cdu_playlist_current);'),
        ('view.setBackgroundResource(R.drawable.playlist_selected_metal);',
         'view.setBackgroundResource(R.drawable.cdu_playlist_selected);'),
        ('view.setText(prefix + (position + 1) + ". " + item.name);',
         'view.setTypeface(android.graphics.Typeface.create("sans-serif-condensed-light", android.graphics.Typeface.NORMAL));\n'
         '        view.setText(prefix + (position + 1) + ". " + item.name);'),
    ]
    changed = old
    for a,b in patterns:
        if changed.count(a)!=1:
            raise RuntimeError('HOLD: playlist Java pattern mismatch: '+a[:50])
        changed = changed.replace(a,b,1)
    if changed==old: raise RuntimeError('HOLD: playlist patch ineffective')
    qa.write_text(changed,encoding='utf-8')
    # Palette only; leave OnDataCaptureListener, FFT, level dynamics, audio session
    # wiring, peaks and waveform calculations byte-for-byte untouched.
    oldv = vis.read_text(encoding='utf-8')
    palette = {
        'setBackgroundColor(0xff010301);':'setBackgroundColor(0xff030905);',
        'green.setColor(0xff16f35d);':'green.setColor(0xff91af6c);',
        'lime.setColor(0xffa8fa48);':'lime.setColor(0xffc7e2a1);',
        'amber.setColor(0xffffcf36);':'amber.setColor(0xffb9d779);',
        'red.setColor(0xffff5938);':'red.setColor(0xffd4eab2);',
        'dark.setColor(0xff07150c);':'dark.setColor(0xff0c150e);',
    }
    modified=oldv
    for a,b in palette.items():
        if modified.count(a)!=1:
            raise RuntimeError('HOLD: original visualizer palette mismatch: '+a)
        modified=modified.replace(a,b,1)
    vis.write_text(modified,encoding='utf-8')
    # Proven runtime file changes must be exactly the allowlist, no others.
    allow={'src/com/gpos/mediaplayer/MainActivity.java',
           'src/com/gpos/mediaplayer/QueueAdapter.java',
           'src/com/gpos/mediaplayer/RetroActivityView.java'}
    after = {str(p.relative_to(candidate)):sha(p) for p in java.glob('*.java')}
    for rel, old_hash in before.items():
        if rel.startswith('src/com/gpos/mediaplayer/') and rel.endswith('.java'):
            if rel not in allow and after.get(rel)!=old_hash:
                raise RuntimeError('HOLD: nonpresentation original Java mutated: '+rel)
    return sorted(allow)

def copy_safe(src,dst):
    if dst.exists(): raise RuntimeError('HOLD: candidate destination exists; never overwrite')
    if dst==src or src in dst.parents or dst in src.parents: raise RuntimeError('HOLD: nested or same source/output')
    for p in src.rglob('*'):
        if p.is_symlink(): raise RuntimeError('HOLD: symlink found in source')
    def ign(dir, names):
        return {n for n in names if n in SKIP_DIRS or n.endswith(('.apk','.keystore','.jks','.p12','.key'))}
    shutil.copytree(src,dst,ignore=ign)

def _assemble(src, candidate, before):
    """Disposable candidate only; NEVER pointed at the source tree."""
    copy_safe(src,candidate)
    path=candidate/'res/layout/activity_main.xml'
    old=path.read_text(encoding='utf-8'); new=mutate_layout(old)
    if old==new: raise RuntimeError('HOLD: layout patch had no effect')
    ET.fromstring(new)
    path.write_text(new,encoding='utf-8')
    strings=candidate/'res/values/strings.xml'
    if strings.exists():
        old_strings=strings.read_text(encoding='utf-8')
        newer,n=re.subn(r'(<string\s+name="app_name"[^>]*>)[^<]*(</string>)', r'\g<1>GPOS Media Player — CDU Edition\g<2>', old_strings, count=1)
        if n!=1: raise RuntimeError('HOLD: existing app_name string not safe to patch')
        ET.fromstring(newer); strings.write_text(newer,encoding='utf-8')
    else:
        strings.parent.mkdir(parents=True,exist_ok=True)
        strings.write_text('<?xml version="1.0" encoding="utf-8"?><resources><string name="app_name">GPOS Media Player — CDU Edition</string></resources>\n',encoding='utf-8')
    def getids(t): return {e.attrib.get(A+'id') for e in ET.fromstring(t).iter() if e.attrib.get(A+'id')}
    if getids(old)!=getids(new): raise RuntimeError('HOLD: UI ID regression')
    overlay=OVERLAY
    for p in sorted(overlay.rglob('*.xml')):
        out=candidate/'res'/p.relative_to(overlay)
        if out.exists(): raise RuntimeError('HOLD: original already owns a CDU asset path')
        out.parent.mkdir(parents=True,exist_ok=True)
        shutil.copyfile(p,out)
    # Separate strictly allowlisted Java cosmetic pass; never change playback code.
    patched_java=patch_java_presentation(candidate,before,src)
    invariant=['AndroidManifest.xml']+[str(p.relative_to(src)) for p in (src/'src/com/gpos/mediaplayer').glob('*.java') if p.name not in ('MainActivity.java','QueueAdapter.java','RetroActivityView.java')]
    for key in invariant:
        if key in before and sha(candidate/key)!=before[key]: raise RuntimeError('HOLD: protected original changed: '+key)
    after_src={str(p.relative_to(src)):sha(p) for p in src.rglob('*') if p.is_file() and not any(z in SKIP_DIRS for z in p.relative_to(src).parts)}
    if before!=after_src: raise RuntimeError('HOLD: original source mutated')
    patched=[str(path.relative_to(candidate)),'res/values/strings.xml']+['res/'+str(p.relative_to(overlay)) for p in overlay.rglob('*.xml')]
    report={'status':'SOURCE_ONLY_READY_FOR_REAL_ANDROID_BUILD_PREFLIGHT', 'production_chain':'existing Mission Control / Pocket Bakery',
            'package':'com.gpos.mediaplayer.firstbun','version_code':'1','original_unchanged':True,'playback_controller_unchanged':True,'presentation_java_allowlist':patched_java,
            'manifest_unchanged':True,'audio_unchanged':True,'layout_ids_unchanged':True,
            'source_files_checked':len(before),'patched_resource_paths':sorted(patched),'patched_presentation_java':patched_java,
            'source_manifest_sha256':hashlib.sha256(json.dumps(before,sort_keys=True).encode()).hexdigest(),
            'no_apk_built':True,'no_signer_used':True,'no_device_install':True,
            'production_fix':'atomic native source staging, CDU label, playlist rows and measured spectrum palette surgery',
            'remaining_gates':['actual code16 original source hash admission','native Android drawables/aapt compilation',
                               'VLC dependency/toolchain qualification','protected signer continuity','device QA/Owner approval']}
    (candidate/'CDU_SKIN_SOURCE_ONLY_RECEIPT.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
    return report

def run(src,dst):
    # Source protection: do not resolve away a symlink at the requested source root.
    if src.is_symlink(): raise RuntimeError('HOLD: source root symlink')
    src=src.resolve(strict=True)
    dst=Path(os.path.abspath(str(dst)))
    if os.path.lexists(dst): raise RuntimeError('HOLD: candidate destination exists; never overwrite')
    if not dst.parent.is_dir() or dst.parent.is_symlink(): raise RuntimeError('HOLD: destination parent invalid')
    if src==dst or src in dst.parents or dst in src.parents: raise RuntimeError('HOLD: nested source/output')
    mf,layout=check_root(src)
    before={str(p.relative_to(src)):sha(p) for p in src.rglob('*') if p.is_file() and not any(z in SKIP_DIRS for z in p.relative_to(src).parts)}
    # This directory is our own unique disposable workspace. Failed QA cleans it;
    # a failed run NEVER leaves a half-baked user-facing candidate destination.
    stage=Path(tempfile.mkdtemp(prefix='.cdu-stage-',dir=str(dst.parent)))
    try:
        candidate=stage/'candidate'
        report=_assemble(src,candidate,before)
        if os.path.lexists(dst): raise RuntimeError('HOLD: destination acquired concurrently')
        os.replace(candidate,dst)  # same-parent filesystem atomic publication
        return report
    finally:
        shutil.rmtree(stage)  # only this call's tempdir, never an original/owner path


# RC03 original presentation assets included, losslessly, as compressed text.
ASSETS_B85 = (
    'c-rk+Z*Su!9R4aSecRN=|A@P;x5RBVO|3LdlTJESs)$VztG4j~r`JvQ-4C$iB(0q^&P|tI_M#Sn2h8tz06+ZHe|r(bPk5XVBaDiN',
    'F%BQ6j22mR_Bl;@=b(4-K^DNAFdozFm-`+(Gw*wVWFd{>Y$_`XG3gKPdmk?EvkN}MIRUam#?NsUF&ak_F%u#`Hw+%mNQ(Jc)o>Ql',
    ')WG?p!3a01IyrJxI@d$V&WwZtXVZk-_v9M@xZpI2qZ$^{gfa>HRTp#&^Ku|VO~}y0$WreVtVcRwI3))gWJp;iXHx?ij^ct#q#NZ`',
    'Y!Wq9)g%)&OphT^zPb7mftd&@o=z;s3M{nJ9LfO*tJ@)hH*mPpPO_+OG)K@eZ<Z6_g3(7(L!aVE%oKfkk}oAX@emq#_Of@5BSmiw',
    'OvpskAucKf&0p2AcshHH98)1^y2jB4{p0W<BcDa56)=}_QTA<?z=AW&Sqo-Hsu*9?&tvkGQzkyv-5MHyTXtS7s2qz~jZ;6au)q>=',
    '2mMnI+{z~$fICl@-BW0RTTj(|S{Z#3CrR*nyX7oSF?(KHaB5ZT09^zFU$xxE840jj0sQX*Gtvn7oyJNseQedjmm0MwpW}j)qn93?',
    'x>9YkdO{!EBK7<P?x3S9QT0?!vP!k>vL4<dM1r6H*Fn=f(7O)(CoD5Ek7>b=o@rN|Z>~P-B;T^^Ytj|>KkQk@<rnnmg)cvBgX$^8',
    '?(lir#`PoVc9e0F?9X%=e=JD4>iYyyd!KWnh7+t<_)BHow2R$lL^ZV4jM^(^R3p0>Qs`SwyWt!{+YHuUvYY7~`Bw<}>m#%nPrJc*',
    '!ban1Hycm5#>dips<M)1Dbm5IU?JPKMlC8p2L=%Bqk`uk*S$U%6=Y?#=~_1O0}e$zC&#{@oA25umTQmT)jsRt%DEnntarOvOxv^U',
    'wj=8bj-a^@IYSgUDA;ceD`TC+Ts(vYV=}z=m+7z+ImV`(kJ7<}H%rt`EDwf5-}CFvJ0v6EF3AYE2xCJoq86)Elte$IS`f((z28wS',
    'XXJU#VW`DJMo9MlBy#pm9hyG$&Fi*f&oT$5(=|0{2cGGeTT_EhgT8j7zD~2g_FGbeVpgQ%!_9xk|GcJk(0r|e)~e>4H!s+{djoWB',
    '4PjS(UCVPF_YKrDoN;xz>z<sIXDMNQb)0@{1Gbo{x*)zZj7wtHy2x!dkHxd>QKs1&uEY?vXt!S9`tmA~U30sPe>1_|bD-ac;mVSK',
    'SE4m%yEEN2$$7*?%g}e{d7m`r5gr>0zIG<Mb4u|DNmg976FkRBAtO^*{jKb_b|pEqU?JgUlt1<R;3H-!2>$%b$Y+$xKL)1CwVr~E',
    '3NV&0?d#t^gA@x%c?1Lnf0#aqVr4kwJI_GBzpxE*Vj#n*if=6?dRe)G3qxaC;GBdsi>eMj9Nu`r<_<Vif+%#EyxWW(Ys;t5Wl~`?',
    'y8P#W%M*EX^i6lm#0xgTA<^&vy5{v}xH>u)csR0L%iNAHU6ktKd1&BnAx7@N@KJ$n*Kw>Z)4>U0B`rfAq2UsIVXUr~-j}bz%a1M',
)

def prepare_overlay(path):
    assets=json.loads(zlib.decompress(base64.b85decode(''.join(ASSETS_B85))).decode())
    for name, content in assets.items():
        dest=path/name
        if dest.is_symlink() or dest.exists(): raise RuntimeError('HOLD: staged CDU asset collision '+str(dest))
        dest.parent.mkdir(parents=True,exist_ok=True)
        dest.write_text(content,encoding='utf-8')
    if len(assets)!=19: raise RuntimeError('HOLD: incomplete embedded CDU resource set')
    return len(assets)

def pincheck(original):
    # These hashes come from the Owner's actual 2026-11-03 Termux screenshot.
    known={
      'AndroidManifest.xml':'bcb6bf87c5d054a6907be52ccdeb10f73e5a538578807fc4b04f9ac9db7aeb7a',
      'res/layout/activity_main.xml':'6a4f22927ed5bfd6bdd85e0e8149daabcfb2fe8b809aeeb258368890da20df7f',
      'src/com/gpos/mediaplayer/MainActivity.java':'5444261b193e95445b092f15051e970915a992926c6bf5eb0f4ba635582e1fc8',
      'src/com/gpos/mediaplayer/QueueAdapter.java':'42a91c5ed8852f0e77d95b524617082f299e9e681cc51082becea5cd70c001f2',
      'src/com/gpos/mediaplayer/RetroActivityView.java':'ce33a413b851663b706677fba9bdf84364712fca37f83500c3c5717bce3f4348',
    }
    for rel, expected in known.items():
        file=original/rel
        if not file.is_file() or file.is_symlink() or sha(file)!=expected:
            raise RuntimeError('HOLD: original changed/unverified: '+rel)
    print('CDU SOURCE HASHES: 5/5 PASS (Owner screenshot baselines)', flush=True)

def run_bake():
    home=Path.home()
    base=home/'GPOS'
    origin=base/'FirstRealBun_Source_20261023/candidate'
    src=origin/'player'
    builder=origin/'build_first_bun.py'
    sdk=base/'FirstRealBun_PocketTools_20261023/android-sdk'
    aar=base/'FirstRealBun_Dependencies_20261023/libvlc-all-3.7.6.aar'
    output=base/'CDU_ANDROID_FIRSTBUN_TEST_20261103_QA02'
    if not src.is_dir() or not builder.is_file() or not sdk.is_dir() or not aar.is_file():
        raise RuntimeError('HOLD: existing FirstBun builder/source/SDK/libVLC missing; nothing downloaded')
    if output.exists() or output.is_symlink():
        raise RuntimeError('HOLD: CDU candidate folder already exists; do not overwrite '+str(output))
    pincheck(src)
    help_run=subprocess.run([sys.executable,str(builder),'--help'],text=True,capture_output=True)
    if help_run.returncode or not all(x in help_run.stdout for x in ('--sdk','--aar','--out')):
        raise RuntimeError('HOLD: actual Lil Baker argument contract differs')
    print('LIL BAKER FLAGS: --sdk/--aar/--out PASS',flush=True)
    output.mkdir(mode=0o700)
    try:
        (output/'build_first_bun.py').write_bytes(builder.read_bytes())
        global OVERLAY
        with tempfile.TemporaryDirectory(prefix='cdu-original-assets-') as t:
            OVERLAY=Path(t)/'res'
            count=prepare_overlay(OVERLAY)
            report=run(src,output/'player')
        print('CDU SKIN STAGED: '+str(output/'player'),flush=True)
        print('CDU RESOURCES: '+str(count)+' | layout/playlist/visualizer/title adapted | ORIGINAL PRESERVED',flush=True)
        # Hard STOP if copy unexpectedly changed app identity or playback controller.
        assert report['package']=='com.gpos.mediaplayer.firstbun'
        assert report['version_code']=='1' and report['original_unchanged']
    except Exception:
        print('Stage incomplete. No original data modified; inspect '+str(output),flush=True)
        raise
    buildout=output/'build_outputs'
    cmd=[sys.executable,str(output/'build_first_bun.py'),'--sdk',str(sdk),'--aar',str(aar),'--out',str(buildout)]
    log=output/'lil_baker_build.log'
    print('=== OVEN ON: genuine existing FirstBun Android build ===',flush=True)
    with log.open('w') as f:
        proc=subprocess.run(cmd,cwd=output,stdout=f,stderr=subprocess.STDOUT)
    print('LIL BAKER EXIT:',proc.returncode,'| LOG:',log,flush=True)
    tail=log.read_text(errors='replace').splitlines()[-24:]
    for line in tail: print(line,flush=True)
    if proc.returncode:
        print('BUILD HOLD: source candidate preserved; original app untouched.',flush=True)
        return 3
    apks=list(buildout.rglob('GPOS_Media_Player_First_Real_Bun_0_1_DEBUG.apk'))
    if len(apks)!=1:
        print('BUILD HOLD: expected signed APK not uniquely found; check log',flush=True)
        return 4
    apk=apks[0]
    sigcmd=['apksigner','verify','--verbose','--print-certs',str(apk)]
    sig=subprocess.run(sigcmd,text=True,capture_output=True)
    signed=sig.returncode==0 and 'Verifies' in sig.stdout
    if not signed:
        print('SIGNED APK HOLD: apksigner did not verify',sig.stderr[-2000:],flush=True)
        return 5
    cert=[s.strip() for s in sig.stdout.splitlines() if 'certificate SHA-256 digest' in s]
    receipt={
      'status':'FIRSTBUN_CDU_DEBUG_APK_BUILT_AND_SIGNED_TEST_ONLY',
      'branch':'com.gpos.mediaplayer.firstbun',
      'version_code':1,
      'test_apk':str(apk),'test_apk_sha256':sha(apk),
      'certificate_sha256_lines':cert,
      'original_source_unchanged':True,
      'install_performed':False,
      'release_signer_used':False,
      'update_to_code16_possible':False,
      'held_features':['Settings/Update','Radio','Internet Music','Video'],
      'qa_remaining':['Android 9 real device playback','Android signing update continuity','Owner approval']
    }
    (output/'CDU_TEST_BAKE_RECEIPT.json').write_text(json.dumps(receipt,indent=2)+'\n')
    print('=== CDU TEST BUN BAKED AND VERIFIED ===',flush=True)
    print('APK:',apk,flush=True)
    print('SHA256:',sha(apk),flush=True)
    for item in cert: print(item,flush=True)
    print('NOT INSTALLED. NOT AN UPDATE TO CODE16 PLAYER.',flush=True)
    return 0

if __name__=='__main__':
    try: sys.exit(run_bake())
    except Exception as e:
        print('CDU OVEN STOP / HOLD:',type(e).__name__,str(e),file=sys.stderr)
        sys.exit(2)
