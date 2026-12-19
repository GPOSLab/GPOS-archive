from pathlib import Path
r = Path.home() / 'GPOS/LilBaker/FROGGY_V02_CLEAN/CDUMediaPlayerTEST'
p = r / 'src/com/gpos/mediaplayer/cdu'
a, b = p / 'MainActivity.java', p / 'QueueAdapter.java'
if not all(f.is_file() and not f.is_symlink() for f in (a, b)):
    raise SystemExit('HOLD=SOURCE_NOT_FOUND_OR_UNSAFE')
s, t = a.read_text(), b.read_text()
old_picker = '''    private void pickFiles() {
        Intent intent = new Intent(Intent.ACTION_OPEN_DOCUMENT);
        intent.addCategory(Intent.CATEGORY_OPENABLE);
        intent.setType("audio/*");'''
new_picker = old_picker + '\n        intent.putExtra(Intent.EXTRA_ALLOW_MULTIPLE, true);'
old_row = 'String prefix = current ? "▶ " : "  ";'
if any((s.count(old_picker)!=1, s.count('open.setText("+ SONG");')!=1,
        t.count(old_row)!=1)):
    raise SystemExit('HOLD=SOURCE_MISMATCH_OR_ALREADY_EDITED')
s = s.replace(old_picker, new_picker).replace('open.setText("+ SONG");', 'open.setText("+ SONGS");')
t = t.replace(old_row, 'String prefix = "";')
backup = r.parent / '.GPOS_PRE_SONG_TWEAKS'
if backup.exists() or backup.is_symlink():
    raise SystemExit('HOLD=BACKUP_EXISTS')
backup.mkdir()
(backup / a.name).write_text(a.read_text())
(backup / b.name).write_text(b.read_text())
a.write_text(s)
b.write_text(t)
print('SONG_TWEAKS=PASS; MULTI_PICK=YES; SONG_ARROW=REMOVED; MAIN_PLAY=KEPT')
