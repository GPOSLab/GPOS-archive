#!/data/data/com.termux/files/usr/bin/bash
# GPOS Grandma Folder Perk v1 — fixed, non-destructive Android 9 shared-storage housekeeping.
# Scope: create/verify five owner-facing roots and preserve established GPOS system shelves.
# Destruction allowlist: remove ONLY empty obsolete GPOS/APK (singular) using rmdir.
set -euo pipefail
umask 022

root="$HOME/storage/shared/GPOS"
if [[ ! -d "$root" || -L "$root" ]]; then
  echo "GPOS_FOLDER_HOLD=SHARED_ROOT_MISSING_OR_LINK"
  exit 20
fi

needed=(
  'Applications'
  'Downloads'
  'Test'
  'APKs'
  'APKs/TEST'
  'APKs/RELEASED'
  'APKs/ARCHIVE'
  '_ASSISTANT'
  '_ASSISTANT/TEMP'
  '_ASSISTANT/BUILD_JUNK'
  '_ASSISTANT/DOWNLOAD_CACHE'
  '_ASSISTANT/SCRATCH'
)

# All symlink checks precede any mutation; never follow redirected GPOS destinations.
for rel in "${needed[@]}"; do
  if [[ -L "$root/$rel" ]]; then
    echo "GPOS_FOLDER_HOLD=TARGET_IS_SYMLINK:$rel"
    exit 21
  fi
  if [[ -e "$root/$rel" && ! -d "$root/$rel" ]]; then
    echo "GPOS_FOLDER_HOLD=TARGET_IS_FILE:$rel"
    exit 22
  fi
done

created=0
existing=0
for rel in "${needed[@]}"; do
  target="$root/$rel"
  if [[ -d "$target" ]]; then
    existing=$((existing+1))
  else
    mkdir -- "$target"
    created=$((created+1))
  fi
done

# Legacy one-item APK folder seen Oct 30 must be kept if it has any contents.
legacy='ABSENT'
if [[ -L "$root/APK" ]]; then
  legacy='SYMLINK_KEPT'
elif [[ -d "$root/APK" ]]; then
  if rmdir -- "$root/APK" 2>/dev/null; then
    legacy='EMPTY_REMOVED'
  else
    legacy='KEPT_NONEMPTY_OR_LOCKED'
  fi
elif [[ -e "$root/APK" ]]; then
  legacy='FILE_KEPT'
fi

# Only count direct children; do not expose filenames, private secrets, backup metadata.
for rel in Applications Downloads Test APKs _ASSISTANT; do
  target="$root/$rel"
  count=$(find "$target" -mindepth 1 -maxdepth 1 -print | wc -l)
  printf 'FOLDER=%s DIRECT_ITEMS=%s\n' "$rel" "${count//[[:space:]]/}"
done
printf 'FOLDER_CREATED=%d EXISTING=%d\n' "$created" "$existing"
printf 'OLD_APK=%s\n' "$legacy"
echo 'PROTECTED=BACKUPS,LIBRARY,Builder,Projects,Tools,Tests,installed_apps,keys'
echo 'GPOS_FOLDER_PERK_V1_PASS'
