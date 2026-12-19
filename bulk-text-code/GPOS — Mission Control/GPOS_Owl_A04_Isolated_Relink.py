#!/usr/bin/env python3
"""GPOS Assembly04 acceptance identity relink; no Java rebuild, signer, install or network."""
import hashlib, json, os, pathlib, platform, re, shutil, subprocess, sys, tempfile, zipfile
P=pathlib.Path
OLD='com.gpos.micrathene.mlu03test'
NEW='com.gpos.micrathene.owl.a04test'
LABEL='Owl A04 TEST'
APK_SHA='3d2d8ea2213c8fde484955b01016bcd8920d022f5264b18d3a6a17e78d96ff36'
SDK_SHA='4566663c3876e022b4fa4ced8c8697c4ab1688267f090114fd92d027b32e619b'
SOURCE_SHA='0cde4187af6290440214aade894c1a86bf3a32d3358d2968e31a82f71e708f1d'
MANIFEST='app/src/main/AndroidManifest.xml'
PINS={'app/src/main/AndroidManifest.xml': '4115caccc4e9289c7b5e6d48c0a0a2d2495e79eee1972e5f5f29a5a962446cf7', 'app/src/main/assets/owlguard-lab12/EasyList.txt': '787e24119039e6214e22bacdc77dac161f525cca858c31ac8981b7743527b8e6', 'app/src/main/assets/owlguard-lab12/RuAdList.txt': 'ef2ac6289a995585de1b8b231fac224945913d356bb79ec5512292dc22347383', 'app/src/main/assets/owlguard-lab12/THIRD_PARTY_NOTICES.txt': 'c15d782caffa1c6889bfa3ccb554cac040f3ca1a5be1f88ecaeeb88f29ea57e0', 'app/src/main/assets/owlguard-lab12/rules.compiled.tsv': 'c36d40f3078c2b190876e9e1a8e62bdca1b9bedada2e49155507d122b71e2e94', 'app/src/main/java/com/gpos/calculator/CalculatorMath.java': 'd9cef48b6667c3c3b557c7bb49b8204cf0999f4d3647aae27f31ed3414b1260f', 'app/src/main/java/com/gpos/calculator/SharedConversion.java': 'f1bfd87912fafd37bad2ae8c9222bb95593a720417acfc344e89efb64c897d36', 'app/src/main/java/com/gpos/calculator/UnitCatalog.java': '55f98c1130f95898e2365b268978b2caa0f854256dc4b893940d566ee8907c25', 'app/src/main/java/com/gpos/calculator/UnitConverter.java': '8a61e13fb84049d23a7efa1dba32928822377b6254276418bad76f03dfc6359a', 'app/src/main/java/com/gpos/micrathene/local/AdShieldPolicy.java': '445c6858d1ba033884e024102336df980a05b049de1736ab5efdc629a7204cb4', 'app/src/main/java/com/gpos/micrathene/local/AssistLeasePolicy.java': '4eb9f66b20c95a4961e3404838f0082306f6d24f464fb47d463e05d8caecca3f', 'app/src/main/java/com/gpos/micrathene/local/BackgroundAudioPolicy.java': '17e315d8e7dd964120e42ff506f4146e52098fec6c9a8cfa7b27ac1babd44950', 'app/src/main/java/com/gpos/micrathene/local/CommandPort.java': 'efb465b56714a4296b3cfa7f96b7f3d7f2eef3542ebef7f627fd415de9da2fe1', 'app/src/main/java/com/gpos/micrathene/local/ContextGate.java': 'a68b68dd6d597ef3411fc3809a8868b8c9f511e7f26248a11f682d8717e1743e', 'app/src/main/java/com/gpos/micrathene/local/ControlLayoutPolicy.java': 'c77a9cf9b0cdd647ca882f99378ff47de6fd1ab469f0657beb1765e8644f3c23', 'app/src/main/java/com/gpos/micrathene/local/DownloadIdentityJournal.java': 'd780370c06e03580dfef9cc9fa8fb8076092fd83868ea67976e96c5f4c6ae234', 'app/src/main/java/com/gpos/micrathene/local/DownloadSignalPolicy.java': '265d7b33aa4e58039764a0788839e239a8d4fa53bcc6cab15412ed45c6c6b1eb', 'app/src/main/java/com/gpos/micrathene/local/DownloadTransportContract.java': 'd8aaa7ee304c5ac6e9c8e9ff72f4d2d54daa04607a6bbc50c04dd6ad35f12be4', 'app/src/main/java/com/gpos/micrathene/local/Drone.java': '6f50fc3391993bcea1e707469aaa9d089f02e192245fad1fbda2b284f0cdbc55', 'app/src/main/java/com/gpos/micrathene/local/EngineBoundary.java': '55b4d00353ff1fcc83c8c1bf8c8cd1e963d61318e79f18a8c62edd4099b2c9b3', 'app/src/main/java/com/gpos/micrathene/local/ExcerptLayout.java': 'ae5320983a04682c96699bb3fe57996dc5b7911c0fb75103c6947e04fa302c80', 'app/src/main/java/com/gpos/micrathene/local/FieldCosmeticPolicy.java': '9e1ed60de84a3be4447c6324a6669e32f36218c332712333e9e23ece430ee194', 'app/src/main/java/com/gpos/micrathene/local/IndexedShield.java': 'a51afc2555fae0332618f8bfdba57008903dd45f15cc0debe03d186483f5343d', 'app/src/main/java/com/gpos/micrathene/local/LocalToolSession.java': '9a37c307dcb016df8400657e99b2fc10db373b4fac0604c16370163c5c0ac3bc', 'app/src/main/java/com/gpos/micrathene/local/LocalToolsPanel.java': 'b0e058cfb2b2ba04afcb15d26bf11951624c4f098a494a44d67890348984532e', 'app/src/main/java/com/gpos/micrathene/local/MainActivity.java': '2f64e50a9be0e8b7f6fb37290b283db0a1e7a1384a5a6a6e90849072ca912bc9', 'app/src/main/java/com/gpos/micrathene/local/ManagedDownloads.java': '18b4b90a813cd75a542677b0646b757b216f84f252fe1dfa14904fc0d3e1b5c9', 'app/src/main/java/com/gpos/micrathene/local/MathPort.java': 'feee09f969d986e7dbeed8eb33dbea8d216f1ff8694d6ec0b0e3d4602ecd2e16', 'app/src/main/java/com/gpos/micrathene/local/MediaHandoff.java': '8f4c29e5ffe5afcccf7e6165f71970c39fc32a852cbafe24600c8632b8c97f03', 'app/src/main/java/com/gpos/micrathene/local/MediaKeepAliveService.java': 'dfd25eda7daf8ff1865a46b26f9086e7645be90fbad3f338bbf6777ae49e4ed6', 'app/src/main/java/com/gpos/micrathene/local/MediaScriptContract.java': 'fb9cf2148480eb6be27b22305f9930bf88091443277d4c1d1586c4f01b2a49a9', 'app/src/main/java/com/gpos/micrathene/local/OwlControl.java': '1a3e5e7b1cd2b4db5bda7bbccc3d73e0dd7950762f6512ec1fb74c7430f7e33b', 'app/src/main/java/com/gpos/micrathene/local/OwlGuard.java': 'bfa11153cc67f5338d9bbcbada49816d049fd7ceb4faf41f85c065b138cb4f34', 'app/src/main/java/com/gpos/micrathene/local/OwlGuardSubsystem.java': '8cb1a5289330a26d865a07a31820938c6f1942c5096f08d1e25ebb48dfaeb1e6', 'app/src/main/java/com/gpos/micrathene/local/PageExceptionGate.java': 'e2582128413f24da39710ee018ce8c667d8ddcfb2e988f4307c30a83bd31976d', 'app/src/main/java/com/gpos/micrathene/local/RecoveryWitness.java': 'b387dc4f8eba4a8d184b4b2059a1d391d9c871b40f650eacc7cbaf4bdae2d073', 'app/src/main/java/com/gpos/micrathene/local/SearchProvider.java': '13333e2ddaefad1f4e8738870e01ccc16ea02078e60a912027151cafdb3e89ec', 'app/src/main/java/com/gpos/micrathene/local/ShadowHostAdapter.java': '461dec4fd4918be76edecc5c83d131f7ab5afc2931ca5e7535b33d48e75a570e', 'app/src/main/java/com/gpos/micrathene/local/ShadowSession.java': '7c9d8e81b3779134763620d6a313d65565c520b285570c32953aeffd674db33e', 'app/src/main/java/com/gpos/micrathene/local/ShieldDecisionPolicy.java': '635ee3d7cde7182d1a428360f28429faf7ec393ce177a044b8bf388342c69b32', 'app/src/main/java/com/gpos/micrathene/local/SiteAdPolicy.java': 'd2e2f17bab5e5ac27f686a95619e2334ff23b28250b17ed176167c7c9a3e126a', 'app/src/main/java/com/gpos/micrathene/local/SmartAddressSuggestions.java': 'eb0bec7e30593b71414630b3d77374c9f2b3c16fcfbc77663fb964416ee3f7ea', 'app/src/main/java/com/gpos/micrathene/local/TabSessionPolicy.java': 'f97572f13b2726a8e86b7ccdc50baf9bd2a202df2197dd2e9a5eff189775a036', 'app/src/main/java/com/gpos/micrathene/local/ToolGeometry.java': '01018d84853d2faa051c1870ce981000adac31cfa10bab7113af7e02be96c5fb', 'app/src/main/java/com/gpos/micrathene/local/UrlRule.java': 'ef1c1809416845a56def3780b2d42f6684508d92a2f512a174dc5a87fcd3da2f', 'app/src/main/java/com/gpos/micrathene/local/VerifiedInputStage.java': '6405a3cac02f4f37ec9c175d5b460cff8944abcfc9e69f0d758c5d83872eaf48', 'app/src/main/res/mipmap-anydpi-v26/ic_launcher.xml': '90895295867c1d1b561543e01174b767c091c839779b91cbdccf28fa2999a541', 'app/src/main/res/mipmap-hdpi/ic_launcher.png': '08115d8ba1b07ea0025af44433d21345d10efa044f4b807015cb3ac0ea3a13b3', 'app/src/main/res/mipmap-hdpi/ic_launcher_background.png': '7de5dfd281e0b70c0ffbd001fdd5087f91e4cc7a27ae9e105bdf98148e7039bb', 'app/src/main/res/mipmap-hdpi/ic_launcher_foreground.png': 'd691ad556607546b10d2bfe7f0493afbfcab8d6dd94b3133627ec269384ac04b', 'app/src/main/res/mipmap-mdpi/ic_launcher.png': '4d9c0c6d4beb0cdc8007675071f9ff093d91ffa757b5ce42a10629a99c13c95f', 'app/src/main/res/mipmap-mdpi/ic_launcher_background.png': '0384bde61c80bd8bd7945a4719004b3f4ff5e01c00ea6666970c9b3a3765fad8', 'app/src/main/res/mipmap-mdpi/ic_launcher_foreground.png': 'da2f1c3797923e088d27a270e610107a6c13bc7b2a0e2a930ced7943ba879bbc', 'app/src/main/res/mipmap-xhdpi/ic_launcher.png': '7c59085dd83c6441af6ac2ac340d2ee48204a1a1d412c8e71b444a4f7f4fb6ba', 'app/src/main/res/mipmap-xhdpi/ic_launcher_background.png': '9c92ec54b068fc4eba42e6c14b68e8aec4c5dedc98da934c1dd7a7b9511237b4', 'app/src/main/res/mipmap-xhdpi/ic_launcher_foreground.png': '25e87de864a23263ee15e8a1336e9040aff493658a2e92df3f867ca69b90623f', 'app/src/main/res/mipmap-xxhdpi/ic_launcher.png': '16f1fc0e537279823977565c51c258483364ca3735835d042a809488aa0b7ad9', 'app/src/main/res/mipmap-xxhdpi/ic_launcher_background.png': 'c1bd824b5805af4a2f420be384e993716d28d2b03b008b7901dbb2b76dd7b75a', 'app/src/main/res/mipmap-xxhdpi/ic_launcher_foreground.png': 'f7b4a9a0365ea639762040d52c469b7bd4b87360f15e5af8af3be9e756c161e3', 'app/src/main/res/mipmap-xxxhdpi/ic_launcher.png': 'bb5460aceb1963a74b56a4761d2b5d4246329c1ddea5ab1a2d5e5b1cf96d95fd', 'app/src/main/res/mipmap-xxxhdpi/ic_launcher_background.png': '6f7c16f2bdff124936423663c62f91feaeda98396555c4335c973b82db99796a', 'app/src/main/res/mipmap-xxxhdpi/ic_launcher_foreground.png': '9f86e4e1b0eccc4f31a751bac80b3e94338956cf42b5514debf1fdd4e82a50cd'}
def need(ok,msg):
    if not ok: raise RuntimeError(msg)
def digest(b): return hashlib.sha256(b).hexdigest()
def sha(p): return digest(p.read_bytes())
def patch(b):
    need(digest(b)==PINS[MANIFEST],'MANIFEST_PIN_HOLD')
    changes=[(b'package="'+OLD.encode()+b'"',b'package="'+NEW.encode()+b'"'),(b'android:label="Micrathene MLU TEST"',b'android:label="'+LABEL.encode()+b'"')]
    for a,c in changes:
        need(b.count(a)==1,'MANIFEST_DELTA_HOLD');b=b.replace(a,c)
    return b
def inventory(z):
    n=z.namelist();need(len(n)==len(set(n)) and z.testzip() is None,'APK_ZIP_HOLD');return set(n)
def dexnames(n): return sorted(x for x in n if re.fullmatch(r'classes(?:(?:[2-9]|[1-9][0-9]+))?\.dex',x))
def verify_source(root):
    need(set(str(p.relative_to(root)) for p in (root/'app/src/main').rglob('*') if p.is_file())==set(PINS),'SOURCE_INVENTORY_HOLD')
    for n,h in PINS.items():
        p=root/n;need(p.is_file() and not p.is_symlink() and p.resolve().is_relative_to(root.resolve()) and sha(p)==h,'SOURCE_PIN_HOLD '+n)
def run(*a):
    r=subprocess.run([str(x) for x in a],stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,timeout=180,env=dict(os.environ,LC_ALL='C'))
    if r.returncode: print(r.stdout);raise RuntimeError('TOOL_HOLD '+str(a[0])+' '+str(r.returncode))
    return r.stdout

def main():
    os.umask(0o077)
    need(platform.system() in ('Android','Linux') and platform.machine() in ('aarch64','arm64') and os.environ.get('PREFIX','').startswith('/data/data/com.termux/'),'TERMUX_HOST_HOLD')
    root=P.home()/'GPOS_Owl_Assembly04_compile_r6c1kff6'
    apk=root/'Owl-Assembly04-COMPILE-ONLY-UNSIGNED.apk'
    sdk=P.home()/'GPOS/LilBaker_KeyGen/sdk/platforms/android-35/android.jar'
    need(apk.is_file() and not apk.is_symlink() and sha(apk)==APK_SHA,'ORIGINAL_APK_HASH_HOLD')
    need(sdk.is_file() and sha(sdk)==SDK_SHA,'SDK_HASH_HOLD')
    verify_source(root)
    receipt=json.loads((root/'receipt.json').read_text());need(receipt.get('apk_sha256')==APK_SHA and receipt.get('source_sha256')==SOURCE_SHA and receipt.get('status')=='COMPILE_ONLY_PASS_UNSIGNED','PARENT_RECEIPT_HOLD')
    aapt=shutil.which('aapt2');need(aapt,'AAPT2_MISSING');print('AAPT2='+run(aapt,'version').strip(),flush=True)
    oldbad=run(aapt,'dump','badging',apk);need("package: name='"+OLD+"' versionCode='11'" in oldbad,'OLD_PACKAGE_HOLD')
    with zipfile.ZipFile(apk) as z:
        names=inventory(z);dex=dexnames(names);need('classes.dex' in dex and not any(n.startswith('META-INF/') for n in names),'PARENT_DEX_OR_SIGNATURE_HOLD')
        for n,h in PINS.items():
            if n.startswith('app/src/main/assets/'):need(digest(z.read(n[len('app/src/main/'):]))==h,'PARENT_ASSET_HOLD '+n)
        print('PARENT_APK_AND_SOURCE_PASS=62; DEX='+str(len(dex)),flush=True)
        work=P(tempfile.mkdtemp(prefix='GPOS_Owl_A04_acceptance_',dir=P.home()));print('PRIVATE_WORK='+str(work),flush=True)
        src=work/'app/src/main'
        for n in PINS:
            q=work/n;q.parent.mkdir(parents=True,exist_ok=True);q.write_bytes((root/n).read_bytes())
        (work/MANIFEST).write_bytes(patch((work/MANIFEST).read_bytes()))
        run(aapt,'compile','--dir',src/'res','-o',work/'resources.zip')
        out=work/'Owl-A04-ACCEPTANCE-UNSIGNED.apk'
        run(aapt,'link','-o',out,'-I',sdk,'--manifest',work/MANIFEST,'-R',work/'resources.zip','--min-sdk-version','28','--target-sdk-version','28','-A',src/'assets')
        with zipfile.ZipFile(out,'a',zipfile.ZIP_DEFLATED) as w:
            for d in dex:w.writestr(d,z.read(d))
        with zipfile.ZipFile(out) as w:
            newnames=inventory(w);need(newnames==names,'OUTPUT_MEMBER_DELTA_HOLD')
            for n in names-{'AndroidManifest.xml','resources.arsc'}:need(w.read(n)==z.read(n),'OUTPUT_CONTENT_DELTA_HOLD '+n)
            need(w.read('AndroidManifest.xml')!=z.read('AndroidManifest.xml'),'MANIFEST_NOT_CHANGED')
        bad=run(aapt,'dump','badging',out);need("package: name='"+NEW+"' versionCode='11'" in bad and "application-label:'"+LABEL+"'" in bad,'NEW_PACKAGE_OR_LABEL_HOLD')
        for prefix in ('sdkVersion:','targetSdkVersion:','uses-permission:','launchable-activity:'):
            old=[l.replace('Micrathene MLU TEST',LABEL) for l in oldbad.splitlines() if l.startswith(prefix)]
            new=[l for l in bad.splitlines() if l.startswith(prefix)];need(old==new,'BADGING_DELTA_HOLD '+prefix)
        need(sha(apk)==APK_SHA,'PARENT_APK_CHANGED');verify_source(root)
        for n,h in PINS.items():need(sha(work/n)==(digest(patch((root/n).read_bytes())) if n==MANIFEST else h),'WORK_SOURCE_DELTA_HOLD '+n)
        result={'status':'ISOLATED_RELINK_PASS_UNSIGNED','parent_apk_sha256':APK_SHA,'apk':str(out),'apk_sha256':sha(out),'package':NEW,'label':LABEL,'dex_reused':dex,'source_files_unchanged':61,'manifest_changes':['package','label'],'sign':'HOLD','install':'HOLD','runtime':'NOT_TESTED','package_collision':'NOT_CHECKED'}
        (work/'receipt.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2));print('GPOS_OWL_A04_ISOLATED_UNSIGNED_PASS; sign/install/runtime HOLD')
if __name__=='__main__':
    try:main()
    except Exception as e:print('GPOS_OWL_A04_ISOLATION_HOLD='+str(e),file=sys.stderr);sys.exit(1)
