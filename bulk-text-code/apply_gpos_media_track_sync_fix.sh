#!/data/data/com.termux/files/usr/bin/bash
set -eu

PROJECT="$HOME/GPOS/Projects/GPOSMediaPlayer"
TMP="$HOME/.gpos_media_track_sync_fix_20261002.py"

if command -v python >/dev/null 2>&1; then
  PY=python
elif command -v python3 >/dev/null 2>&1; then
  PY=python3
else
  echo "GPOS_PATCH_HOLD: Python is not installed in Termux."
  exit 127
fi

cat > "$TMP" <<'GPOS_PATCH_PY'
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

GPOS_PATCH_PY

"$PY" "$TMP" "$PROJECT"
rm -f "$TMP"
echo "GPOS_PATCH_LAUNCHER_OK"
