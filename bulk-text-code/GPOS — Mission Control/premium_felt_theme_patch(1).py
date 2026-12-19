#!/usr/bin/env python3
"""GPOS Key Maker: post-LAB06 source-only *visual* palette patch.

Only invoke on an existing, separately copied/qualified LAB06 MainActivity.java.
This does not build/install an Android APK, activate permanent creation, or sign keys.
No writes to protected originals. STOP on unknown source or guard changes.
"""
from __future__ import annotations
import hashlib
from pathlib import Path

class ThemeHold(Exception):
    pass

# Dobby/Plastic Surgeon: exact anchors taken from the original public MainActivity
# recovered read-only from existing GPOS KeyGen source delivery (29 Oct 2026).
# Marge final direction: dark billiard-felt green, warm subdued gold, old icon retained.
PALETTE = (
    ('    private int BG = Color.rgb(19, 24, 32);', '    private int BG = Color.rgb(12, 34, 27);'),
    ('    private int PANEL = Color.rgb(32, 41, 53);', '    private int PANEL = Color.rgb(23, 54, 42);'),
    ('    private int WHITE = Color.rgb(235, 240, 246);', '    private int WHITE = Color.rgb(245, 239, 221);'),
    ('    private int MUTED = Color.rgb(165, 179, 193);', '    private int MUTED = Color.rgb(180, 202, 184);'),
    ('    private int ACCENT = Color.rgb(242, 167, 73);', '    private int ACCENT = Color.rgb(224, 177, 93);'),
    ('            BG = Color.rgb(16, 25, 34);', '            BG = Color.rgb(10, 39, 30);'),
    ('            PANEL = Color.rgb(32, 47, 59);', '            PANEL = Color.rgb(20, 57, 43);'),
    ('            WHITE = Color.rgb(245, 239, 222);', '            WHITE = Color.rgb(248, 242, 222);'),
    ('            MUTED = Color.rgb(171, 187, 194);', '            MUTED = Color.rgb(188, 206, 186);'),
    ('            ACCENT = Color.rgb(244, 184, 92);', '            ACCENT = Color.rgb(231, 184, 99);'),
    ('                    new int[]{ Color.rgb(41, 56, 67), BG, Color.rgb(12, 20, 30) }));',
     '                    new int[]{ Color.rgb(31, 72, 53), BG, Color.rgb(7, 29, 22) }));'),
    ('            bg.setColors(new int[]{Color.rgb(42, 59, 72), PANEL, Color.rgb(26, 39, 51)});',
     '            bg.setColors(new int[]{Color.rgb(35, 78, 56), PANEL, Color.rgb(14, 43, 33)});'),
    ('            bg.setStroke(dp(1), Color.rgb(86, 105, 116));',
     '            bg.setStroke(dp(1), Color.rgb(112, 132, 91));'),
    ('            drawable.setColors(new int[]{Color.rgb(255, 222, 153), ACCENT, Color.rgb(204, 126, 47)});',
     '            drawable.setColors(new int[]{Color.rgb(249, 221, 157), ACCENT, Color.rgb(162, 113, 47)});'),
    ('            drawable.setStroke(dp(1), Color.rgb(244, 203, 133));',
     '            drawable.setStroke(dp(1), Color.rgb(237, 198, 118));'),
)

# These are required *existing* LAB06 hard gates, not new signing logic.
GUARDS = (
    'LAB06_PERMANENT_CREATION_APPROVED = false;',
    'if (!LAB06_PERMANENT_CREATION_APPROVED)',
    'if (!LAB06_PERMANENT_CREATION_APPROVED || !PERMANENT_UI_ENABLED)',
    'KeyCreator.makeTemporaryKey(name, pass)',
    'KeyCreator.makePermanentEncryptedBackup(name, keyPass, backupPass)',
    'KeyCreator.recoverPermanentBackup(envelope, backupPass, keyPass,',
    'lab04Updater.chooseApk()',
)


def patch(text: str) -> str:
    if 'package com.gpos.keymakerlab;' not in text:
        raise ThemeHold('WRONG_ANDROID_APPLICATION')
    if any(g not in text for g in GUARDS):
        raise ThemeHold('LAB06_GUARD_OR_PROTECTED_METHOD_MISSING')
    if 'section(page, "6  PERMANENT KEY • ENCRYPTED BACKUP")' in text:
        raise ThemeHold('DUPLICATE_CREATION_PANEL_PRESENT')
    out=text
    for old,new in PALETTE:
        count=out.count(old)
        if count != 1:
            raise ThemeHold(f'PALETTE_SOURCE_DRIFT count={count} anchor={old[:55]}')
        out=out.replace(old,new,1)
    if out == text:
        raise ThemeHold('NO_VISUAL_DELTA')
    for g in GUARDS:
        if text.count(g) != out.count(g):
            raise ThemeHold('GUARD_DRIFT')
    # The ONLY changes allowed are these exact 15 color/swatches lines.
    old_lines=text.splitlines(keepends=True)
    new_lines=out.splitlines(keepends=True)
    if len(old_lines)!=len(new_lines):
        raise ThemeHold('LINE_STRUCTURE_DRIFT')
    changed=[(a,b) for a,b in zip(old_lines,new_lines) if a!=b]
    if len(changed)!=len(PALETTE) or set(changed)!=set((a+'\n',b+'\n') for a,b in PALETTE):
        raise ThemeHold('UNAUTHORIZED_NON_COLOR_CHANGE')
    return out


def stage_copy(source: Path, destination: Path) -> dict:
    if source.is_symlink() or not source.is_file():raise ThemeHold('SOURCE_MISSING_OR_SYMLINK')
    if destination.exists() or destination.is_symlink():raise ThemeHold('DESTINATION_EXISTS_NO_OVERWRITE')
    original=source.read_text(encoding='utf-8')
    new=patch(original)
    destination.parent.mkdir(parents=True,exist_ok=True)
    destination.write_text(new, encoding='utf-8')
    return {'status':'SOURCE_ONLY_NOT_APK', 'changed_palette_lines':len(PALETTE),
            'source_sha256':hashlib.sha256(original.encode()).hexdigest(),
            'candidate_sha256':hashlib.sha256(new.encode()).hexdigest(),
            'original_untouched':True,'permanent_creation_approved':False,
            'installer_approved':False}
