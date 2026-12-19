#!/data/data/com.termux/files/usr/bin/bash
set -eu

ROOT="$HOME/GPOS/Projects/GrandmaHands/Relay"
CLIENT="$ROOT/bin/relay-client.sh"
CONFIG="$ROOT/config/relay.env"
LOG="$ROOT/logs/relay.log"

mkdir -p "$ROOT"/{bin,config,runtime,state,logs}
mkdir -p "$HOME/GPOS/Builder/APKBuilder" "$HOME/GPOS/APKs/GrandmaHands"

if [ ! -f "$CONFIG" ]; then
  echo "ERROR: relay.env is missing: $CONFIG"
  exit 1
fi

pkill -f '/.gpos-grandma-relay/client.sh' 2>/dev/null || true
pkill -f "$ROOT/bin/relay-client.sh" 2>/dev/null || true
rm -rf "$HOME/.gpos-grandma-relay"

cat > "$CLIENT" <<'CLIENT_EOF'
#!/data/data/com.termux/files/usr/bin/bash
set -u

ROOT="$HOME/GPOS/Projects/GrandmaHands/Relay"
mkdir -p "$ROOT/runtime" "$ROOT/logs"

pkill -f '/.gpos-grandma-relay/client.sh' 2>/dev/null || true

if command -v flock >/dev/null 2>&1; then
  exec 9>"$ROOT/runtime/relay.lock"
  flock -n 9 || exit 0
fi

. "$ROOT/config/relay.env"

safe_rel() {
  case "$1" in
    ""|/*|*..*|*'|'*) return 1 ;;
    Projects/*|Builder/*|APKs/*) return 0 ;;
    *) return 1 ;;
  esac
}

safe_write_rel() {
  case "$1" in
    Projects/GrandmaHands/Relay/*) return 1 ;;
    Projects/*|Builder/*|APKs/*) safe_rel "$1" ;;
    *) return 1 ;;
  esac
}

while true; do
  R="$(curl -fsS --max-time 20 -X POST "$BASE/poll" \
    -H "x-grandma-device: $DEVICE" \
    -H "x-grandma-key: $KEY" 2>/dev/null || true)"

  if [ -n "$R" ]; then
    ID="$(printf '%s' "$R" | cut -f1)"
    A64="$(printf '%s' "$R" | cut -f2-)"
    ACTION="$(printf '%s' "$A64" | base64 -d 2>/dev/null || true)"
    CODE=0

    TYPE="$(printf '%s' "$ACTION" | cut -d'|' -f1)"
    A1="$(printf '%s' "$ACTION" | cut -d'|' -f2)"
    A2="$(printf '%s' "$ACTION" | cut -d'|' -f3-)"

    case "$TYPE" in
      PING)
        OUT="PONG $(date -u +%Y-%m-%dT%H:%M:%SZ)"
        ;;
      RELAY_STATUS)
        OUT="GPOS_GRANDMA_RELAY_CLIENT_V5_OK"
        ;;
      TERMUX_SELFTEST)
        OUT="TERMUX_OK shell=$(command -v sh) curl=$(command -v curl) base64=$(command -v base64)"
        ;;
      DEVICE_INFO)
        PFX="$(printenv PREFIX 2>/dev/null || true)"
        OUT="$(uname -a; printf '\nHOME=%s\nPREFIX=%s' "$HOME" "$PFX")"
        ;;
      GPOS_TREE)
        OUT="$(find "$HOME/GPOS" -maxdepth 4 -print 2>/dev/null | head -n 250)"
        ;;
      APK_LIST)
        OUT="$(find "$HOME/GPOS/APKs" -maxdepth 3 -type f -print 2>/dev/null | head -n 120)"
        ;;
      RELAY_LOG_TAIL)
        OUT="$(tail -n 80 "$ROOT/logs/relay.log" 2>/dev/null || true)"
        ;;
      STORAGE_STATUS)
        OUT="$(df -h "$HOME" 2>/dev/null | head -n 3)"
        ;;
      GPOS_LIST)
        REL="$(printf '%s' "$A1" | base64 -d 2>/dev/null || true)"
        if safe_rel "$REL"; then
          T="$HOME/GPOS/$REL"
          OUT="$(find "$T" -maxdepth 2 -print 2>/dev/null | head -n 250)"
        else
          CODE=64; OUT="BAD_PATH"
        fi
        ;;
      GPOS_READ)
        REL="$(printf '%s' "$A1" | base64 -d 2>/dev/null || true)"
        if safe_rel "$REL"; then
          T="$HOME/GPOS/$REL"
          if [ -f "$T" ]; then
            OUT="$(head -c 180000 "$T")"
          else
            CODE=66; OUT="NOT_FILE"
          fi
        else
          CODE=64; OUT="BAD_PATH"
        fi
        ;;
      GPOS_HASH)
        REL="$(printf '%s' "$A1" | base64 -d 2>/dev/null || true)"
        if safe_rel "$REL"; then
          T="$HOME/GPOS/$REL"
          if [ -f "$T" ]; then
            OUT="$(sha256sum "$T" 2>/dev/null || true)"
          else
            CODE=66; OUT="NOT_FILE"
          fi
        else
          CODE=64; OUT="BAD_PATH"
        fi
        ;;
      GPOS_MKDIR)
        REL="$(printf '%s' "$A1" | base64 -d 2>/dev/null || true)"
        if safe_write_rel "$REL"; then
          mkdir -p "$HOME/GPOS/$REL" && OUT="MKDIR_OK $REL" || { CODE=73; OUT="MKDIR_FAIL"; }
        else
          CODE=64; OUT="BAD_PATH"
        fi
        ;;
      GPOS_WRITE)
        REL="$(printf '%s' "$A1" | base64 -d 2>/dev/null || true)"
        if safe_write_rel "$REL" && [ "${#A2}" -le 220000 ]; then
          T="$HOME/GPOS/$REL"
          mkdir -p "$(dirname "$T")"
          if printf '%s' "$A2" | base64 -d > "$T"; then
            OUT="WRITE_OK $REL $(wc -c < "$T") bytes"
          else
            CODE=74; OUT="WRITE_FAIL"
          fi
        else
          CODE=64; OUT="BAD_PATH_OR_SIZE"
        fi
        ;;
      BUILD_APK)
        REL="$(printf '%s' "$A1" | base64 -d 2>/dev/null || true)"
        if safe_rel "$REL" && printf '%s' "$REL" | grep -q '^Projects/'; then
          T="$HOME/GPOS/$REL"
          TMP="$ROOT/runtime/build.out"
          if [ -x "$T/gradlew" ]; then
            (cd "$T" && ./gradlew assembleDebug) >"$TMP" 2>&1
            CODE=$?
            OUT="$(tail -n 160 "$TMP")"
          elif command -v gradle >/dev/null 2>&1; then
            (cd "$T" && gradle assembleDebug) >"$TMP" 2>&1
            CODE=$?
            OUT="$(tail -n 160 "$TMP")"
          else
            CODE=127; OUT="NO_GRADLE"
          fi
        else
          CODE=64; OUT="BAD_PROJECT_PATH"
        fi
        ;;
      *)
        CODE=64; OUT="UNSUPPORTED_ACTION"
        ;;
    esac

    O64="$(printf '%s' "$OUT" | base64 | tr -d '\n')"
    printf '%s\t%s\t%s' "$ID" "$CODE" "$O64" | \
      curl -fsS --max-time 20 -X POST "$BASE/receipt" \
        -H "x-grandma-device: $DEVICE" \
        -H "x-grandma-key: $KEY" \
        --data-binary @- >/dev/null 2>&1 || true
  fi

  sleep 3
done
CLIENT_EOF

chmod 700 "$CLIENT"
nohup "$CLIENT" > "$LOG" 2>&1 &
echo "GRANDMA RELAY V5 STARTED"
echo "ROOT=$ROOT"
