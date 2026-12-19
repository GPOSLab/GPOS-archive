# 😈 GPOS KeyGen — Grandma one-shot Android 9 signing test card

**Date:** 2026-10-29 (America/Toronto)  
**Owner stage:** manual Termux test on Samsung Galaxy S8 (Android 9), **only when convenient**.  
**GPOS stage:** prepare card, check exact source identity, interpret screenshot, record Donkey/Marusya result.  
**No new files to Grandma. No GitHub/RDC. No installation or uninstall. No permanent keys, production signers, passwords or backups.**

## What is new — and what isn't

- The working LAB06 app already passed temporary key creation, save, correct-password recovery and wrong-password refusal. **Do not repeat.**
- Older ONE_GO test failed at ZIPALIGN. Original ONE_GO SHA-256 `3b047e6eab9c23e1656addbd2d859fa5f3fbcb0b481f5fb5c35956529939f49a` is **NOT** the test below.
- Historical `ONE_GO_FIX01` SHA-256 `80d19fd8dd12fedfa7b855905235846369f633f173b67582f6def5b6e1147b71` corrects `zipalign -f -p 4` and Android 9 v2/v3 acceptance.
- Its embedded signer-port Java SHA-256 is **`a31d6b11282526ff7a95c685e83e7f0b61cdc9e95e2fffa68c0f2cc3673e0939` — older port**. Hardened FIX03 SHA-256 **`b4552c2372d61b599ee95086da3bb9563c665222c90d1f0619e70e0c76e19b24` is not inside FIX01**.
- Therefore a FIX01 PASS would verify the **synthetic recovered-GPOSKEY1 → native Android APK** stage using the older, disposable-only port. **It cannot certify FIX03 itself or production signing.**
- Current live Lil Baker v9 delivers LAB04 debug recipe, **not** this GPOSKEY1 source. Do not run Bakery's LAB04 APK builder as a substitute.

## One Termux paste — gated, no download

Paste the entire block in the existing Grandma **Termux**. It executes the old synthetic-only test **once** *only if* the previously prepared FIX01 file is already there and its SHA-256 is exact. Otherwise it prints HOLD and exits. Nothing is installed.

```sh
f=''
for p in "$HOME/storage/downloads/GPOS_KeyGen_Android9_Bottling_ONE_GO_FIX01_2026-10-28.py" \
         '/sdcard/Download/GPOS_KeyGen_Android9_Bottling_ONE_GO_FIX01_2026-10-28.py' \
         '/sdcard/GPOS/Downloads/GPOS_KeyGen_Android9_Bottling_ONE_GO_FIX01_2026-10-28.py'; do
  if [ -f "$p" ]; then f="$p"; break; fi
done
if [ -z "$f" ]; then
  printf '%s\n' 'GPOS_CARD=HOLD_NO_EXISTING_FIX01_FILE' 'NO DOWNLOAD. NO TEST RUN.'
else
  expected='80d19fd8dd12fedfa7b855905235846369f633f173b67582f6def5b6e1147b71'
  actual="$(sha256sum "$f" | cut -d ' ' -f 1)"
  if [ "$actual" != "$expected" ]; then
    printf '%s\n' 'GPOS_CARD=HOLD_WRONG_FIX01_SHA256' 'NO TEST RUN.'
  else
    printf '%s\n' 'GPOS_CARD=FIX01_EXACT_SOURCE_CONFIRMED' 'RUNNING_ONE_SYNTHETIC_TEST'
    python3 "$f"
    status=$?
    printf 'GPOS_CARD_TEST_EXIT=%s\n' "$status"
  fi
fi
```

## What to look for

| Result on phone | What it proves | What to do |
|---|---|---|
| `HOLD_NO_EXISTING_FIX01_FILE` | Approved carrier not present at three known old locations | **STOP.** Do not download anything. Return screenshot. GPOS owns delivery-route blocker. |
| `HOLD_WRONG_FIX01_SHA256` | Candidate is not the pinned reviewed file | **STOP.** Do not execute it. Return screenshot. |
| JSON `verdict: HOLD`, tool error or nonzero exit | Existing phone prerequisites/native signing blocked or test failed | **STOP.** Screenshot the error and `GPOS_CARD_TEST_EXIT`. No retries. |
| JSON `verdict: PASS`, `v2_verified: true` OR `v3_verified: true`, recovered signer certificate, tamper refusal, exit `0` | Synthetic FIX01 native Android9 signing succeeded **with the older port only** | Screenshot the public receipt and exit. GPOS records proof; FIX03 final admission stays separate. |

**Share only the displayed public test result/screenshot.** Do not share passphrases, GPOSKEY1 envelopes, `.p12` keys, private files, phone credentials or installers. Test creates disposable keys in temporary private storage and tries to clean them up; this is not evidence of secure disk erase. No APK should be installed.

## GPOS decision and gates

- **GPOS opinion — GREEN**: exact local no-new-download test card prepared and source hash independently checked; **YELLOW**: executable on phone and native result unverified.
- **Independent DM opinion — YELLOW**: this is worthwhile as one bounded diagnostic, not a FIX03 security qualification or a product release gate.
- **Spike/PURPLE HOLD**: Owner's protected identity, real backups, installed KeyGen lineage, signing/release authorization unchanged.
- **Marusya next stage**: Owner screenshot of the one output; GPOS interprets it and changes only the actual failing seam. If file absent, GPOS must solve handoff rather than request another `.py` download.
- **Bone Watch**: distinguish *older working transport probe* from *current hardened signer source*; candidate finding, no Bone/XP.
