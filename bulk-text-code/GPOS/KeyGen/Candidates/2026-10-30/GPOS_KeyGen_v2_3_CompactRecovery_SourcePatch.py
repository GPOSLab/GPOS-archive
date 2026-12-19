"""GPOS KeyGen v2.2 polished UI source-only candidate — preserves installed v1 and source.

Run only on the isolated, fully assembled *v1 permanent* MainActivity.java
AFTER the existing Lil Baker LAB04, compact, LAB06, felt and Owner-approved
permanent flag/copy transformations. Does not sign, install or export secrets.

This source patch does not itself authorize a v2 build, update or release.
"""
import hashlib
from pathlib import Path

class SourceHold(RuntimeError):
    pass


def replace_once(src, old, new, name):
    matches = src.count(old)
    if matches != 1:
        raise SourceHold(f'{name}: EXPECT_ONE_FOUND_{matches}')
    return src.replace(old, new, 1)


def prepare_v2_main_activity(src):
    if not isinstance(src, str):
        raise SourceHold('NOT_JAVA_SOURCE')
    pins = (
        'private static final boolean PERMANENT_UI_ENABLED = true;',
        'private static final boolean LAB06_PERMANENT_CREATION_APPROVED = true;',
        'KeyCreator.makePermanentEncryptedBackup(name, keyPass, backupPass)',
        'KeyCreator.recoverPermanentBackup(envelope, backupPass, keyPass,',
        'lab04Updater.chooseApk()',
        'GPOS Key Generator  •  Permanent v1',
    )
    if any(s not in src for s in pins):
        raise SourceHold('NOT_ASSEMBLED_PERMANENT_V1_OR_SECURITY_FLOW_MISSING')
    if 'generateDistinct24' in src or 'GENERATE TWO SECURE PASSWORDS' in src:
        raise SourceHold('ALREADY_PATCHED_NO_DUPLICATION')
    original=src
    # Source already uses one shared create button and exactly four password
    # widgets in permanent mode. Keep all key and backup code untouched.
    old = '''        permanentBackupFields.setVisibility(View.GONE);
        security.addView(permanentBackupFields);
        security.addView(label("The cryptographic key is generated locally by the app, not typed manually.", 12, MUTED, false));'''
    new = '''        permanentBackupFields.setVisibility(View.GONE);
        security.addView(permanentBackupFields);
        // Optional assistance: Owner may still type first credentials manually.
        // Never log, send, persist or copy these passwords automatically.
        final Button autoPasswords = button("GENERATE TWO SECURE PASSWORDS", ACCENT, BG);
        autoPasswords.setMinHeight(dp(44));
        autoPasswords.setVisibility(View.GONE);
        security.addView(autoPasswords);
        autoPasswords.setOnClickListener(v -> {
            if (permanentBackupFields.getVisibility() != View.VISIBLE) return;
            final String signingPass = generateDistinct24();
            String backupPass = generateDistinct24();
            while (backupPass.equals(signingPass)) backupPass = generateDistinct24();
            passwordField.setText(signingPass);
            confirmField.setText(signingPass);
            permanentArchiveField.setText(backupPass);
            permanentArchiveConfirmField.setText(backupPass);
            setStatus("Two different passwords filled. Save them separately before creating the key.", false);
        });
        security.addView(label("Signing key is generated locally. Protect both passwords and independent encrypted backups.", 11, MUTED, false));'''
    src = replace_once(src, old, new, 'PASSWORD_GENERATOR_INSERT')
    src = replace_once(src, '''            permanentBackupFields.setVisibility(View.VISIBLE);
            createButton.setText("CREATE PERMANENT KEY");''', '''            permanentBackupFields.setVisibility(View.VISIBLE);
            autoPasswords.setVisibility(View.VISIBLE);
            createButton.setText("CREATE PERMANENT KEY");''', 'PERMANENT_TOGGLE')
    src = replace_once(src, '''            permanentBackupFields.setVisibility(View.GONE);
            createButton.setText("CREATE TEMPORARY KEY");''', '''            permanentBackupFields.setVisibility(View.GONE);
            autoPasswords.setVisibility(View.GONE);
            createButton.setText("CREATE TEMPORARY KEY");''', 'TEMPORARY_TOGGLE')
    # Reuse existing Java class and methods; no new Activity, permission or manifest.
    src = replace_once(src,
       '    private LinearLayout section(LinearLayout page, String heading) {',
       '''    private static String generateDistinct24() {
        final String alphabet = "ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz23456789";
        final java.security.SecureRandom rng = new java.security.SecureRandom();
        char[] symbols = new char[24];
        for (int i = 0; i < symbols.length; i++)
            symbols[i] = alphabet.charAt(rng.nextInt(alphabet.length()));
        return new String(symbols);
    }

    private LinearLayout section(LinearLayout page, String heading) {''',
       'SECURE_GENERATOR_METHOD')
    # Further space savings, not smaller usable touch areas.
    src = replace_once(src,
         'page.setPadding(dp(12), dp(13), dp(12), dp(16));',
         'page.setPadding(dp(10), dp(10), dp(10), dp(12));', 'PAGE_SPACING')
    src = replace_once(src,
         'panel.setPadding(dp(11), dp(8), dp(11), dp(9));',
         'panel.setPadding(dp(11), dp(6), dp(11), dp(7));', 'CARD_SPACING')
    src = replace_once(src,
         'lp.bottomMargin = dp(7);\n        page.addView(panel, lp);',
         'lp.bottomMargin = dp(4);\n        page.addView(panel, lp);', 'CARD_GAP')
    src = replace_once(src,
         'hp.bottomMargin = dp(5);',
         'hp.bottomMargin = dp(3);', 'SECTION_HEAD_GAP')
    src = replace_once(src,
         'b.setMinHeight(dp(44));\n        b.setPadding(dp(9), dp(4), dp(9), dp(4));',
         'b.setMinHeight(dp(44));\n        b.setPadding(dp(8), dp(2), dp(8), dp(2));', 'SLIM_BUTTONS')
    # Existing 44dp minimum and 44dp eye controls remain unchanged.
    if src == original:
        raise SourceHold('NO_CHANGE')
    if any(marker not in src for marker in pins):
        raise SourceHold('PROTECTED_CODE_REMOVED')
    # Exact copies of the visible existing UI text; do not change signing logic.
    src = replace_once(src, '✦  GPOS KEY MAKER', '✦  GPOS KEY GENERATOR', 'PRODUCT_TITLE_GOLD')
    src = replace_once(src, '🔑  GPOS KEY MAKER', '🔑  GPOS KEY GENERATOR', 'PRODUCT_TITLE_FALLBACK')
    src = replace_once(src, 'SETTINGS  •  KEY MAKER', 'SETTINGS  •  KEY GENERATOR', 'SETTINGS_HEADING')
    src = replace_once(src, 'G P O S   /   K E Y   W O R K S H O P   •   O F F L I N E',
                        'LOCAL KEY WORKSHOP  •  OFFLINE', 'HEADER_SECONDARY_LINE')
    src = replace_once(src, 'Key Maker settings', 'Key Generator settings', 'SETTINGS_ACCESSIBILITY')
    src = replace_once(src, 'GPOS Key Generator  •  Permanent v1',
                        'Permanent v2  •  Offline', 'VISIBLE_PRODUCT_VERSION')
    src = replace_once(src, 'Version 1.0 • permanent-key workshop',
                        'Version 2.0 • permanent-key workshop', 'SETTINGS_PRODUCT_VERSION')
    src = replace_once(src, 'The name becomes your key\'s identifying alias.',
                        'Name used to identify this app\'s key.', 'APP_HELPER_CONCISE')
    src = replace_once(src, 'Temporary = LAB only. Permanent requires independently verified backups.',
                        'Temporary: test only. Permanent: verified backups required.', 'MODE_HELPER_CONCISE')
    src = replace_once(src, 'Encrypted permanent backup: separate password (24+).',
                        'Separate backup password (24+).', 'BACKUP_HELPER_CONCISE')
    src = replace_once(src, 'RECOVER SAVED TEST KEY', 'RECOVER SAVED TEMPORARY KEY', 'TEMP_RECOVERY_SECTION_HEADING')
    src = replace_once(src, 'REOPEN SAVED TEST KEY', 'REOPEN TEMPORARY KEY', 'TEMP_RECOVERY_BUTTON')
    src = replace_once(src, 'RECOVER PINNED PERMANENT SIGNER', 'RECOVER PERMANENT KEY', 'PERMANENT_RECOVERY_HEADING')
    src = replace_once(src, 'VERIFY RECOVERED PERMANENT SIGNER', 'VERIFY PERMANENT KEY', 'PERMANENT_RECOVERY_BUTTON')
    src = replace_once(src, 'SAVE VERIFIED SECOND ENCRYPTED COPY', 'SAVE SECOND ENCRYPTED COPY', 'SECOND_COPY_BUTTON')
    # S8 header: preserve accessible settings 48dp and prevent long title clipping.
    src = replace_once(src, 'v2 ? 20 : 20, v2 ? ACCENT : WHITE, true);',
                        'v2 ? 18 : 18, v2 ? ACCENT : WHITE, true);', 'SLIM_HEADER_FONT')
    src = replace_once(src, 'page.setPadding(dp(10), dp(10), dp(10), dp(12));',
                        'page.setPadding(dp(10), dp(8), dp(10), dp(10));', 'PAGE_VERTICAL_TIGHTEN')
    src = replace_once(src, 'panel.setPadding(dp(11), dp(6), dp(11), dp(7));',
                        'panel.setPadding(dp(10), dp(5), dp(10), dp(6));', 'PANEL_VERTICAL_TIGHTEN')
    src = replace_once(src, 'hp.bottomMargin = dp(3);',
                        'hp.bottomMargin = dp(2);', 'HEADING_TO_CONTENT_TIGHTEN')
    src = replace_once(src, 'lp.bottomMargin = dp(4);\n        page.addView(panel, lp);',
                        'lp.bottomMargin = dp(3);\n        page.addView(panel, lp);', 'BETWEEN_CARDS_TIGHTEN')
    # Require all protected creation/restore/update anchors still exist after visual edits.
    for protected in ('KeyCreator.makePermanentEncryptedBackup(name, keyPass, backupPass)',
                      'KeyCreator.recoverPermanentBackup(envelope, backupPass, keyPass,',
                      'lab04Updater.chooseApk()',
                      'private static final boolean LAB06_PERMANENT_CREATION_APPROVED = true;'):
        if protected not in src:
            raise SourceHold('POSTPATCH_PROTECTED_ANCHOR_MISSING')
    return src


def prepare_file(source_path, output_path):
    source_path=Path(source_path);output_path=Path(output_path)
    if source_path.is_symlink() or not source_path.is_file():
        raise SourceHold('STAGED_JAVA_MISSING')
    if output_path.exists() or output_path.is_symlink():
        raise SourceHold('OUTPUT_EXISTS_NO_OVERWRITE')
    text=prepare_v2_main_activity(source_path.read_text(encoding='utf-8'))
    output_path.write_text(text,encoding='utf-8')
    return hashlib.sha256(text.encode('utf-8')).hexdigest()



# v2.3 surgical correction: task-focused navigation and manual backup custody.
# The proven V2.2 source transformation runs first; crypto/storage/update stay intact.
_PREPARE_V2_2 = prepare_v2_main_activity

def prepare_v2_main_activity(src):
    src = _PREPARE_V2_2(src)
    original = src
    # Remove Grandma folder-admin controls from the Key Generator screen only.
    # Do NOT remove the GPOS folder library or alter existing directories.
    a='        if (v3) {\n            LinearLayout storage = section(page, "5  PHONE FOLDERS  •  GRANDMA LAYOUT");'
    z='            makeCollapsible(storage, true);\n        }'
    if src.count(a) != 1 or src.count(z) != 1:
        raise SourceHold('PHONE_FOLDER_SECTION_ANCHOR_DRIFT')
    start=src.index(a);end=src.index(z,start)+len(z)
    removed=src[start:end]
    required=('GposFolderBootstrap.picker()', 'CREATE / VERIFY GPOS FOLDERS',
              'storage.addView(', 'folders.setOnClickListener')
    if not all(x in removed for x in required):
        raise SourceHold('PHONE_FOLDER_SECTION_UNEXPECTED_CONTENT')
    if removed.count('makeCollapsible(storage, true)') != 1:
        raise SourceHold('PHONE_FOLDER_SECTION_NOT_UNIQUE')
    src=src[:start]+'        // KeyGen v2: Grandma folder administration belongs to GPOS system tools.\\n'+src[end:]

    # Fix non-contiguous historical LAB numbers (the former 6 was merged into 3).
    src=replace_once(src, '4  RECOVER SAVED TEMPORARY KEY',
                     '4  RECOVER TEMPORARY KEY', 'TEMP_RECOVERY_NUMBER')
    src=replace_once(src, '7  RECOVER PERMANENT KEY',
                     '5  RECOVER PERMANENT KEY', 'PERMANENT_RECOVERY_NUMBER')

    # User will manually replicate the SAME encrypted backup to USB/Dropbox.
    # Retain old object/callback in protected source, but remove the broken UI control.
    src=replace_once(src,'        permanentRecovery.addView(permanentSecondCopyButton);',
                     '        // Second-copy button intentionally not displayed; Owner uses the original encrypted file.',
                     'SECOND_COPY_UI_REMOVED')
    src=replace_once(src,
                     'Copies must contain the SAME key. Two files do not prove independent custody.',
                     'Copy the SAME encrypted backup to USB and Dropbox; verify each copy before production use.',
                     'BACKUP_CUSTODY_HELPER')

    # One-tap navigation to permanent recovery avoids repeated long-screen scrolling.
    # Uses the already qualified collapsible section and ScrollView; no new Activity.
    src=replace_once(src,
        '        LinearLayout app = section(page, "1  APPLICATION");',
        """        LinearLayout keyTabs = new LinearLayout(this);
        keyTabs.setOrientation(LinearLayout.HORIZONTAL);
        Button createTab = button("CREATE KEY", PANEL, WHITE);
        Button recoverTab = button("RECOVER KEY", PANEL, WHITE);
        keyTabs.addView(createTab, new LinearLayout.LayoutParams(0, dp(44), 1f));
        keyTabs.addView(recoverTab, new LinearLayout.LayoutParams(0, dp(44), 1f));
        page.addView(keyTabs);
        LinearLayout app = section(page, "1  APPLICATION");""",
        'TASK_TABS_CREATE')
    src=replace_once(src,
        '        makeCollapsible(permanentRecovery, true);',
        """        makeCollapsible(permanentRecovery, true);
        // Two task views, one original Activity. Full key/backup/update logic unchanged.
        recovery.setVisibility(View.GONE);
        permanentRecovery.setVisibility(View.GONE);
        createTab.setEnabled(false);
        createTab.setOnClickListener(v -> {
            app.setVisibility(View.VISIBLE);
            kind.setVisibility(View.VISIBLE);
            security.setVisibility(View.VISIBLE);
            createButton.setVisibility(View.VISIBLE);
            recovery.setVisibility(View.GONE);
            permanentRecovery.setVisibility(View.GONE);
            createTab.setEnabled(false);
            recoverTab.setEnabled(true);
            scroll.post(() -> scroll.smoothScrollTo(0, 0));
        });
        recoverTab.setOnClickListener(v -> {
            app.setVisibility(View.GONE);
            kind.setVisibility(View.GONE);
            security.setVisibility(View.GONE);
            createButton.setVisibility(View.GONE);
            recovery.setVisibility(View.VISIBLE);
            permanentRecovery.setVisibility(View.VISIBLE);
            createTab.setEnabled(true);
            recoverTab.setEnabled(false);
            scroll.post(() -> scroll.smoothScrollTo(0, 0));
        });""",
        'TASK_TABS_WIRE')
    # Enforce one live creator, original restore and offline updater callbacks.
    guards=('KeyCreator.makePermanentEncryptedBackup(name, keyPass, backupPass)',
            'KeyCreator.recoverPermanentBackup(envelope, backupPass, keyPass,',
            'lab04Updater.chooseApk()',
            'beginSecondPermanentCopy()', 'SAVE_SECOND_PERMANENT_BACKUP',
            'GENERATE TWO SECURE PASSWORDS',
            'RECOVER KEY', 'RECOVER PERMANENT KEY')
    if any(x not in src for x in guards):
        raise SourceHold('PROTECTED_KEYGEN_FLOW_LOST')
    if 'PHONE FOLDERS  •  GRANDMA LAYOUT' in src or '7  RECOVER ' in src:
        raise SourceHold('LEGACY_UI_VISIBLE')
    if src==original:
        raise SourceHold('NO_CHANGE')
    return src
