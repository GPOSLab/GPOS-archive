# GPOS KeyGen → Lil Baker v9 — exact deployed Python builder whole-source AST proof

**Date:** 2026-10-28, Toronto. **Road:** existing GPOS Production Factory → KeyGen / Lil Baker → Donkey Laboratory → Marusya. **Status:** 🟢 whole-builder syntax gap closed; 🟡 native Android signing remains unproven; 🟣 protected installer/permanent key HOLD. This is a dated additive qualification of the *already deployed* v9 source, not a new version, installer or release authorization.

## Beer English
We recovered the exact recipe currently served by the existing cloud KeyGen Lil Baker v9 and asked Python to check the **entire recipe**, not just its ingredients. Its SHA-256 matched the live service's declared recipe fingerprint exactly, and real Python parsed and compiled the whole file without executing it. There is exactly one `main()` and one each of the Android 9 signature, Android manifest and Plant Signals helper functions. **The complete v9 builder is syntactically valid.** No Android APK was built or signed.

## Why this was needed

The current `/GPOS/Donkeys_Laboratory/GPOS_KeyGen_Lesson4_PlantSignals_LilBaker_v9_LIVE_CHECKPOINT_2026-10-28.md` explicitly left an open whole-source AST admission gap: the exact v9 builder had been verified by source structure/hash, whereas the Python syntax test exercised a historical builder with the same patch *pattern*. A prior v8 had been deployed ACTIVE despite an embedded duplicated main and truncated regex; the new check addresses exactly that weakness, not the Android native build.

## Source identity and qualification

- Actual connected Supabase project: existing `GPOS Grandma Relay`, `jovkiokgorpwfblcmyce`.
- Existing `gpos-s8-keygen-lilbaker-v1` Edge Function: **ACTIVE v9** at inspection. Provider bundle SHA-256 `a56a11bcdcb82ffc0e158fdb8641bb0e6d3aae3387649811c3e8a2275ddbaf9d`.
- Extracted the `build_keygen_lab04.py` member by decoding actual deployed `index.ts` `DATA` recipe JSON, without writing or invoking its runtime.
- Reused existing personal GPOS Library `build_keygen_lab04.py` source file (`file_00000000f22481f59e264c3f6804ed52`), 22,825 bytes, SHA-256 `5134029416d3de810d14882d48291633773e17a11c9c3c379ba8ae9539c01ab8`. Not assumed current; it was merely the recoverable base.
- Derived a minimal **nine-hunk, line-exact reconstruction delta** from the actual current v9 source; applied it to the protected base as a **separate local disposable copy**.
- Reconstructed deployed recipe: **26,436 bytes**. Independently computed SHA-256: `2befd298c3edf3652354746806a69c126357cd6a082b39d8506f81afeb5a8cfe`, **exactly equal** to deployed recipe manifest SHA-256. If the copy had not matched, the syntax test would have been held.
- Executed Python **3.13.5** `ast.parse(..., feature_version=(3,11))` over the **whole** reconstructed file: **PASS**.
- Executed Python `compile(..., mode='exec')` with no execution of the application code: **PASS**.
- AST found exactly **one** `main`, `signature_valid_for_api28`, `manifest_has_sdk`, and `plant4_classify_receipt`.
- Machine-readable evidence: `GPOS_KeyGen_LilBaker_v9_Full_AST_Receipt_2026-10-28.json`. Exact replay delta source `apply_v9_snapshot.py` is a **local-only** helper using the already preserved library base; not an on-device script to send to Grandma. Protected original was not altered.

## Maturity boundaries / protected state

**Proven:** exact v9 embedded builder has valid complete Python syntax at the checked language version, without duplicate main. This **supersedes only** the earlier v9 checkpoint's YELLOW *whole-builder Python parse* gap.

**NOT proven or changed:** production KeyGen finished; Termux AAPT2/zipalign/apksigner; Android 9 v2/v3 official signed APK; native synthetic `GPOSKEY1` bridge; device install/update; permanent key creation/custody; verified browser/phone; automatic cross-chat machinery; Mission Pulse Worker2 emitter; independent external QA. No service deployment, database write, signing, GitHub or RDC. KeyGen remains first product priority; Owner's Pocket Hell follows KeyGen at the established gate.

**Actual live Mission Pulse check during this read-only task:** `factory-f1-worker2` v5 remains ACTIVE without deployed Lesson5 candidate; `gpos-cockpit` v10 ACTIVE; 52 historical Mission Pulse events, 27 Factory F1 jobs and 25 receipts; latest `worker2`-sourced Pulse was October 5. These are state snapshots, not a new emitter test.

## Routing and specialist method effects

- **RIGHT MEMORY / CELLAR BEFORE BUILD / Gertruda + Dobby:** recovered exact live v9 `DATA` recipe, original Library source, historical v8 failure and v9 open gap; protected the baseline instead of reconstructing from guesswork.
- **Jenny / Lil Baker / Mario source contract:** the current cloud recipe supplied the nine delta hunks; exact SHA admission prevented checking a stale or only-similar file.
- **Donkey / Farnsworth independent-check method:** real Python 3.13.5 AST parse and non-executing compile against byte-matched full v9 file. Same assistant used both tools; not a separately autonomous reviewer.
- **Jerry:** distinguished a syntactically complete build recipe from a successful native APK; no false green progress.
- **Spike:** no installed/app signer/KeyGen release gate crossed.
- **Marusya:** dated delta and receipt in existing Donkey Laboratory; no governing CURRENT overwrite.
- **Chef / PUMPKIN / LAST CALL:** stop testing this syntax gap once the exact hash and AST pass. Return to native Android 9 signing validation through a qualified existing non-RDC route.
- **Other Fairies/subsystems:** considered but not material to this narrow source-parse gate; not falsely marked FIRED.

**GPOS OPINION — 🟢 GREEN:** One previously open KeyGen v9 syntax seam is now genuinely qualified.

**Independent DM OPINION — 🟡 YELLOW:** This is meaningful producer readiness evidence, not the real Android 9 signature/build, not a universal KeyGen or Pocket Hell delivery. Do not broaden conclusions.

**NEXT BABY STEP:** Existing KeyGen production chat / Lil Baker should consume this precise evidence so it does **not redo whole-source AST**; proceed to the one *authorized* native synthetic-only APK signing acceptance, using qualified existing Termux/phone tools if available, or remain HOLD. No new paid branch, RDC, Github fallback, or Owner device action by this chat.

**MARUSYA DELTA:** Earlier `v9 full builder not parsed` evidence narrowly superseded by exact-hash full AST PASS. Live v9 service, v5 Worker2, current project rules and KeyGen production/release gates unchanged.

**BONE WATCH / MINING FINDINGS:** Byte-pinned recovery + literal line delta + whole-language parser can close source qualification gaps without copying live source into a new factory or treating tool status ACTIVE as native product proof. Candidate reusable finding; no Bone, XP, or globally approved lesson claimed.
