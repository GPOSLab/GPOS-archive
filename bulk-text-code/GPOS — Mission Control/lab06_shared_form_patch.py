"""GPOS Key Maker: disposable-child LAB06 shared-mode UI source transformation.

Apply ONLY after existing LAB04 and LAB05 patches in a verified temporary build
workspace. This file never writes protected originals, APKs or device paths.
It does not authorize installing or generating a permanent signing identity.
"""
from pathlib import Path
import hashlib

class SharedFormHold(Exception):
    pass

def replace_once(text, before, after, label):
    hits = text.count(before)
    if hits != 1:
        raise SharedFormHold(f"SHARED_FORM_ANCHOR_HOLD {label} matches={hits}")
    return text.replace(before, after, 1)

RADIO_OLD = '''        createButton = button("CREATE TEMPORARY KEY", ACCENT, BG);
        page.addView(createButton);
        createButton.setOnClickListener(v -> startCreation());
        // The original temporary-key controls remain unchanged until the
        // separate permanent workflow is accepted by the Owner on Android9.
        if (PERMANENT_UI_ENABLED) {
            permanent.setText("Permanent");
            permanent.setTextColor(WHITE);
            permanent.setOnClickListener(v -> {
                temporary.setChecked(false);
                createButton.setEnabled(false);
            });
            temporary.setOnClickListener(v -> {
                permanent.setChecked(false);
                createButton.setEnabled(true);
            });
        }'''

RADIO_NEW = '''        // LAB06: mode selection is visual and always available to review.
        // Authorization to CREATE a durable signer is a separate hard gate.
        // The two modes share their creation area; no second CREATE button.
        final boolean[] permanentMode = {false};
        createButton = button("CREATE TEMPORARY KEY", ACCENT, BG);
        page.addView(createButton);
        permanentCreateButton = createButton;
        createButton.setOnClickListener(v -> {
            if (permanentMode[0]) {
                if (!LAB06_PERMANENT_CREATION_APPROVED || !PERMANENT_UI_ENABLED) {
                    setStatus("OWNER HOLD: permanent creation is not authorized.", true);
                    return;
                }
                beginPermanentCreation();
            } else {
                startCreation();
            }
        });
        // The Permanent selector is enabled for layout REVIEW only.
        // It cannot grant permission to generate a permanent signing key.
        permanent.setEnabled(true);
        permanent.setText("Permanent");
        permanent.setTextColor(WHITE);
        permanent.setOnClickListener(v -> {
            if (!createButton.isEnabled()) {
                permanent.setChecked(false);
                temporary.setChecked(true);
                return;
            }
            permanentMode[0] = true;
            temporary.setChecked(false);
            permanent.setChecked(true);
            passwordField.getText().clear();
            confirmField.getText().clear();
            permanentArchiveField.getText().clear();
            permanentArchiveConfirmField.getText().clear();
            passwordField.setHint("Permanent signing password (24+)");
            confirmField.setHint("Confirm signing password");
            permanentBackupFields.setVisibility(View.VISIBLE);
            createButton.setText("CREATE PERMANENT KEY");
            setStatus("Permanent creation: OWNER HOLD until backup/recovery approval.", false);
        });
        temporary.setOnClickListener(v -> {
            if (!createButton.isEnabled()) {
                temporary.setChecked(false);
                permanent.setChecked(true);
                return;
            }
            permanentMode[0] = false;
            permanent.setChecked(false);
            temporary.setChecked(true);
            passwordField.getText().clear();
            confirmField.getText().clear();
            permanentArchiveField.getText().clear();
            permanentArchiveConfirmField.getText().clear();
            passwordField.setHint("Strong password (12+ characters)");
            confirmField.setHint("Confirm password");
            permanentBackupFields.setVisibility(View.GONE);
            createButton.setText("CREATE TEMPORARY KEY");
            setStatus("Temporary LAB mode. No key created.", false);
        });'''

SECURITY_OLD = '''        passwordField = field(security, "Strong password (12+ characters)", true);
        confirmField = field(security, "Confirm password", true);
        security.addView(label("The password is NOT sent anywhere. The key is created on this phone and saved only where you choose.", 12, MUTED, false));'''

SECURITY_NEW = '''        passwordField = field(security, "Strong password (12+ characters)", true);
        confirmField = field(security, "Confirm password", true);
        // Reuse THESE exact password fields for both modes; no duplicate key
        // entry screens and no second creation button.
        permanentKeyField = passwordField;
        permanentKeyConfirmField = confirmField;
        final LinearLayout permanentBackupFields = new LinearLayout(this);
        permanentBackupFields.setOrientation(LinearLayout.VERTICAL);
        permanentBackupFields.addView(label("Encrypted permanent backup: separate password (24+).", 11, MUTED, false));
        permanentArchiveField = field(permanentBackupFields, "Independent backup password (24+)", true);
        permanentArchiveConfirmField = field(permanentBackupFields, "Confirm backup password", true);
        permanentBackupFields.setVisibility(View.GONE);
        security.addView(permanentBackupFields);
        security.addView(label("The cryptographic key is generated locally by the app, not typed manually.", 12, MUTED, false));'''

# The entire old permanent CREATION panel is removed. Pinned signer recovery
# remains in the separate, already-collapsed section 7, without changing it.
PERMANENT_OLD = '''        // Completely hidden/disabled in the Owner-HOLD source state.
        LinearLayout permanentWorkflow = section(page, "6  PERMANENT KEY • ENCRYPTED BACKUP");
        permanentWorkflow.setVisibility(PERMANENT_UI_ENABLED ? View.VISIBLE : View.GONE);
        permanentWorkflow.addView(label("Use two DIFFERENT 24+ character passwords. Only a GPOSKEY1 encrypted backup is saved; no raw private key is exported.", 12, MUTED, false));
        permanentKeyField = field(permanentWorkflow, "Permanent signing-key password (24+)", true);
        permanentKeyConfirmField = field(permanentWorkflow, "Confirm permanent key password", true);
        permanentArchiveField = field(permanentWorkflow, "Independent backup password (24+)", true);
        permanentArchiveConfirmField = field(permanentWorkflow, "Confirm backup password", true);
        permanentCreateButton = button("CREATE ENCRYPTED PERMANENT BACKUP", ACCENT, BG);
        permanentCreateButton.setEnabled(PERMANENT_UI_ENABLED);
        permanentWorkflow.addView(permanentCreateButton);
        permanentCreateButton.setOnClickListener(v -> beginPermanentCreation());'''

PERMANENT_NEW = '''        // LAB06: Permanent creation is inside the shared Section 3 form above.
        // The separate pinned signer RESTORE controls below remain unchanged.'''


def transform_main_activity(text: str) -> str:
    if 'Android v0.5 COMPACT LAB' not in text or 'LAB04' not in text:
        raise SharedFormHold('LAB05_COMPACT_AND_LAB04_REQUIRED')
    # Fixed anchor ordering; abort instead of guessing on divergent future source.
    text=replace_once(text,
        '    private KeyCreator.PermanentBackup pendingPermanentBackup;',
        '    // LAB06 safety: UI preview NEVER authorizes creation of a production signer.\n'
        '    private static final boolean LAB06_PERMANENT_CREATION_APPROVED = false;\n'
        '    private KeyCreator.PermanentBackup pendingPermanentBackup;',
        'permanent-creation-owner-gate')
    text=replace_once(text,
        '    private void beginPermanentCreation() {\n',
        '    private void beginPermanentCreation() {\n'
        '        if (!LAB06_PERMANENT_CREATION_APPROVED) {\n'
        '            setStatus("OWNER HOLD: permanent creation is not authorized.", true);\n'
        '            return;\n'
        '        }\n',
        'defense-in-depth-permanent-method')
    text=replace_once(text, SECURITY_OLD, SECURITY_NEW, 'shared-password-fields')
    text=replace_once(text, RADIO_OLD, RADIO_NEW, 'mode-change-listeners')
    text=replace_once(text, PERMANENT_OLD, PERMANENT_NEW, 'duplicate-creation-panel')
    # Ensure existing crypto/save flows, offline updater, and restore remain present.
    for retained in ('KeyCreator.makeTemporaryKey(name, pass)',
                     'KeyCreator.makePermanentEncryptedBackup(name, keyPass, backupPass)',
                     'KeyCreator.recoverPermanentBackup(envelope, backupPass, keyPass,',
                     'lab04Updater.chooseApk()',
                     'makeCollapsible(permanentRecovery, true);'):
        if retained not in text:
            raise SharedFormHold('PROTECTED_FLOW_MISSING '+retained)
    if (text.count('LAB06_PERMANENT_CREATION_APPROVED = false;') != 1 or
        'permanent.setEnabled(true);' not in text or
        'if (!LAB06_PERMANENT_CREATION_APPROVED)' not in text):
        raise SharedFormHold('OWNER_GATE_OR_UI_SELECTION_MISSING')
    if 'section(page, "6  PERMANENT KEY • ENCRYPTED BACKUP")' in text:
        raise SharedFormHold('DUPLICATE_PERMANENT_CREATION_PANEL')
    return text


def apply_shared_form(source_root):
    path=Path(source_root)/'main/com/gpos/keymakerlab/MainActivity.java'
    before=path.read_text(encoding='utf-8')
    after=transform_main_activity(before)
    if after==before:
        raise SharedFormHold('NO_CHANGE')
    path.write_text(after,encoding='utf-8')
    return {'before_sha256':hashlib.sha256(before.encode()).hexdigest(),
            'after_sha256':hashlib.sha256(after.encode()).hexdigest()}
