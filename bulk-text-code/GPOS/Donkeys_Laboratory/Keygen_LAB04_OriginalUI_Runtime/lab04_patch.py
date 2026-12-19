"""Pocket Bakery / Key Generator v4: patch only disposable source workspace.

Unmodified complete Key Generator v3 must have passed 22 exact source pins first.
Never touches the source checkout, phone installation, or real signing keys.
"""
from pathlib import Path
from xml.etree import ElementTree as ET
import hashlib

class PatchRefused(Exception): pass

def once(s,old,new,label):
    hits=s.count(old)
    if hits!=1:raise PatchRefused('LAB04_EXACT_ANCHOR_REFUSED: '+label+' ('+str(hits)+')')
    return s.replace(old,new,1)

def apply_lab04(root,manifest,res,src):
    a=src/'main/com/gpos/keymakerlab/MainActivity.java'
    if not a.is_file():raise PatchRefused('VERIFIED_V3_ACTIVITY_MISSING')
    content=a.read_text(encoding='utf-8')
    content=once(content,'private static final boolean PERMANENT_UI_ENABLED = false;',
        'private static final boolean PERMANENT_UI_ENABLED =\n'
        '            BuildConfig.DEBUG && "lab04".equals(BuildConfig.FLAVOR);', 'debug-only permanent UI')
    content=once(content,'? "Android v0.3 DONKEY  •  Accessible Golden Key"',
        '? (PERMANENT_UI_ENABLED\n'
        '                    ? "Android v0.4 PERMANENT LAB  •  v3 preserved"\n'
        '                    : "Android v0.3 DONKEY  •  Accessible Golden Key")', 'v4 header')
    original='        app.addView(label("The name becomes your key\'s identifying alias.", 12, MUTED, false));'
    content=once(content,original,original+'\n'
        '        if (PERMANENT_UI_ENABLED) app.addView(label(\n'
        '                "LAB04 TEST: Two independent verified backups required before any real release.",\n'
        '                12, Color.rgb(137, 218, 193), true));','custody notice')
    old='''                    runOnUiThread(() -> setStatus("ENCRYPTED COPY SAVED AND REOPENED • " +
                            backup.alias + "\\nCertificate SHA-256:\\n" +
                            backup.certificateSha256 + "\\nEncrypted document SHA-256:\\n" +
                            proof.encryptedDocumentSha256 +
                            "\\nStill requires independent second backup and Owner acceptance.", false));'''
    new='''                    runOnUiThread(() -> {
                        if (!isFinishing() && !isDestroyed() && PERMANENT_UI_ENABLED) {
                            // Public identity pins only; never store passwords or key bytes.
                            permanentReopenAliasField.setText(backup.alias);
                            permanentReopenFingerprintField.setText(backup.certificateSha256);
                        }
                        setStatus("ENCRYPTED COPY SAVED AND REOPENED • " +
                                backup.alias + "\\nCertificate SHA-256:\\n" +
                                backup.certificateSha256 + "\\nEncrypted document SHA-256:\\n" +
                                proof.encryptedDocumentSha256 +
                                "\\nStill requires independent second backup and Owner acceptance.", false);
                    });'''
    content=once(content,old,new,'public identity handoff')
    # Existing button stays in its ORIGINAL section; LAB04 alone connects its offline update-check flow.
    update_anchor='        if (v2) {\n            updates.setOnClickListener(v -> setStatus(v3 ? "v0.3 UX Donkey lab only. No automatic update is published." : "Already v0.2. No further Donkey update is published.", false));\n        } else {'
    update_replacement='        if (PERMANENT_UI_ENABLED) {\n            lab04Updater = new Lab04OfflineUpdater(this, status, updates);\n            updates.setOnClickListener(v -> lab04Updater.chooseApk());\n        } else if (v2) {\n            updates.setOnClickListener(v -> setStatus(v3 ? "v0.3 UX Donkey lab only. No automatic update is published." : "Already v0.2. No further Donkey update is published.", false));\n        } else {'
    content=once(content,update_anchor,update_replacement,'original update button lab04-only connection')
    content=once(content,
        '    private KeyCreator.PermanentBackup pendingPermanentBackup;',
        '    private Lab04OfflineUpdater lab04Updater;\n    private KeyCreator.PermanentBackup pendingPermanentBackup;'.replace('\\n','\n'),
        'LAB04 updater private field')
    result_anchor='        super.onActivityResult(requestCode, resultCode, data);'
    content=once(content,result_anchor,result_anchor+'\n'
        '        if (PERMANENT_UI_ENABLED && requestCode == Lab04OfflineUpdater.PICK_APK) {\n'
        '            if (lab04Updater != null) lab04Updater.onPicked(resultCode, data);\n'
        '            return;\n'
        '        }','SAF update result')
    update_class=Path(root)/'overlay/java/com/gpos/keymakerlab/Lab04OfflineUpdater.java'
    if not update_class.is_file():raise PatchRefused('LAB04_UPDATER_SOURCE_MISSING')
    updst=Path(src)/'main/com/gpos/keymakerlab/Lab04OfflineUpdater.java'
    if updst.exists():raise PatchRefused('LAB04_UPDATER_COLLISION')
    updst.write_bytes(update_class.read_bytes())
    policy=Path(root)/'overlay/java/com/gpos/keymakerlab/Lab04UpdatePolicy.java'
    if not policy.is_file():raise PatchRefused('LAB04_UPDATE_POLICY_MISSING')
    policy_dst=Path(src)/'main/com/gpos/keymakerlab/Lab04UpdatePolicy.java'
    if policy_dst.exists():raise PatchRefused('LAB04_UPDATE_POLICY_COLLISION')
    policy_dst.write_bytes(policy.read_bytes())
    required=('KeyCreator.makePermanentEncryptedBackup(name, keyPass, backupPass)',
              'KeyCreator.recoverPermanentBackup(envelope, backupPass, keyPass,',
              'DonkeyEncryptedDocumentTransport.saveThenVerify(',
              'SAVE_SECOND_PERMANENT_BACKUP','PERMANENT_UI_ENABLED &&')
    for code in required[:-1]:
        if code not in content:raise PatchRefused('KEYGEN_PERMANENT_FLOW_MISSING: '+code)
    a.write_text(content,encoding='utf-8')
    image=Path(root)/'overlay/app/src/lab04/res/drawable/gpos_gold_key_icon.xml'
    ET.parse(image)
    protected=Path(root)/'protected_original/gpos_gold_key_icon.xml'
    if image.read_bytes()!=protected.read_bytes():
        raise PatchRefused('APPROVED_ICON_CHANGED')
    destination=Path(res)/'drawable/gpos_gold_key_icon.xml'
    destination.write_bytes(image.read_bytes())
    ET.parse(destination)
    manifest_string=Path(manifest).read_text(encoding='utf-8')
    if 'package="com.gpos.keymakerlab.permtrial"' not in manifest_string or 'android:versionCode="4"' not in manifest_string:
        raise PatchRefused('LAB04_MANIFEST_IDENTITY_MISMATCH')
    return hashlib.sha256(a.read_bytes()).hexdigest()
