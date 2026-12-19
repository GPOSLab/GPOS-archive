(
set -u
z="$PREFIX/bin/zipalign"
[ -x "$z" ] || { echo CDU_HOLD=NATIVE_ZIPALIGN_NOT_FOUND; exit 69; }
shopt -s nullglob
candidates=()
for p in "$HOME"/GPOS/LilBaker/CDU_TEST_ONE_BUN_*/apk/with-dex.apk; do
  w="${p%/apk/with-dex.apk}"
  if [ -f "$p" ] && [ ! -L "$p" ] && [ -f "$w/project/res/values/cdu_test_forge_reference_alias.xml" ]; then
    candidates+=("$p")
  fi
done
printf 'CDU_V5_UNSIGNED_CANDIDATES=%s\n' "${#candidates[@]}"
if [ "${#candidates[@]}" -ne 1 ]; then
  printf '%s\n' "${candidates[@]}"
  echo CDU_HOLD=EXPECTED_EXACTLY_ONE_V5_UNSIGNED
  exit 69
fi
p="${candidates[0]}"
stat -c 'CDU_UNSIGNED_SIZE=%s MTIME=%y' "$p"
sha256sum "$p"
t="$(mktemp -d "$HOME/GPOS/LilBaker/.cdu-align-test-XXXXXXXX")" || { echo CDU_HOLD=TMP_FAILED; exit 69; }
trap 'rm -rf -- "$t"' EXIT
if "$z" -f -p 4 "$p" "$t/aligned.apk" && "$z" -c -p 4 "$t/aligned.apk"; then
  echo CDU_NATIVE_ZIPALIGN=PASS
else
  echo CDU_NATIVE_ZIPALIGN=FAIL
  exit 69
fi
)
