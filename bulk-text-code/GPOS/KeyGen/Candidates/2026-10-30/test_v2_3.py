from pathlib import Path
import importlib.util,hashlib,tempfile,subprocess,shutil,sys,re,base64,zlib
ROOT=Path(__file__).parent
modpath=ROOT/'GPOS_KeyGen_v2_3_CompactRecovery_SourcePatch.py'
spec=importlib.util.spec_from_file_location('ui',modpath);ui=importlib.util.module_from_spec(spec);spec.loader.exec_module(ui)
recipepath=ROOT/'GPOS_KeyGen_PERMANENT_v2_3_Prepared_OneShot.py'
spec=importlib.util.spec_from_file_location('recipe',recipepath);recipe=importlib.util.module_from_spec(spec);spec.loader.exec_module(recipe)
checks=[]
def ck(name,ok):
    checks.append((name,bool(ok)))
    if not ok:raise AssertionError(name)
original_test=(ROOT/'test_v2_2_candidate.py').read_text()
fixture=original_test.split("fixture='''",1)[1].split("'''",1)[0]
fixture=fixture.replace('RECOVER SAVED TEST KEY','4  RECOVER SAVED TEST KEY').replace('RECOVER PINNED PERMANENT SIGNER','7  RECOVER PINNED PERMANENT SIGNER')
fragment='''
        LinearLayout app = section(page, "1  APPLICATION");
        if (v3) {
            LinearLayout storage = section(page, "5  PHONE FOLDERS  •  GRANDMA LAYOUT");
            storage.addView(label("One-time setup for 21 GPOS folders. Select Internal storage in Android's picker. No existing files are erased.", 12, MUTED, false));
            Button folders = button("CREATE / VERIFY GPOS FOLDERS", ACCENT, BG);
            storage.addView(folders);
            folders.setOnClickListener(v -> {
                setStatus("Android will ask you to select Internal storage. Choose the top-level storage, not Download.", false);
                startActivityForResult(GposFolderBootstrap.picker(),
                        GposFolderBootstrap.PICK_PRIMARY_STORAGE_ROOT);
            });
            storage.addView(label("GPOS/Downloads is separate from normal phone Downloads. This does not move downloaded files automatically.", 11, MUTED, false));
            makeCollapsible(storage, true);
        }
        permanentRecovery.addView(permanentSecondCopyButton);
        permanentSecondCopyButton.setOnClickListener(v -> beginSecondPermanentCopy());
        permanentRecovery.addView(label("Copies must contain the SAME key. Two files do not prove independent custody.", 12, MUTED, false));
        makeCollapsible(permanentRecovery, true);
        // Existing protected feature, not called by new user-facing UI.
        void beginSecondPermanentCopy() {}
        static final int SAVE_SECOND_PERMANENT_BACKUP = 122;
'''
fixture=fixture.replace('\n}\n','\n'+fragment+'}\n')
new=ui.prepare_v2_main_activity(fixture)
ck('title renamed','GPOS KEY GENERATOR' in new and 'GPOS KEY MAKER' not in new)
ck('password generator present','GENERATE TWO SECURE PASSWORDS' in new)
ck('two distinct credentials','while (backupPass.equals(signingPass))' in new)
ck('four fields receive passwords',all(x in new for x in ('passwordField.setText(signingPass)','confirmField.setText(signingPass)','permanentArchiveField.setText(backupPass)','permanentArchiveConfirmField.setText(backupPass)')))
ck('manual input remains','CREATE TEMPORARY KEY' in new and 'CREATE PERMANENT KEY' in new)
ck('24 char entropy', 'java.security.SecureRandom()' in new and 'char[] symbols = new char[24]' in new)
ck('folder admin UI removed','PHONE FOLDERS' not in new and 'GposFolderBootstrap.picker()' not in new)
ck('existing source not edited','GposFolderBootstrap.picker()' in fixture)
ck('no section 6 or 7','7  RECOVER' not in new and '6  PERMANENT KEY' not in new)
ck('temp recovery section 4','4  RECOVER TEMPORARY KEY' in new)
ck('permanent recovery section 5','5  RECOVER PERMANENT KEY' in new)
ck('second-copy button no longer rendered','permanentRecovery.addView(permanentSecondCopyButton);' not in new)
ck('second-copy handler retained','beginSecondPermanentCopy()' in new and 'SAVE_SECOND_PERMANENT_BACKUP' in new)
ck('manual USB Dropbox note', 'Copy the SAME encrypted backup to USB and Dropbox;' in new)
ck('task create/recover tabs','Button createTab = button("CREATE KEY"' in new and 'Button recoverTab = button("RECOVER KEY"' in new)
ck('accessible 44dp navigation tabs','keyTabs.addView(createTab, new LinearLayout.LayoutParams(0, dp(44), 1f))' in new and 'keyTabs.addView(recoverTab, new LinearLayout.LayoutParams(0, dp(44), 1f))' in new)
ck('tabs avoid long-screen scrolling','scroll.smoothScrollTo(0, 0)' in new and 'permanentRecovery.setVisibility(View.VISIBLE)' in new and 'security.setVisibility(View.GONE)' in new)
ck('preserve protected key creation', 'KeyCreator.makePermanentEncryptedBackup(name, keyPass, backupPass)' in new)
ck('preserve protected key recovery','KeyCreator.recoverPermanentBackup(envelope, backupPass, keyPass,' in new)
ck('preserve offline updater','lab04Updater.chooseApk()' in new)
ck('preserve 44dp button', 'b.setMinHeight(dp(44));' in new)
ck('no secret logging','System.out.println(signingPass)' not in new and 'Log.d(' not in new)
try:ui.prepare_v2_main_activity(new)
except ui.SourceHold:ck('no duplicate application',True)
else:ck('no duplicate application',False)
try:ui.prepare_v2_main_activity(fixture.replace('lab04Updater.chooseApk()', 'brokenUpdater()'))
except ui.SourceHold:ck('missing update handler fails closed',True)
else:ck('missing update handler fails closed',False)
try:ui.prepare_v2_main_activity(fixture.replace('            makeCollapsible(storage, true);',''))
except ui.SourceHold:ck('missing folder ending fails closed',True)
else:ck('missing folder ending fails closed',False)
with tempfile.TemporaryDirectory() as temp:
    dst=Path(temp)/'stage'
    recipe.stage_permanent_code(dst)
    builder=(dst/'build_keygen_permanent.py').read_text()
    ck('14 pinned source members',len(recipe.PERMANENT_FILES)==14)
    ck('v2.3 patch pinned in bundle',modpath.name in recipe.PERMANENT_FILES)
    ck('v2.2 patch absent','GPOS_KeyGen_v2_2_AutoPasswords_SlimRename_SourcePatch.py' not in recipe.PERMANENT_FILES)
    ck('actual builder imports correct module','from GPOS_KeyGen_v2_3_CompactRecovery_SourcePatch import prepare_v2_main_activity, SourceHold' in builder)
    ck('original source ID preserved',"APP_ID='com.gpos.keymakerlab.permanent'" in builder)
    ck('APK version code higher','.replace(\'android:versionCode="4"\',\'android:versionCode="2"\')' in builder)
    ck('real updater class preserved',(dst/'overlay/java/com/gpos/keymakerlab/Lab04OfflineUpdater.java').is_file())
    updater=(dst/'overlay/java/com/gpos/keymakerlab/Lab04OfflineUpdater.java').read_text()
    ck('updater status brand consistent','Allow installs from Key Generator' in updater and 'verified Key Generator update' in updater and 'Key Maker' not in updater)
    ck('update button existing wiring','button.setOnClickListener(v -> chooseApk())' in updater and 'activity.startActivityForResult(picker, PICK_APK)' in updater)
    ck('Android package installer preserved','PackageInstaller.SessionParams.MODE_FULL_INSTALL' in updater and 'verifySignerAndVersion(candidate)' in updater)
    ck('real update policy preserved',(dst/'overlay/java/com/gpos/keymakerlab/Lab04UpdatePolicy.java').is_file())
    ck('build checks same signer','GPOSKEY1_EXISTING_CERT_REQUIRED' in builder)
    ck('new APK staged unsigned','GPOS_KeyGen_PERMANENT_v2_UNSIGNED.apk' in builder)
    ck('original immutable file pins retained', 'SOURCE_PIN_FAIL:' in builder)
    ck('no hidden signer generation','keytool -genkey' not in builder)
    proc=subprocess.run([sys.executable,str(dst/'build_keygen_permanent.py'),'--help'],capture_output=True,text=True,cwd=dst,timeout=15)
    ck('real builder imports successfully',proc.returncode==0 and '--project' in proc.stdout)
    javap=dst/'overlay/java/com/gpos/keymakerlab/Lab04UpdatePolicy.java'
    testdir=Path(temp)/'test';testpkg=testdir/'com/gpos/keymakerlab';testpkg.mkdir(parents=True)
    shutil.copy(javap,testpkg/'Lab04UpdatePolicy.java')
    (testpkg/'TestPolicy.java').write_text('''package com.gpos.keymakerlab;
public class TestPolicy {
  static int count=0;
  static void ok(boolean expectPass,String a,String b,long v1,long v2,byte[][] c1,byte[][] c2) {
    boolean passed=false;
    try{Lab04UpdatePolicy.requireSameSignerNewer(a,b,v1,v2,c1,c2);passed=true;}
    catch(SecurityException e) {passed=false;}
    if(passed!=expectPass) throw new RuntimeException("BAD_POLICY_CASE:"+count);
    count++;
  }
  public static void main(String[] args){
    byte[][] a={{1,2,3}};byte[][] b={{1,2,4}};
    ok(true,"pkg","pkg",1,2,a,a);
    ok(false,"pkg","other",1,2,a,a);
    ok(false,"pkg","pkg",1,1,a,a);
    ok(false,"pkg","pkg",2,1,a,a);
    ok(false,"pkg","pkg",1,2,a,b);
    ok(false,"pkg","pkg",1,2,null,a);
    ok(false,"pkg","pkg",1,2,a,new byte[][]{{1,2,3},{4}});
    ok(false,"pkg","pkg",1,2,a,new byte[][]{});
    System.out.println("GPOS_SAME_SIGNER_UPDATE_POLICY_PASS="+count);
  }
}''')
    q=subprocess.run(['javac',str(testpkg/'Lab04UpdatePolicy.java'),str(testpkg/'TestPolicy.java')],capture_output=True,text=True)
    ck('Java update policy compiled',q.returncode==0)
    q=subprocess.run(['java','-cp',str(testdir),'com.gpos.keymakerlab.TestPolicy'],capture_output=True,text=True)
    ck('update policy eight cases',q.returncode==0 and 'PASS=8' in q.stdout)
    # SecureRandom actual method extracted from the transformed Java text.
    method=new.split('    private static String generateDistinct24()',1)[1].split('    private LinearLayout section(',1)[0]
    (testdir/'GenTest.java').write_text('''import java.util.*;public class GenTest {
      private static String generateDistinct24()'''+method+'''
      public static void main(String[] z){Set<String> vals=new HashSet<>();
      for(int i=0;i<1000;i++){String p=generateDistinct24();
      if(p.length()!=24||!p.matches("[A-Za-z2-9]{24}")||!vals.add(p))throw new IllegalStateException("DUPLICATE_OR_BAD");}
      System.out.println("GPOS_GENERATOR_1000_PASS");}}
''')
    q=subprocess.run(['javac',str(testdir/'GenTest.java')],capture_output=True,text=True)
    ck('generator Java compiled',q.returncode==0)
    q=subprocess.run(['java','-cp',str(testdir),'GenTest'],capture_output=True,text=True)
    ck('1000 generated 24-character outputs',q.returncode==0 and 'GPOS_GENERATOR_1000_PASS' in q.stdout)
print('LOCAL_SOURCE_AND_JAVA_CHECKS',len(checks),'PASS')
print('UI_PATCH_SHA256',hashlib.sha256(modpath.read_bytes()).hexdigest())
print('RECIPE_SHA256',hashlib.sha256(recipepath.read_bytes()).hexdigest())
