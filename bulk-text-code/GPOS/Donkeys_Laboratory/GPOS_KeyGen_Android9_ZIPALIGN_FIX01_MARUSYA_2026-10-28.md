# GPOS KeyGen → Lil Baker | October 28 Android9 bottling ZIPALIGN FIX01

## Beer English
The genuine source got to Grandma; her toolchain prepared the test bottle but the bottle-alignment machine received the wrong buttons. We have corrected those buttons on a **protected copy** and addressed a previously evidenced Android9 verification trap. The actual Android signature is not yet a PASS.

## Owner field evidence (Galaxy S8, Termux, screenshot at 00:59 Toronto, October 28)
- Owner used `/sdcard/GPOS/Downloads/GPOS_KeyGen_Android9_Bottling_ONE_GO_2026-10-28.py`.
- SHA256 admission printed `OK` for the original pinned file `3b047e6eab9c23e1656addbd2d859fa5f3fbcb0b481f5fb5c35956529939f49a`.
- `LIL_BAKER: ALL EXISTING INGREDIENTS VERIFIED. RUNNING ONCE.`
- Then `{"verdict":"HOLD","reason":"TOOL_FAILURE_ZIPALIGN","no_success_claimed":true}`; `GPOS_ANDROID9_NATIVE_TRIAL_EXIT=41`.
- The original runner invokes `zipalign -f 4 INPUT OUTPUT`. Historical October 25 actual helper, SHA256 `3712f3e2e12a0fb4b02a4e6ffa73a2b860e3dbacc10c46fcaba053ab4d4d06eb`, requires `zipalign -f -p 4 INPUT OUTPUT`. That mismatch is source-level proven and consistent with today's terminal result. The screenshot does not expose vendor stderr to exclude every other cause.
- Control flow shows the synthetic GPOSKEY1 recovery / `aapt2` assembly steps preceding `zipalign` completed, but there is NO successful alignment, APK signing or Android signature verification yet. Any temporary test key and unsigned APK resided in temporary directories; this is not independent disk-erasure proof.

## Surgical repair in existing one-GO carrier
- Original preserved untouched: `GPOS_KeyGen_Android9_Bottling_ONE_GO_2026-10-28.py`, 22,666 bytes, SHA256 `3b047e6eab9c23e1656addbd2d859fa5f3fbcb0b481f5fb5c35956529939f49a`.
- New source-only candidate: `GPOS_KeyGen_Android9_Bottling_ONE_GO_FIX01_2026-10-28.py`, SHA256 `80d19fd8dd12fedfa7b855905235846369f633f173b67582f6def5b6e1147b71`.
- Exactly one required command change: `zipalign -f 4` → `zipalign -f -p 4`. Appropriate for historical existing GPOS helper and official zipalign.
- Independently identified preexisting Android9 acceptance flaw also corrected: verified **v2 OR v3** with exact public certificate fingerprint is sufficient at API28; older logic required v2 even when v3 verified true, which historical Grandma runs actually encountered. No acceptance if neither scheme verified. Output reporting is truthful for whichever verified.
- Four embedded Java source components unchanged (original KeyCreator FIX02, original DonkeyEncryptedBackup, GPOSKEY1 port, disposable fixture). Runner only changed at five targeted positions (flag, v2/v3 gate, two text descriptions, truthful v2 result).
- Python parse/compile and nested per-component SHA256 verification PASS; 14/14 source-contract assertions PASS. This is NOT a native Android execution of the FIX01.

## Existing factory qualification / next gate
- Gertruda/Dobby cellar: used original real screenshot and known October25 GPOS zipalign compatibility receipt.
- Jenny/Lil Baker engineering: exactly one source-only candidate patch in isolated workspace, no modification to existing Baker, no new relay or SDK.
- Donkey: real phone test HOLD, followed by exact input-hash and source/format checks; Android signing still pending.
- Karren/Farnsworth-style challenge: separate static audit of minimal diff, public signer match, tamper rejection, distinct probe package and lack of installer commands; NOT external human jurors or autonomous agents.
- Marusya: original remains last-known-good script source; FIX01 candidate staged; phone result HOLD; do not promote.
- Spike: Owner HOLD on real permanent key creation, release/signing, install. One disposable no-install run on Grandma is the only authorized next device action after owner chooses to execute it.
- Action: Owner can save FIX01 to existing `Internal storage/GPOS/Downloads` (not Google Drive); verify its SHA256; run once. If HOLD again, stop and inspect exact reason. Never loop the old ZIPALIGN script.

## BONE WATCH / MINING FINDINGS
- Candidate learning: the native test must use the CLI contract of the **actually installed zipalign compatibility helper**, not merely the official tool's default syntax. Prior 2026-10-25 receipt already captured this; missed reuse caused unnecessary repeat.
- Candidate learning: Android API28 signature gate should accept independently verified supported v2/v3 schemes, never false-fail on v3-only when certificate matches.
- No Bone or XP claimed.
