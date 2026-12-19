"""GPOS KeyGen v2 UI source-only candidate — preserves installed v1 and source.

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
