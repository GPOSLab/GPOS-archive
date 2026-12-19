#!/data/data/com.termux/files/usr/bin/bash
set -eu

PROJECT="$HOME/GPOS/Projects/GPOSMediaPlayer"
DOWNLOADS="$HOME/storage/downloads"
TMP_BASE="$HOME/.gpos_media_track_sync_base_20261002.py"
TMP_TEST="$HOME/.gpos_media_track_sync_selftest_20261002.py"
STAGE="$DOWNLOADS/GPOS-Media-Player-Track-Sync-Fix.apk"

if command -v python >/dev/null 2>&1; then PY=python
elif command -v python3 >/dev/null 2>&1; then PY=python3
else echo "🔴 PYTHON_MISSING"; exit 127
fi

if [ ! -d "$PROJECT" ]; then echo "🔴 PROJECT_NOT_FOUND $PROJECT"; exit 66; fi
mkdir -p "$DOWNLOADS"

cat > "$TMP_BASE" <<'GPOS_BASE_PATCH'
#!/usr/bin/env python3
"""
GPOS Media Player — track/audio synchronization repair
Target: exact live Grandma source inspected 2026-10-02.

What it fixes:
- Do not advance title/currentIndex/playlist highlight merely because a new track was requested.
- Treat libVLC MediaPlayer.Event.Playing for the newly loaded media generation as the commit point.
- Keep widget/notification metadata on the previously confirmed track while the next track is LOADING.

Safety:
- Exact-anchor assertions: aborts if source drifted.
- Creates .before backups before modifying source.
- Atomic writes.
- No network access, no shell execution, no installer actions.
"""

from pathlib import Path
import shutil
import sys
import hashlib
import os

PROJECT = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
SRC = PROJECT / "src/com/gpos/mediaplayer"
BACKUP = PROJECT / ".gpos-patches/20261002_track_sync"

FILES = {
    "PlaybackController.java": SRC / "PlaybackController.java",
    "MainActivity.java": SRC / "MainActivity.java",
    "MediaControlService.java": SRC / "MediaControlService.java",
}

def replace_once(text, old, new, label):
    count = text.count(old)
    if count != 1:
        raise RuntimeError(f"{label}: expected exactly 1 anchor, found {count}. No changes written.")
    return text.replace(old, new, 1)

def atomic_write(path: Path, text: str):
    tmp = path.with_suffix(path.suffix + ".gpos_tmp")
    tmp.write_text(text, encoding="utf-8")
    os.replace(tmp, path)

def sha256(path: Path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

for name, path in FILES.items():
    if not path.is_file():
        raise SystemExit(f"Missing target: {path}")

# Read everything before making any write.
pc = FILES["PlaybackController.java"].read_text(encoding="utf-8")
ma = FILES["MainActivity.java"].read_text(encoding="utf-8")
ms = FILES["MediaControlService.java"].read_text(encoding="utf-8")

# ---------- PlaybackController ----------
pc2 = replace_once(
    pc,
    "    private final boolean audioTrackOutputOk;",
    """    private final boolean audioTrackOutputOk;
    private volatile long mediaGeneration;
    private volatile long confirmedGeneration = -1L;""",
    "PlaybackController fields",
)

pc2 = replace_once(
    pc2,
    """        player = new MediaPlayer(libVLC);
        audioTrackOutputOk = player.setAudioOutput("android_audiotrack");""",
    """        player = new MediaPlayer(libVLC);
        player.setEventListener(event -> {
            if (event.type == MediaPlayer.Event.Playing) {
                confirmedGeneration = mediaGeneration;
            }
        });
        audioTrackOutputOk = player.setAudioOutput("android_audiotrack");""",
    "PlaybackController Playing listener",
)

pc2 = replace_once(
    pc2,
    """    public void load(AssetFileDescriptor descriptor) {
        unload();
        currentDescriptor = descriptor;
        Media media = new Media(libVLC, descriptor);
        media.setHWDecoderEnabled(true, false);
        player.setMedia(media);
        media.release();
        applyEqualizer();
    }""",
    """    public long load(AssetFileDescriptor descriptor) {
        unload();
        currentDescriptor = descriptor;
        Media media = new Media(libVLC, descriptor);
        media.setHWDecoderEnabled(true, false);
        player.setMedia(media);
        media.release();
        applyEqualizer();
        return mediaGeneration;
    }""",
    "PlaybackController load generation",
)

pc2 = replace_once(
    pc2,
    "    public boolean hasMedia() { return player.hasMedia(); }",
    """    public long getMediaGeneration() { return mediaGeneration; }
    public long getConfirmedGeneration() { return confirmedGeneration; }
    public boolean isCurrentMediaConfirmed() {
        return player.hasMedia() && confirmedGeneration == mediaGeneration;
    }

    public boolean hasMedia() { return player.hasMedia(); }""",
    "PlaybackController generation accessors",
)

pc2 = replace_once(
    pc2,
    """    public void unload() {
        try { if (player.hasMedia()) player.stop(); } catch (Exception ignored) {}
        closeDescriptor();
    }""",
    """    public void unload() {
        mediaGeneration++;
        confirmedGeneration = -1L;
        try { if (player.hasMedia()) player.stop(); } catch (Exception ignored) {}
        closeDescriptor();
    }""",
    "PlaybackController unload invalidation",
)

# ---------- MainActivity ----------
ma2 = replace_once(
    ma,
    """    private int currentIndex = -1;
    private int selectedIndex = -1;""",
    """    private int currentIndex = -1;
    private int selectedIndex = -1;
    private int pendingIndex = -1;
    private long pendingGeneration = -1L;""",
    "MainActivity pending fields",
)

ma2 = replace_once(
    ma2,
    """    private void playAction() {
        if (testFile != null) {""",
    """    private void playAction() {
        if (pendingIndex >= 0) {
            playback.play();
            setStatus("LOADING");
            return;
        }
        if (testFile != null) {""",
    "MainActivity pending play action",
)

old_main_playindex = """    private void playIndex(int index) {
        if (index < 0 || index >= queue.size()) return;
        TrackItem item = queue.get(index);
        try {
            AssetFileDescriptor afd = getContentResolver().openAssetFileDescriptor(item.uri, "r");
            if (afd == null) throw new IllegalStateException("No descriptor");
            testFile = null;
            playback.load(afd);
            prepared = true;
            currentIndex = index;
            selectedIndex = index;
            expectedPlaying = true;
            endHandled = false;
            trackText.setText(item.name);
            miniTrackText.setText(item.name);
            resetTimeUi();
            playback.play();
            setStatus("PLAYING");
            refreshQueue();
            queueList.smoothScrollToPosition(index);
            miniQueueList.smoothScrollToPosition(index);
        } catch (Exception e) {
            prepared = false;
            setStatus("LOAD FAILED");
            Toast.makeText(this, "Could not play this track.", Toast.LENGTH_SHORT).show();
        }
    }"""

new_main_playindex = """    private void playIndex(int index) {
        if (index < 0 || index >= queue.size()) return;
        TrackItem item = queue.get(index);
        try {
            AssetFileDescriptor afd = getContentResolver().openAssetFileDescriptor(item.uri, "r");
            if (afd == null) throw new IllegalStateException("No descriptor");
            testFile = null;
            pendingIndex = index;
            selectedIndex = index;
            pendingGeneration = playback.load(afd);
            prepared = true;
            expectedPlaying = false;
            endHandled = false;
            setStatus("LOADING");
            refreshQueue();
            playback.play();
        } catch (Exception e) {
            pendingIndex = -1;
            pendingGeneration = -1L;
            selectedIndex = currentIndex;
            prepared = false;
            setStatus("LOAD FAILED");
            refreshQueue();
            Toast.makeText(this, "Could not play this track.", Toast.LENGTH_SHORT).show();
        }
    }

    private void commitPendingTrackIfReady() {
        if (pendingIndex < 0) return;
        if (!playback.isPlaying()) return;
        if (playback.getConfirmedGeneration() != pendingGeneration) return;
        if (pendingIndex >= queue.size()) {
            pendingIndex = -1;
            pendingGeneration = -1L;
            return;
        }

        int confirmedIndex = pendingIndex;
        TrackItem item = queue.get(confirmedIndex);
        currentIndex = confirmedIndex;
        selectedIndex = confirmedIndex;
        pendingIndex = -1;
        pendingGeneration = -1L;
        expectedPlaying = true;
        endHandled = false;
        trackText.setText(item.name);
        miniTrackText.setText(item.name);
        resetTimeUi();
        setStatus("PLAYING");
        refreshQueue();
        queueList.smoothScrollToPosition(confirmedIndex);
        miniQueueList.smoothScrollToPosition(confirmedIndex);
    }"""

ma2 = replace_once(ma2, old_main_playindex, new_main_playindex, "MainActivity playIndex")

ma2 = replace_once(
    ma2,
    """    private void stopAction() {
        if (playback.hasMedia()) playback.stop();
        expectedPlaying = false;""",
    """    private void stopAction() {
        if (playback.hasMedia()) playback.stop();
        pendingIndex = -1;
        pendingGeneration = -1L;
        expectedPlaying = false;""",
    "MainActivity stop clears pending",
)

ma2 = replace_once(
    ma2,
    """        currentIndex = -1;
        selectedIndex = -1;
        prepared = false;""",
    """        currentIndex = -1;
        selectedIndex = -1;
        pendingIndex = -1;
        pendingGeneration = -1L;
        prepared = false;""",
    "MainActivity clear queue pending",
)

ma2 = replace_once(
    ma2,
    """            currentIndex = -1;
            playback.unload();""",
    """            currentIndex = -1;
            pendingIndex = -1;
            pendingGeneration = -1L;
            playback.unload();""",
    "MainActivity test-mode pending reset",
)

ma2 = replace_once(
    ma2,
    """    private void tick() {
        updatePlaybackUi();
        handler.postDelayed(ticker, 250);
    }""",
    """    private void tick() {
        commitPendingTrackIfReady();
        updatePlaybackUi();
        handler.postDelayed(ticker, 250);
    }""",
    "MainActivity tick confirmation",
)

ma2 = replace_once(
    ma2,
    """    private void updatePlaybackUi() {
        if (!playback.hasMedia()) return;""",
    """    private void updatePlaybackUi() {
        if (pendingIndex >= 0) return;
        if (!playback.hasMedia()) return;""",
    "MainActivity freeze transition UI",
)

ma2 = replace_once(
    ma2,
    """            if (expectedPlaying && !endHandled && time > 0 && time >= Math.max(0, length - 350)) {""",
    """            if (expectedPlaying && !endHandled && !playback.isPlaying() &&
                time > 0 && time >= Math.max(0, length - 350)) {""",
    "MainActivity wait for actual audio stop before end transition",
)

# ---------- MediaControlService ----------
ms2 = replace_once(
    ms,
    """    private boolean foreground;
    private boolean endHandled;""",
    """    private boolean foreground;
    private boolean endHandled;
    private int pendingIndex = -1;
    private String pendingName;
    private long pendingGeneration = -1L;""",
    "MediaControlService pending fields",
)

old_service_playindex = """    private void playIndex(int index) {
        SharedPreferences q = queuePrefs();
        int count = q.getInt("count", 0);
        if (index < 0 || index >= count) return;

        String uriText = q.getString("uri_" + index, null);
        String name = q.getString("name_" + index, "Track");
        if (uriText == null) return;

        try {
            AssetFileDescriptor afd =
                getContentResolver().openAssetFileDescriptor(Uri.parse(uriText), "r");
            if (afd == null) throw new IllegalStateException("No descriptor");
            playback.load(afd);
            playback.play();
            lastStatus = "PLAYING";
            endHandled = false;

            widgetPrefs().edit()
                .putInt(PlayerWidgetProvider.KEY_CURRENT_INDEX, index)
                .putString(PlayerWidgetProvider.KEY_TRACK, name)
                .putString(PlayerWidgetProvider.KEY_STATUS, "PLAYING")
                .putBoolean(PlayerWidgetProvider.KEY_PLAYING, true)
                .putBoolean(PlayerWidgetProvider.KEY_ACTIVE, true)
                .apply();

            publishQueueSnapshot(index);
        } catch (Exception e) {
            lastStatus = "LOAD FAILED";
        }
    }"""

new_service_playindex = """    private void playIndex(int index) {
        SharedPreferences q = queuePrefs();
        int count = q.getInt("count", 0);
        if (index < 0 || index >= count) return;

        String uriText = q.getString("uri_" + index, null);
        String name = q.getString("name_" + index, "Track");
        if (uriText == null) return;

        try {
            AssetFileDescriptor afd =
                getContentResolver().openAssetFileDescriptor(Uri.parse(uriText), "r");
            if (afd == null) throw new IllegalStateException("No descriptor");
            pendingIndex = index;
            pendingName = name;
            pendingGeneration = playback.load(afd);
            lastStatus = "LOADING";
            endHandled = false;
            playback.play();
        } catch (Exception e) {
            pendingIndex = -1;
            pendingName = null;
            pendingGeneration = -1L;
            lastStatus = "LOAD FAILED";
        }
    }

    private boolean commitPendingTrackIfReady() {
        if (pendingIndex < 0) return false;
        if (!playback.isPlaying()) return false;
        if (playback.getConfirmedGeneration() != pendingGeneration) return false;

        int index = pendingIndex;
        String name = pendingName == null ? "Track" : pendingName;
        pendingIndex = -1;
        pendingName = null;
        pendingGeneration = -1L;
        lastStatus = "PLAYING";
        endHandled = false;

        widgetPrefs().edit()
            .putInt(PlayerWidgetProvider.KEY_CURRENT_INDEX, index)
            .putString(PlayerWidgetProvider.KEY_TRACK, name)
            .putString(PlayerWidgetProvider.KEY_STATUS, "PLAYING")
            .putBoolean(PlayerWidgetProvider.KEY_PLAYING, true)
            .putBoolean(PlayerWidgetProvider.KEY_ACTIVE, true)
            .apply();

        publishQueueSnapshot(index);
        return true;
    }"""

ms2 = replace_once(ms2, old_service_playindex, new_service_playindex, "MediaControlService playIndex")

ms2 = replace_once(
    ms2,
    """    private void play() {
        if (!playback.hasMedia()) {""",
    """    private void play() {
        if (pendingIndex >= 0) {
            playback.play();
            lastStatus = "LOADING";
            return;
        }
        if (!playback.hasMedia()) {""",
    "MediaControlService pending play",
)

ms2 = replace_once(
    ms2,
    """    private void stop() {
        if (playback.hasMedia()) playback.stop();
        lastStatus = "STOPPED";
        endHandled = false;
    }""",
    """    private void stop() {
        if (playback.hasMedia()) playback.stop();
        pendingIndex = -1;
        pendingName = null;
        pendingGeneration = -1L;
        lastStatus = "STOPPED";
        endHandled = false;
    }""",
    "MediaControlService stop pending",
)

ms2 = replace_once(
    ms2,
    """        if (playback.isPlaying()) {
            lastStatus = "PLAYING";
            endHandled = false;
        } else if ("PLAYING".equals(lastStatus) && length > 0 &&
                   time >= Math.max(0L, length - 500L) && !endHandled) {""",
    """        if (pendingIndex >= 0) {
            commitPendingTrackIfReady();
            if (pendingIndex >= 0) lastStatus = "LOADING";
        } else if (playback.isPlaying()) {
            lastStatus = "PLAYING";
            endHandled = false;
        } else if ("PLAYING".equals(lastStatus) && length > 0 &&
                   time >= Math.max(0L, length - 500L) && !endHandled) {""",
    "MediaControlService tick confirmation",
)

ms2 = replace_once(
    ms2,
    """        boolean playing = playback.isPlaying();
        String status = playing ? "PLAYING" : lastStatus;""",
    """        boolean playing = playback.isPlaying();
        String status = pendingIndex >= 0 ? "LOADING" : (playing ? "PLAYING" : lastStatus);""",
    "MediaControlService updateAll loading truth",
)

ms2 = replace_once(
    ms2,
    """        String status = playback.isPlaying() ? "PLAYING" :
            p.getString(PlayerWidgetProvider.KEY_STATUS, lastStatus);""",
    """        String status = pendingIndex >= 0 ? "LOADING" :
            (playback.isPlaying() ? "PLAYING" :
             p.getString(PlayerWidgetProvider.KEY_STATUS, lastStatus));""",
    "MediaControlService notification loading truth",
)

# Final sanity checks before *any* write.
checks = [
    ("PlaybackController Playing generation", "confirmedGeneration = mediaGeneration;" in pc2),
    ("MainActivity no immediate currentIndex assignment in playIndex",
     "currentIndex = index;\n            selectedIndex = index;\n            expectedPlaying = true;" not in ma2),
    ("MainActivity confirmation gate",
     "playback.getConfirmedGeneration() != pendingGeneration" in ma2),
    ("Service confirmation gate",
     "playback.getConfirmedGeneration() != pendingGeneration" in ms2),
    ("MainActivity end transition waits for audio engine",
     "expectedPlaying && !endHandled && !playback.isPlaying()" in ma2),
]
bad = [name for name, ok in checks if not ok]
if bad:
    raise SystemExit("Sanity check failed: " + ", ".join(bad))

# Back up exact original bytes before modifying live source.
BACKUP.mkdir(parents=True, exist_ok=True)
for name, path in FILES.items():
    backup = BACKUP / (name + ".before")
    if not backup.exists():
        shutil.copy2(path, backup)

# Atomic writes.
atomic_write(FILES["PlaybackController.java"], pc2)
atomic_write(FILES["MainActivity.java"], ma2)
atomic_write(FILES["MediaControlService.java"], ms2)

print("GPOS_MEDIA_PLAYER_TRACK_SYNC_PATCH_OK")
for name, path in FILES.items():
    print(f"{name}: {sha256(path)}")
print(f"Backups: {BACKUP}")

GPOS_BASE_PATCH

cat > "$TMP_TEST" <<'GPOS_SELFTEST_PATCH'
#!/usr/bin/env python3
from pathlib import Path
import os, sys

PROJECT = Path(sys.argv[1] if len(sys.argv) > 1 else '.').resolve()
PC = PROJECT / 'src/com/gpos/mediaplayer/PlaybackController.java'
MA = PROJECT / 'src/com/gpos/mediaplayer/MainActivity.java'

def replace_once(text, old, new, label):
    c = text.count(old)
    if c != 1:
        raise RuntimeError(f"{label}: expected exactly 1 anchor, found {c}")
    return text.replace(old, new, 1)

def atomic_write(path, text):
    tmp = path.with_suffix(path.suffix + '.gpos_tmp')
    tmp.write_text(text, encoding='utf-8')
    os.replace(tmp, path)

pc = PC.read_text(encoding='utf-8')
ma = MA.read_text(encoding='utf-8')

if 'EXTRA_TRACK_SYNC_TEST' in ma and 'GPOS-Media-TrackSync-' in ma:
    print('GPOS_TRACK_SYNC_SELFTEST_HOOK_ALREADY_PRESENT')
    raise SystemExit(0)

pc2 = replace_once(pc,
'''    public void loadFile(File file) {
        unload();
        Media media = new Media(libVLC, Uri.fromFile(file));
        media.setHWDecoderEnabled(true, false);
        player.setMedia(media);
        media.release();
        applyEqualizer();
    }''',
'''    public long loadFile(File file) {
        unload();
        Media media = new Media(libVLC, Uri.fromFile(file));
        media.setHWDecoderEnabled(true, false);
        player.setMedia(media);
        media.release();
        applyEqualizer();
        return mediaGeneration;
    }''',
'PlaybackController loadFile generation')

ma2 = replace_once(ma,
'import android.content.ClipData;\nimport android.content.Intent;',
'import android.content.ClipData;\nimport android.content.ContentValues;\nimport android.content.Intent;',
'MainActivity ContentValues import')
ma2 = replace_once(ma2,
'import android.os.Build;\nimport android.os.Handler;',
'import android.os.Build;\nimport android.os.Environment;\nimport android.os.Handler;',
'MainActivity Environment import')
ma2 = replace_once(ma2,
'import android.provider.OpenableColumns;',
'import android.provider.OpenableColumns;\nimport android.provider.MediaStore;',
'MainActivity MediaStore import')
ma2 = replace_once(ma2,
'import java.io.File;\nimport java.lang.ref.WeakReference;',
'import java.io.File;\nimport java.io.FileInputStream;\nimport java.io.FileOutputStream;\nimport java.io.OutputStream;\nimport java.lang.ref.WeakReference;',
'MainActivity IO imports')
ma2 = replace_once(ma2,
'import java.util.Random;',
'import java.util.Random;\nimport java.nio.charset.StandardCharsets;',
'MainActivity charset import')

ma2 = replace_once(ma2,
'    private static final String EXTRA_TEST_MODE = "gpos_test_mode";',
'    private static final String EXTRA_TEST_MODE = "gpos_test_mode";\n    private static final String EXTRA_TRACK_SYNC_TEST = "gpos_track_sync_test";',
'MainActivity selftest extra')

ma2 = replace_once(ma2,
'''    private File testFile;
    private int lastWidgetSecond = -1;''',
'''    private File testFile;
    private int lastWidgetSecond = -1;
    private boolean suppressQueuePersistence;
    private boolean trackSyncSelfTestRunning;
    private ArrayList<TrackItem> trackSyncSavedQueue;
    private int trackSyncSavedCurrent = -1;
    private int trackSyncSavedSelected = -1;
    private String trackSyncSavedTrack = "No track selected";''',
'MainActivity selftest fields')

ma2 = replace_once(ma2,
'''        restoreQueueFromPrefs();
        restoreRuntimeStateFromPrefs();
        handleTestIntent(getIntent());
        handleWidgetLaunchIntent(getIntent());''',
'''        restoreQueueFromPrefs();
        restoreRuntimeStateFromPrefs();
        handleTestIntent(getIntent());
        handleTrackSyncTestIntent(getIntent());
        handleWidgetLaunchIntent(getIntent());''',
'MainActivity onCreate selftest hook')

ma2 = replace_once(ma2,
'''        setIntent(intent);
        handleTestIntent(intent);
        handleWidgetLaunchIntent(intent);''',
'''        setIntent(intent);
        handleTestIntent(intent);
        handleTrackSyncTestIntent(intent);
        handleWidgetLaunchIntent(intent);''',
'MainActivity onNewIntent selftest hook')

old_play = '''            AssetFileDescriptor afd = getContentResolver().openAssetFileDescriptor(item.uri, "r");
            if (afd == null) throw new IllegalStateException("No descriptor");
            testFile = null;
            pendingIndex = index;
            selectedIndex = index;
            pendingGeneration = playback.load(afd);'''
new_play = '''            testFile = null;
            pendingIndex = index;
            selectedIndex = index;
            if ("file".equals(item.uri.getScheme())) {
                String path = item.uri.getPath();
                if (path == null) throw new IllegalStateException("No file path");
                pendingGeneration = playback.loadFile(new File(path));
            } else {
                AssetFileDescriptor afd = getContentResolver().openAssetFileDescriptor(item.uri, "r");
                if (afd == null) throw new IllegalStateException("No descriptor");
                pendingGeneration = playback.load(afd);
            }'''
ma2 = replace_once(ma2, old_play, new_play, 'MainActivity file selftest media path')

ma2 = replace_once(ma2,
'''    private void saveQueueToPrefs() {
        android.content.SharedPreferences.Editor e =''',
'''    private void saveQueueToPrefs() {
        if (suppressQueuePersistence) return;
        android.content.SharedPreferences.Editor e =''',
'MainActivity selftest queue persistence guard')

anchor = '''    private void pickFiles() {
        Intent intent = new Intent(Intent.ACTION_OPEN_DOCUMENT);'''
methods = r'''    private void handleTrackSyncTestIntent(Intent intent) {
        if (intent == null || !intent.getBooleanExtra(EXTRA_TRACK_SYNC_TEST, false)) return;
        intent.removeExtra(EXTRA_TRACK_SYNC_TEST);
        showFull();
        if (trackSyncSelfTestRunning) return;
        handler.postDelayed(this::startTrackSyncSelfTest, 200L);
    }

    private void startTrackSyncSelfTest() {
        if (trackSyncSelfTestRunning) return;
        try {
            trackSyncSelfTestRunning = true;
            trackSyncSavedQueue = new ArrayList<>(queue);
            trackSyncSavedCurrent = currentIndex;
            trackSyncSavedSelected = selectedIndex;
            trackSyncSavedTrack = trackText.getText() == null ? "No track selected" : trackText.getText().toString();
            suppressQueuePersistence = true;

            File seed = TestAudio.createSilentWav(getCacheDir());
            File a = new File(getCacheDir(), "gpos_track_sync_a.wav");
            File b = new File(getCacheDir(), "gpos_track_sync_b.wav");
            copyTrackSyncFile(seed, a);
            copyTrackSyncFile(seed, b);

            playback.unload();
            queue.clear();
            queue.add(new TrackItem(Uri.fromFile(a), "GPOS SYNC A"));
            queue.add(new TrackItem(Uri.fromFile(b), "GPOS SYNC B"));
            currentIndex = -1;
            selectedIndex = -1;
            pendingIndex = -1;
            pendingGeneration = -1L;
            prepared = false;
            expectedPlaying = false;
            endHandled = false;
            refreshQueue();
            playIndex(0);
            waitForTrackSyncA(System.currentTimeMillis() + 8000L);
        } catch (Exception e) {
            finishTrackSyncSelfTest(false, "setup=" + e.getClass().getSimpleName());
        }
    }

    private void waitForTrackSyncA(long deadline) {
        if (!trackSyncSelfTestRunning) return;
        if (currentIndex == 0 && pendingIndex < 0 && playback.isPlaying() && playback.isCurrentMediaConfirmed()) {
            String titleA = trackText.getText() == null ? "" : trackText.getText().toString();
            if (!"GPOS SYNC A".equals(titleA)) {
                finishTrackSyncSelfTest(false, "phaseA_title=" + titleA);
                return;
            }
            long generationA = playback.getConfirmedGeneration();
            playIndex(1);

            String titleDuringSwitch = trackText.getText() == null ? "" : trackText.getText().toString();
            String statusDuringSwitch = statusText.getText() == null ? "" : statusText.getText().toString();
            boolean heldOldTruth = currentIndex == 0 && pendingIndex == 1 &&
                "GPOS SYNC A".equals(titleDuringSwitch) && "LOADING".equals(statusDuringSwitch);
            long generationB = pendingGeneration;
            if (!heldOldTruth) {
                finishTrackSyncSelfTest(false,
                    "early_commit index=" + currentIndex + " pending=" + pendingIndex +
                    " title=" + titleDuringSwitch + " status=" + statusDuringSwitch);
                return;
            }
            if (generationB == generationA) {
                finishTrackSyncSelfTest(false, "generation_not_advanced=" + generationB);
                return;
            }
            waitForTrackSyncB(System.currentTimeMillis() + 8000L, generationA, generationB);
            return;
        }
        if (System.currentTimeMillis() >= deadline) {
            finishTrackSyncSelfTest(false,
                "phaseA_timeout current=" + currentIndex + " pending=" + pendingIndex +
                " playing=" + playback.isPlaying() +
                " gen=" + playback.getMediaGeneration() +
                " confirmed=" + playback.getConfirmedGeneration());
            return;
        }
        handler.postDelayed(() -> waitForTrackSyncA(deadline), 50L);
    }

    private void waitForTrackSyncB(long deadline, long generationA, long generationB) {
        if (!trackSyncSelfTestRunning) return;
        if (currentIndex == 1 && pendingIndex < 0 && playback.isPlaying() && playback.isCurrentMediaConfirmed()) {
            String titleB = trackText.getText() == null ? "" : trackText.getText().toString();
            long confirmed = playback.getConfirmedGeneration();
            boolean ok = "GPOS SYNC B".equals(titleB) && confirmed == generationB && generationB != generationA;
            finishTrackSyncSelfTest(ok,
                "A=" + generationA + " B=" + generationB + " confirmed=" + confirmed + " title=" + titleB);
            return;
        }
        if (System.currentTimeMillis() >= deadline) {
            finishTrackSyncSelfTest(false,
                "phaseB_timeout current=" + currentIndex + " pending=" + pendingIndex +
                " playing=" + playback.isPlaying() +
                " requested=" + generationB +
                " confirmed=" + playback.getConfirmedGeneration());
            return;
        }
        handler.postDelayed(() -> waitForTrackSyncB(deadline, generationA, generationB), 50L);
    }

    private void finishTrackSyncSelfTest(boolean pass, String detail) {
        if (!trackSyncSelfTestRunning) return;
        trackSyncSelfTestRunning = false;
        try { playback.stop(); } catch (Exception ignored) { }
        try { playback.unload(); } catch (Exception ignored) { }

        String result = pass ? "PASS" : "FAIL";
        String body = "GPOS_MEDIA_TRACK_SYNC_TEST=" + result + "\n" +
            "DETAIL=" + detail + "\n" +
            "TIME_MS=" + System.currentTimeMillis() + "\n";
        writeTrackSyncReceipt(body);

        queue.clear();
        if (trackSyncSavedQueue != null) queue.addAll(trackSyncSavedQueue);
        currentIndex = trackSyncSavedCurrent;
        selectedIndex = trackSyncSavedSelected;
        pendingIndex = -1;
        pendingGeneration = -1L;
        prepared = false;
        expectedPlaying = false;
        endHandled = false;
        suppressQueuePersistence = false;
        refreshQueue();
        trackText.setText(trackSyncSavedTrack);
        miniTrackText.setText(trackSyncSavedTrack);
        resetTimeUi();
        setStatus(pass ? "SYNC TEST PASS" : "SYNC TEST FAIL");
    }

    private void copyTrackSyncFile(File source, File target) throws Exception {
        try (FileInputStream in = new FileInputStream(source);
             FileOutputStream out = new FileOutputStream(target, false)) {
            byte[] buffer = new byte[8192];
            int n;
            while ((n = in.read(buffer)) >= 0) {
                if (n > 0) out.write(buffer, 0, n);
            }
            out.flush();
        }
    }

    private void writeTrackSyncReceipt(String body) {
        try {
            String name = "GPOS-Media-TrackSync-" + System.currentTimeMillis() + ".txt";
            if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.Q) {
                ContentValues values = new ContentValues();
                values.put(MediaStore.MediaColumns.DISPLAY_NAME, name);
                values.put(MediaStore.MediaColumns.MIME_TYPE, "text/plain");
                values.put(MediaStore.MediaColumns.RELATIVE_PATH, Environment.DIRECTORY_DOWNLOADS);
                Uri uri = getContentResolver().insert(MediaStore.Downloads.EXTERNAL_CONTENT_URI, values);
                if (uri == null) throw new IllegalStateException("receipt insert failed");
                try (OutputStream out = getContentResolver().openOutputStream(uri, "w")) {
                    if (out == null) throw new IllegalStateException("receipt stream failed");
                    out.write(body.getBytes(StandardCharsets.UTF_8));
                    out.flush();
                }
            } else {
                File dir = Environment.getExternalStoragePublicDirectory(Environment.DIRECTORY_DOWNLOADS);
                if (!dir.exists() && !dir.mkdirs()) throw new IllegalStateException("receipt dir failed");
                try (FileOutputStream out = new FileOutputStream(new File(dir, name), false)) {
                    out.write(body.getBytes(StandardCharsets.UTF_8));
                    out.flush();
                }
            }
        } catch (Exception e) {
            setStatus("SYNC RECEIPT FAIL");
        }
    }

'''
ma2 = replace_once(ma2, anchor, methods + anchor, 'MainActivity selftest methods')

required = [
    'EXTRA_TRACK_SYNC_TEST',
    'waitForTrackSyncA(',
    'heldOldTruth',
    'playback.getConfirmedGeneration()',
    'GPOS-Media-TrackSync-',
    'if (suppressQueuePersistence) return;',
]
missing = [x for x in required if x not in ma2]
if missing:
    raise SystemExit('Selftest sanity failed: ' + ', '.join(missing))

atomic_write(PC, pc2)
atomic_write(MA, ma2)
print('GPOS_MEDIA_PLAYER_TRACK_SYNC_SELFTEST_HOOK_OK')

GPOS_SELFTEST_PATCH

if grep -q 'confirmedGeneration' "$PROJECT/src/com/gpos/mediaplayer/PlaybackController.java" && \
   grep -q 'pendingGeneration' "$PROJECT/src/com/gpos/mediaplayer/MainActivity.java"; then
  echo "🟢 BASE_FIX_ALREADY_PRESENT"
else
  "$PY" "$TMP_BASE" "$PROJECT"
fi

if grep -q 'EXTRA_TRACK_SYNC_TEST' "$PROJECT/src/com/gpos/mediaplayer/MainActivity.java"; then
  echo "🟢 SELFTEST_HOOK_ALREADY_PRESENT"
else
  "$PY" "$TMP_TEST" "$PROJECT"
fi

rm -f "$TMP_BASE" "$TMP_TEST"

echo "🟡 BUILDING"
if [ -f "$PROJECT/build-media-player.sh" ]; then
  (cd "$PROJECT" && bash ./build-media-player.sh)
elif [ -x "$PROJECT/gradlew" ]; then
  (cd "$PROJECT" && ./gradlew assembleDebug)
elif command -v gradle >/dev/null 2>&1; then
  (cd "$PROJECT" && gradle assembleDebug)
else
  echo "🔴 NO_BUILD_ROUTE"
  exit 127
fi

APK=""
for ROOT in "$HOME/GPOS/APKs/GPOSMediaPlayer" "$PROJECT/build"; do
  if [ -d "$ROOT" ]; then
    CANDIDATE="$(find "$ROOT" -type f -name '*.apk' -print 2>/dev/null | while read -r f; do printf '%s\t%s\n' "$(date -r "$f" +%s 2>/dev/null || echo 0)" "$f"; done | sort -nr | head -n 1 | cut -f2-)"
    if [ -n "$CANDIDATE" ]; then APK="$CANDIDATE"; break; fi
  fi
done

if [ -z "$APK" ] || [ ! -f "$APK" ]; then echo "🔴 APK_NOT_FOUND_AFTER_BUILD"; exit 66; fi
if command -v apksigner >/dev/null 2>&1; then
  apksigner verify "$APK" >/dev/null
  echo "🟢 APK_SIGNATURE_OK"
fi
cp -f "$APK" "$STAGE"
sync
printf 'APK_SHA256='
sha256sum "$STAGE" | awk '{print $1}'

echo "🟡 ANDROID_INSTALL_GATE"
if command -v termux-open >/dev/null 2>&1; then
  termux-open --view --content-type application/vnd.android.package-archive "$STAGE" >/dev/null 2>&1 || true
else
  echo "🔴 TERMUX_OPEN_MISSING"
  exit 127
fi

echo "Approve the Android update, return to Termux, then press Enter. The test itself is automatic."
read -r _

rm -f "$DOWNLOADS"/GPOS-Media-TrackSync-*.txt 2>/dev/null || true
AM="/system/bin/am"
if [ ! -x "$AM" ]; then AM="$(command -v am 2>/dev/null || true)"; fi
if [ -z "$AM" ]; then echo "🔴 AM_MISSING"; exit 127; fi

"$AM" start -W -n com.gpos.mediaplayer/.MainActivity --ez gpos_track_sync_test true >/dev/null 2>&1 || {
  echo "🔴 SELFTEST_LAUNCH_FAILED"; exit 70;
}

echo "🟡 SELFTEST_RUNNING"
RECEIPT=""
i=0
while [ "$i" -lt 160 ]; do
  RECEIPT="$(ls -1t "$DOWNLOADS"/GPOS-Media-TrackSync-*.txt 2>/dev/null | head -n 1 || true)"
  if [ -n "$RECEIPT" ] && [ -s "$RECEIPT" ]; then break; fi
  sleep 0.25
  i=$((i+1))
done

if [ -z "$RECEIPT" ] || [ ! -s "$RECEIPT" ]; then
  echo "🔴 SELFTEST_NO_RECEIPT"
  exit 71
fi

cat "$RECEIPT"
if grep -q '^GPOS_MEDIA_TRACK_SYNC_TEST=PASS$' "$RECEIPT"; then
  echo "🟢 GPOS_MEDIA_TRACK_SYNC_RUNTIME_GREEN"
  exit 0
fi

echo "🔴 GPOS_MEDIA_TRACK_SYNC_RUNTIME_FAIL"
exit 72
