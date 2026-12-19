"""Key Maker isolated compact-UI candidate; applied AFTER original LAB04 patch.
Only the disposable build workspace is modified, never the pinned project.
No Image Creator, no remote signing keys, no installer execution.
"""
from pathlib import Path
import hashlib

class CompactPatchRefused(Exception):
    pass

def once(s, old, new, label):
    n = s.count(old)
    if n != 1:
        raise CompactPatchRefused('COMPACT_ANCHOR_HOLD: %s matches=%s' % (label,n))
    return s.replace(old,new,1)

def apply_compact(src):
    activity = Path(src)/'main/com/gpos/keymakerlab/MainActivity.java'
    before = activity.read_text(encoding='utf-8')
    s = before
    if 'BuildConfig.DEBUG && "lab04".equals(BuildConfig.FLAVOR)' not in s:
        raise CompactPatchRefused('LAB04_REQUIRED_BEFORE_COMPACT')
    # Global, visual-only compact spacing. Preserve all crypto handlers, storage flows and verification.
    s = once(s,'page.setPadding(dp(20), dp(26), dp(20), dp(28));',
             'page.setPadding(dp(12), dp(13), dp(12), dp(16));','page-paddings')
    s = once(s,'v2 ? 24 : 22, v2 ? ACCENT : WHITE, true);',
             'v2 ? 20 : 20, v2 ? ACCENT : WHITE, true);','title-size')
    s = once(s,'        page.addView(title);', '''        // Header control has a 48dp touch target but no opaque button block.
        LinearLayout header = new LinearLayout(this);
        header.setOrientation(LinearLayout.HORIZONTAL);
        header.setGravity(Gravity.CENTER_VERTICAL);
        page.addView(header);
        header.addView(title, new LinearLayout.LayoutParams(0, -2, 1f));
        Button settingsButton = new Button(this);
        settingsButton.setText("⚙");
        settingsButton.setTextSize(21);
        settingsButton.setTextColor(ACCENT);
        settingsButton.setAllCaps(false);
        settingsButton.setBackgroundColor(Color.TRANSPARENT);
        settingsButton.setPadding(0, 0, 0, 0);
        settingsButton.setContentDescription("Key Maker settings");
        header.addView(settingsButton, new LinearLayout.LayoutParams(dp(48), dp(48)));
        LinearLayout settingsPanel = section(page, "SETTINGS  •  KEY MAKER");
        settingsPanel.setVisibility(View.GONE);
        settingsButton.setOnClickListener(v -> settingsPanel.setVisibility(
                settingsPanel.getVisibility() == View.VISIBLE ? View.GONE : View.VISIBLE));''','settings-header')
    s = once(s,'page.addView(label("DONKEY DATA CHECK: " + retainedData, 11, Color.rgb(137, 218, 193), true));',
             'settingsPanel.addView(label("DONKEY DATA CHECK: " + retainedData, 11, Color.rgb(137, 218, 193), true));',
             'data-check-moved')
    s = once(s,'page.addView(space(18));','page.addView(space(7));','top-gap')
    s = once(s,'page.addView(space(12));\n        status = label(', 'page.addView(space(5));\n        status = label(', 'status-gap')
    s = once(s,'''        page.addView(space(14));
        Button updates = button("CHECK FOR UPDATES", PANEL, WHITE);
        page.addView(updates);''', '''        // Every app checks only its own package and signer; no workshop-sized button.
        Button updates = button("CHECK FOR UPDATES", PANEL, WHITE);
        settingsPanel.addView(label("Version 0.5 • compact temporary-signature laboratory", 11, MUTED, false));
        settingsPanel.addView(updates);''', 'move-updates-into-settings')
    s = once(s,'''        page.addView(space(12));
        page.addView(label(v2
                ? "Security: offline key creation • Android 9+ • disposable LAB only."
                : "Security: HTTPS-only signed update checks • Android 9+ • disposable LAB only.",
                11, MUTED, false));''', '''        settingsPanel.addView(label("Updates accept only a strictly newer APK with this app's exact signing certificate.",
                11, MUTED, false));''', 'settings-helper-text')
    s = once(s,'? "Android v0.4 PERMANENT LAB  •  v3 preserved"',
             '? "Android v0.5 COMPACT LAB  •  temporary signer"','v05-marker')
    s = once(s,'            page.addView(space(10));', '            page.addView(space(3));','workshop-gap')
    s = once(s, '        kind.addView(temporary);',
             '        LinearLayout typeRow = new LinearLayout(this);\n        typeRow.setOrientation(LinearLayout.HORIZONTAL);\n        kind.addView(typeRow);\n        temporary.setText("Temporary");\n        typeRow.addView(temporary, new LinearLayout.LayoutParams(0, dp(46), 1f));', 'keytypes-first')
    s = once(s, '        kind.addView(permanent);',
             '        permanent.setText("Permanent");\n        typeRow.addView(permanent, new LinearLayout.LayoutParams(0, dp(46), 1f));', 'keytypes-second')
    s = once(s, 'kind.addView(label("Test keys are NOT safe for final app releases. Permanent signing-key creation requires a verified backup plan.", 12, MUTED, false));',
             'kind.addView(label("Temporary = LAB only. Permanent requires independently verified backups.", 11, MUTED, false));', 'keytypes-help')
    s = once(s, '            permanent.setText("Permanent — independent encrypted backup");',
             '            permanent.setText("Permanent");', 'permanent-choice')
    s = once(s,'''        verifyButton.setOnClickListener(v -> beginReopen());''',
             '''        verifyButton.setOnClickListener(v -> beginReopen());
        makeCollapsible(recovery, true);''','test-recovery-collapse')
    s = once(s,'''            storage.addView(label("GPOS/Downloads is separate from normal phone Downloads. This does not move downloaded files automatically.", 11, MUTED, false));''',
             '''            storage.addView(label("GPOS/Downloads is separate from normal phone Downloads. This does not move downloaded files automatically.", 11, MUTED, false));
            makeCollapsible(storage, true);''', 'folders-collapse')
    s = once(s,'''        permanentRecovery.addView(label("Copies must contain the SAME key. Two files do not prove independent custody.", 12, MUTED, false));''',
             '''        permanentRecovery.addView(label("Copies must contain the SAME key. Two files do not prove independent custody.", 12, MUTED, false));
        makeCollapsible(permanentRecovery, true);''', 'signer-recovery-collapse')
    s = once(s,'''    private LinearLayout section(LinearLayout page, String heading) {''', '''    // Accessible compact collapsible sections; user can always expand recovery or setup.
    private void makeCollapsible(LinearLayout panel, boolean collapsed) {
        if (panel.getChildCount() < 2 || !(panel.getChildAt(0) instanceof TextView))
            throw new IllegalStateException("Collapsible section missing heading or contents");
        TextView head = (TextView) panel.getChildAt(0);
        String original = head.getText().toString();
        LinearLayout contents = new LinearLayout(this);
        contents.setOrientation(LinearLayout.VERTICAL);
        while (panel.getChildCount() > 1) {
            View child = panel.getChildAt(1);
            panel.removeViewAt(1);
            contents.addView(child);
        }
        panel.addView(contents);
        contents.setVisibility(collapsed ? View.GONE : View.VISIBLE);
        head.setMinHeight(dp(44));
        head.setGravity(Gravity.CENTER_VERTICAL);
        head.setClickable(true);
        head.setFocusable(true);
        head.setText((collapsed ? "▸  " : "▾  ") + original);
        head.setContentDescription(original + (collapsed ? ", expand" : ", collapse"));
        head.setOnClickListener(v -> {
            boolean open = contents.getVisibility() != View.VISIBLE;
            contents.setVisibility(open ? View.VISIBLE : View.GONE);
            head.setText((open ? "▾  " : "▸  ") + original);
            head.setContentDescription(original + (open ? ", collapse" : ", expand"));
        });
    }

    private LinearLayout section(LinearLayout page, String heading) {''', 'collapsible-method')
    s = once(s,'panel.setPadding(dp(15), dp(13), dp(15), dp(16));',
             'panel.setPadding(dp(11), dp(8), dp(11), dp(9));','cards-padding')
    s = once(s,'        lp.bottomMargin = dp(12);\n        page.addView(panel, lp);',
             '        lp.bottomMargin = dp(7);\n        page.addView(panel, lp);','cards-gap')
    s = once(s,'        hp.bottomMargin = dp(10);','        hp.bottomMargin = dp(5);','section-header-gap')
    s = once(s,'box.setTextSize(15); box.setSingleLine(true);',
             'box.setTextSize(14); box.setSingleLine(true);','fields-text')
    s = once(s,'LinearLayout.LayoutParams rowParams = new LinearLayout.LayoutParams(-1, dp(56));',
             'LinearLayout.LayoutParams rowParams = new LinearLayout.LayoutParams(-1, dp(46));','password-row-height')
    s = once(s,'            rowParams.bottomMargin = dp(7);',
             '            rowParams.bottomMargin = dp(2);','password-gap')
    s = once(s,'''            Button reveal = button("👁", PANEL, WHITE);
            reveal.setTextSize(18);''', '''            Button reveal = button("👁", PANEL, WHITE);
            reveal.setTextSize(18);
            reveal.setTextColor(Color.rgb(137, 218, 193));
            reveal.setBackgroundColor(Color.TRANSPARENT);
            reveal.setPadding(0, 0, 0, 0);''', 'eye-transparent')
    s = once(s,'LinearLayout.LayoutParams eyeParams = new LinearLayout.LayoutParams(dp(64), dp(56));',
             'LinearLayout.LayoutParams eyeParams = new LinearLayout.LayoutParams(dp(44), dp(46));','eye-size')
    s = once(s,'            eyeParams.leftMargin = dp(6);',
             '            eyeParams.leftMargin = dp(0);','eye-margin')
    s = once(s,'LinearLayout.LayoutParams p = new LinearLayout.LayoutParams(-1, dp(56));',
             'LinearLayout.LayoutParams p = new LinearLayout.LayoutParams(-1, dp(46));','nonpassword-height')
    s = once(s,'            p.bottomMargin = dp(7);',
             '            p.bottomMargin = dp(2);','nonpassword-gap')
    s = once(s,'b.setText(title); b.setTextSize(14); b.setAllCaps(false);',
             'b.setText(title); b.setTextSize(12); b.setAllCaps(false);','button-text')
    s = once(s,'        b.setMinHeight(dp(52));',
             '        b.setMinHeight(dp(44));\n        b.setPadding(dp(9), dp(4), dp(9), dp(4));','button-height')
    if s==before:
        raise CompactPatchRefused('NO_COMPACT_MUTATION')
    activity.write_text(s,encoding='utf-8')
    return hashlib.sha256(s.encode()).hexdigest()
